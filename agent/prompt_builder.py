"""Prompt assembly using user request, memory, RAG and workspace context."""

from __future__ import annotations

from typing import Any

from agent.memory_manager import MemoryManager


class PromptBuilder:
    def __init__(self, memory_manager: MemoryManager):
        self.memory_manager = memory_manager

    def build(
        self,
        session_id: str,
        user_request: str,
        rag_context: list[str] | None = None,
        workspace_context: list[str] | None = None,
    ) -> dict[str, Any]:
        recent_history = self.memory_manager.get_recent_messages(session_id=session_id)
        return {
            "session_id": session_id,
            "user_request": user_request,
            "recent_history": recent_history,
            "rag_context": rag_context or [],
            "workspace_context": workspace_context or [],
            "priority_order": [
                "local_knowledge_base",
                "session_memory",
                "workspace_context",
                "web_search_if_needed",
            ],
        }
