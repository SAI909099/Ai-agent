"""Central configuration for Cyber-Sentinel."""

from __future__ import annotations

from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent
STORAGE_DIR = PROJECT_ROOT / "storage"
SESSION_STORAGE_DIR = STORAGE_DIR / "chats"
LOG_STORAGE_DIR = STORAGE_DIR / "logs"
BACKUP_STORAGE_DIR = STORAGE_DIR / "backups"
CHROMA_STORAGE_DIR = STORAGE_DIR / "chroma"

MEMORY_RETENTION_DAYS = 7
MAX_ACTIVE_TURNS = 8
MAX_ACTIVE_MESSAGES = MAX_ACTIVE_TURNS * 2

SESSION_FILE_SUFFIX = ".json"
TIMESTAMP_FORMAT = "%Y-%m-%dT%H:%M:%SZ"

DEFAULT_MODEL = "qwen2.5-coder:7b"

# The current project scope is local-first and single user.
ALLOW_WEB_FALLBACK = True
