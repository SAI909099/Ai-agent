"""Data models used in Stage 1 memory/session management."""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from typing import Any

from config import TIMESTAMP_FORMAT


@dataclass
class MessageMetadata:
    file_path: str | None = None
    command: str | None = None
    tool_name: str | None = None
    tool_result: str | None = None
    host: str | None = None
    port: int | None = None
    vulnerability_id: str | None = None
    risk_level: str | None = None
    notes: str | None = None

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass
class HistoryMessage:
    timestamp: str
    session_id: str
    role: str
    content: str
    metadata: MessageMetadata = field(default_factory=MessageMetadata)

    @staticmethod
    def now_timestamp() -> str:
        return datetime.now(timezone.utc).strftime(TIMESTAMP_FORMAT)

    def to_dict(self) -> dict[str, Any]:
        payload = asdict(self)
        payload["metadata"] = self.metadata.to_dict()
        return payload

    @classmethod
    def from_dict(cls, payload: dict[str, Any]) -> "HistoryMessage":
        metadata_payload = payload.get("metadata") or {}
        metadata = MessageMetadata(**metadata_payload)
        return cls(
            timestamp=payload["timestamp"],
            session_id=payload["session_id"],
            role=payload["role"],
            content=payload["content"],
            metadata=metadata,
        )


@dataclass
class SessionRecord:
    session_id: str
    created_at: str
    updated_at: str
    session_title: str | None
    messages: list[HistoryMessage]

    @property
    def message_count(self) -> int:
        return len(self.messages)

    def to_dict(self) -> dict[str, Any]:
        return {
            "session_id": self.session_id,
            "created_at": self.created_at,
            "updated_at": self.updated_at,
            "session_title": self.session_title,
            "message_count": self.message_count,
            "messages": [message.to_dict() for message in self.messages],
        }

    @classmethod
    def new(cls, session_id: str, session_title: str | None = None) -> "SessionRecord":
        now = HistoryMessage.now_timestamp()
        return cls(
            session_id=session_id,
            created_at=now,
            updated_at=now,
            session_title=session_title,
            messages=[],
        )

    @classmethod
    def from_dict(cls, payload: dict[str, Any]) -> "SessionRecord":
        messages = [HistoryMessage.from_dict(item) for item in payload.get("messages", [])]
        return cls(
            session_id=payload["session_id"],
            created_at=payload["created_at"],
            updated_at=payload["updated_at"],
            session_title=payload.get("session_title"),
            messages=messages,
        )
