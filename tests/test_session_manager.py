from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from agent.session_manager import SessionManager


class TestSessionManager(unittest.TestCase):
    def test_invalid_session_id_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            manager = SessionManager(storage_dir=Path(tmp), retention_days=7)
            with self.assertRaises(ValueError):
                manager.load_or_create_session("../bad")


if __name__ == "__main__":
    unittest.main()
