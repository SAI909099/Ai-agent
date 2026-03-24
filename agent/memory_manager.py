"""Active memory window and reference resolution for sessions."""

from __future__ import annotations

from typing import Any

from config import MAX_ACTIVE_MESSAGES
from agent.models import HistoryMessage, MessageMetadata
from agent.session_manager import SessionManager


class MemoryManager:
    def __init__(self, session_manager: SessionManager, max_active_messages: int = MAX_ACTIVE_MESSAGES):
        self.session_manager = session_manager
        self.max_active_messages = max_active_messages

    def add_user_message(
        self,
        session_id: str,
        content: str,
        metadata: dict[str, Any] | None = None,
    ) -> None:
        self._append_message(session_id=session_id, role="user", content=content, metadata=metadata)

    def add_assistant_message(
        self,
        session_id: str,
        content: str,
        metadata: dict[str, Any] | None = None,
    ) -> None:
        self._append_message(session_id=session_id, role="assistant", content=content, metadata=metadata)

    def _append_message(
        self,
        session_id: str,
        role: str,
        content: str,
        metadata: dict[str, Any] | None = None,
    ) -> None:
        session = self.session_manager.load_or_create_session(session_id)
        message = HistoryMessage(
            timestamp=HistoryMessage.now_timestamp(),
            session_id=session_id,
            role=role,
            content=content,
            metadata=MessageMetadata(**(metadata or {})),
        )
        session.messages.append(message)
        self.session_manager.save_session(session)

    def get_recent_messages(self, session_id: str, limit: int | None = None) -> list[dict[str, Any]]:
        session = self.session_manager.load_or_create_session(session_id)
        cap = limit or self.max_active_messages
        selected = session.messages[-cap:]
        return [item.to_dict() for item in selected]

    def resolve_reference(self, session_id: str, reference_text: str) -> dict[str, Any] | None:
        normalized = reference_text.lower().strip()
        recent = self.get_recent_messages(session_id=session_id)

        if not recent:
            return None

        if "file" in normalized or "fix it" in normalized or "optimize" in normalized:
            return self._resolve_from_metadata(recent, metadata_key="file_path", label="file")
        if "command" in normalized:
            return self._resolve_from_metadata(recent, metadata_key="command", label="command")
        if "port" in normalized:
            return self._resolve_from_metadata(recent, metadata_key="port", label="port")
        if normalized in {"it", "that", "that one", "scan it again"}:
            return self._resolve_from_metadata(recent, metadata_key="host", label="host")

        return None

    def _resolve_from_metadata(self, recent: list[dict[str, Any]], metadata_key: str, label: str) -> dict[str, Any]:
        candidates: list[Any] = []
        for item in reversed(recent):
            metadata = item.get("metadata") or {}
            value = metadata.get(metadata_key)
            if value is not None and value not in candidates:
                candidates.append(value)

        if len(candidates) == 1:
            return {
                "status": "resolved",
                "ambiguity_detected": False,
                "reference_type": label,
                "resolved_value": candidates[0],
            }

        if len(candidates) > 1:
            return {
                "status": "needs_clarification",
                "ambiguity_detected": True,
                "possible_references": candidates,
                "message": f"The reference '{label}' is ambiguous.",
            }

        return {
            "status": "needs_clarification",
            "ambiguity_detected": True,
            "possible_references": [],
            "message": f"No recent {label} reference found.",
        }
