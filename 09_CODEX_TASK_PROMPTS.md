# 09_CODEX_TASK_PROMPTS.md

## How to use this file
Copy one task prompt at a time into Codex. Keep the scope narrow.

---

## Prompt 1 — Stage 1 foundation
Implement Stage 1 context memory for this repository.

Requirements:
- create or update `config.py`
- create `agent/session_manager.py`
- create `agent/memory_manager.py`
- update `agent/prompt_builder.py`
- store sessions in `storage/chats`
- persist sessions across restart
- use retention cleanup by days
- keep session isolation
- keep outputs strict JSON
- add tests for save/load/cleanup/reference resolution

Deliver:
- file tree
- full file contents
- short run instructions
- short test instructions

---

## Prompt 2 — File tool
Implement a workspace-aware file tool.

Requirements:
- list, read, create, update, append
- enforce `WORKSPACE_ROOT`
- create `.bak` before overwriting
- support dry-run
- return structured JSON
- add tests

---

## Prompt 3 — Terminal tool
Implement a safe terminal tool.

Requirements:
- subprocess execution with timeout
- risk classification
- permission gate for risky commands
- structured stdout/stderr result
- action logging
- tests for allow/deny and timeout

---

## Prompt 4 — Search tool
Implement a web search adapter for security use cases.

Requirements:
- local KB remains primary
- search only for freshness or missing context
- normalize result shape
- return structured JSON
- handle network errors cleanly

---

## Prompt 5 — Orchestrator upgrade
Refactor the orchestrator to support sequential tool workflows.

Requirements:
- route requests to memory, RAG, tools
- support multi-step execution
- maintain strict JSON
- keep modular boundaries
- do not overengineer

---

## Prompt 6 — Review mode
Review the repository for:
- architecture problems
- security issues
- JSON contract inconsistencies
- unsafe path handling
- missing tests

Return:
- prioritized issues
- exact files affected
- recommended fixes
