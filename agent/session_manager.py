"""Session persistence and retention cleanup."""

from __future__ import annotations

import json
import re
from datetime import datetime, timedelta, timezone
from pathlib import Path

from config import (
    BACKUP_STORAGE_DIR,
    CHROMA_STORAGE_DIR,
    LOG_STORAGE_DIR,
    MEMORY_RETENTION_DAYS,
    SESSION_FILE_SUFFIX,
    SESSION_STORAGE_DIR,
    STORAGE_DIR,
    TIMESTAMP_FORMAT,
)
from agent.models import SessionRecord


_SESSION_ID_ALLOWED = re.compile(r"^[a-zA-Z0-9._-]+$")


class SessionManager:
    def __init__(self, storage_dir: Path = SESSION_STORAGE_DIR, retention_days: int = MEMORY_RETENTION_DAYS):
        self.storage_dir = storage_dir
        self.retention_days = retention_days
        self._ensure_storage_paths()
        self.cleanup_expired_sessions()

    def _ensure_storage_paths(self) -> None:
        STORAGE_DIR.mkdir(parents=True, exist_ok=True)
        self.storage_dir.mkdir(parents=True, exist_ok=True)
        LOG_STORAGE_DIR.mkdir(parents=True, exist_ok=True)
        BACKUP_STORAGE_DIR.mkdir(parents=True, exist_ok=True)
        CHROMA_STORAGE_DIR.mkdir(parents=True, exist_ok=True)

    def _validate_session_id(self, session_id: str) -> None:
        if not session_id or not _SESSION_ID_ALLOWED.match(session_id):
            raise ValueError("session_id must match pattern: [a-zA-Z0-9._-]+")

    def _session_path(self, session_id: str) -> Path:
        self._validate_session_id(session_id)
        return self.storage_dir / f"{session_id}{SESSION_FILE_SUFFIX}"

    def load_or_create_session(self, session_id: str, session_title: str | None = None) -> SessionRecord:
        session_path = self._session_path(session_id)
        if session_path.exists():
            with session_path.open("r", encoding="utf-8") as handle:
                payload = json.load(handle)
            return SessionRecord.from_dict(payload)

        record = SessionRecord.new(session_id=session_id, session_title=session_title)
        self.save_session(record)
        return record

    def save_session(self, session: SessionRecord) -> None:
        session.updated_at = datetime.now(timezone.utc).strftime(TIMESTAMP_FORMAT)
        session_path = self._session_path(session.session_id)
        with session_path.open("w", encoding="utf-8") as handle:
            json.dump(session.to_dict(), handle, indent=2)

    def list_session_ids(self) -> list[str]:
        ids: list[str] = []
        for file_path in sorted(self.storage_dir.glob(f"*{SESSION_FILE_SUFFIX}")):
            ids.append(file_path.stem)
        return ids

    def cleanup_expired_sessions(self, now: datetime | None = None) -> list[str]:
        removed: list[str] = []
        now_utc = now or datetime.now(timezone.utc)
        cutoff = now_utc - timedelta(days=self.retention_days)

        for file_path in self.storage_dir.glob(f"*{SESSION_FILE_SUFFIX}"):
            try:
                with file_path.open("r", encoding="utf-8") as handle:
                    payload = json.load(handle)
                updated_at_str = payload.get("updated_at")
                if not updated_at_str:
                    continue
                updated_at = datetime.strptime(updated_at_str, TIMESTAMP_FORMAT).replace(tzinfo=timezone.utc)
                if updated_at < cutoff:
                    file_path.unlink(missing_ok=True)
                    removed.append(file_path.stem)
            except (json.JSONDecodeError, OSError, ValueError):
                # Invalid session files are skipped to avoid unsafe deletion.
                continue

        return removed
