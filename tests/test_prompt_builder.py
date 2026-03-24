from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from agent.memory_manager import MemoryManager
from agent.prompt_builder import PromptBuilder
from agent.session_manager import SessionManager


class TestPromptBuilder(unittest.TestCase):
    def test_prompt_contains_expected_sections(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            manager = SessionManager(storage_dir=Path(tmp), retention_days=7)
            memory = MemoryManager(session_manager=manager, max_active_messages=6)
            builder = PromptBuilder(memory_manager=memory)

            memory.add_user_message("s1", "Check that file", {"file_path": "main.py"})
            payload = builder.build(
                session_id="s1",
                user_request="Fix it",
                rag_context=["CVE-2026-1234 patch details"],
                workspace_context=["main.py has subprocess call"],
            )

            self.assertEqual(payload["session_id"], "s1")
            self.assertEqual(payload["user_request"], "Fix it")
            self.assertEqual(len(payload["recent_history"]), 1)
            self.assertIn("local_knowledge_base", payload["priority_order"][0])


if __name__ == "__main__":
    unittest.main()
