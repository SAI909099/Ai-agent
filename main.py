"""CLI entrypoint for Stage 1 memory-aware scaffolding."""

from __future__ import annotations

import argparse
import json

from agent.memory_manager import MemoryManager
from agent.prompt_builder import PromptBuilder
from agent.session_manager import SessionManager


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Cyber-Sentinel CLI (Stage 1 scaffold)")
    parser.add_argument("--session-id", required=True, help="Session identifier")
    parser.add_argument("--message", required=True, help="User message")
    return parser


def main() -> int:
    args = build_parser().parse_args()

    session_manager = SessionManager()
    memory_manager = MemoryManager(session_manager=session_manager)
    prompt_builder = PromptBuilder(memory_manager=memory_manager)

    memory_manager.add_user_message(session_id=args.session_id, content=args.message)
    prompt_payload = prompt_builder.build(
        session_id=args.session_id,
        user_request=args.message,
        rag_context=[],
        workspace_context=[],
    )

    print(json.dumps(prompt_payload, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
