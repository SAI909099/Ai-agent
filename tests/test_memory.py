from __future__ import annotations

import json
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

from agent.memory_manager import MemoryManager
from agent.session_manager import SessionManager


class TestMemoryStageOne(unittest.TestCase):
    def setUp(self) -> None:
        self.temp_dir = tempfile.TemporaryDirectory()
        self.storage = Path(self.temp_dir.name)
        self.session_manager = SessionManager(storage_dir=self.storage, retention_days=7)
        self.memory_manager = MemoryManager(session_manager=self.session_manager, max_active_messages=4)

    def tearDown(self) -> None:
        self.temp_dir.cleanup()

    def test_session_persists_and_reloads(self) -> None:
        session_id = "session_alpha"
        self.memory_manager.add_user_message(session_id, "hello", {"file_path": "app.py"})
        self.memory_manager.add_assistant_message(session_id, "hi")

        reloaded = self.session_manager.load_or_create_session(session_id)
        self.assertEqual(reloaded.message_count, 2)
        self.assertEqual(reloaded.messages[0].metadata.file_path, "app.py")

    def test_active_window_trim(self) -> None:
        session_id = "session_trim"
        for idx in range(8):
            self.memory_manager.add_user_message(session_id, f"u{idx}")

        recent = self.memory_manager.get_recent_messages(session_id)
        self.assertEqual(len(recent), 4)
        self.assertEqual(recent[0]["content"], "u4")
        self.assertEqual(recent[-1]["content"], "u7")

    def test_retention_cleanup(self) -> None:
        session_id = "session_old"
        self.memory_manager.add_user_message(session_id, "old")
        path = self.storage / f"{session_id}.json"

        with path.open("r", encoding="utf-8") as handle:
            payload = json.load(handle)

        payload["updated_at"] = (datetime.now(timezone.utc) - timedelta(days=10)).strftime("%Y-%m-%dT%H:%M:%SZ")

        with path.open("w", encoding="utf-8") as handle:
            json.dump(payload, handle)

        removed = self.session_manager.cleanup_expired_sessions()
        self.assertIn(session_id, removed)
        self.assertFalse(path.exists())

    def test_ambiguous_reference_returns_clarification(self) -> None:
        session_id = "session_ambiguous"
        self.memory_manager.add_user_message(session_id, "edit app", {"file_path": "app.py"})
        self.memory_manager.add_user_message(session_id, "edit scanner", {"file_path": "scanner.py"})

        result = self.memory_manager.resolve_reference(session_id, "that file")
        self.assertEqual(result["status"], "needs_clarification")
        self.assertTrue(result["ambiguity_detected"])
        self.assertEqual(result["possible_references"], ["scanner.py", "app.py"])


if __name__ == "__main__":
    unittest.main()
