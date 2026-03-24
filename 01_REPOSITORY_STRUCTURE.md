# 01_REPOSITORY_STRUCTURE.md

## Recommended repository structure

```text
cyber_sentinel/
├── main.py
├── config.py
├── requirements.txt
├── README.md
├── AGENTS.md
├── docs/
│   ├── 00_PROJECT_CONTEXT.md
│   ├── 01_REPOSITORY_STRUCTURE.md
│   ├── 02_ARCHITECTURE.md
│   ├── 03_IMPLEMENTATION_PLAN.md
│   ├── 04_MEMORY_AND_SESSIONS.md
│   ├── 05_TOOLS_AND_SAFETY.md
│   ├── 06_CODING_STANDARDS.md
│   ├── 07_CHECKLIST.md
│   ├── 08_TESTING_AND_ACCEPTANCE.md
│   ├── 09_CODEX_TASK_PROMPTS.md
│   └── 10_RUNBOOK.md
├── agent/
│   ├── __init__.py
│   ├── orchestrator.py
│   ├── prompt_builder.py
│   ├── memory_manager.py
│   ├── session_manager.py
│   ├── response_parser.py
│   └── models.py
├── rag/
│   ├── __init__.py
│   ├── ingest.py
│   ├── retrieve.py
│   └── documents.py
├── tools/
│   ├── __init__.py
│   ├── file_tool.py
│   ├── terminal_tool.py
│   ├── audit_tool.py
│   ├── search_tool.py
│   └── report_tool.py
├── api/
│   ├── __init__.py
│   └── app.py
├── storage/
│   ├── chats/
│   ├── logs/
│   ├── backups/
│   └── chroma/
└── tests/
    ├── test_memory.py
    ├── test_prompt_builder.py
    ├── test_file_tool.py
    └── test_terminal_tool.py
```

## Module responsibilities

### `main.py`
Entry point for CLI or terminal chat startup.

### `config.py`
Central config, path rules, model names, limits, safety toggles.

### `agent/`
Core orchestration and prompt logic.

### `rag/`
Knowledge ingestion and retrieval.

### `tools/`
Concrete actions: file I/O, terminal commands, audits, search, reports.

### `api/`
Future local API server.

### `storage/`
Saved conversations, logs, backups, vector DB persistence.

### `tests/`
Unit and integration tests.

## Why this structure
- keeps concerns separate
- easier for Codex to work in focused modules
- easier to test
- easier to expand later without rewriting the core
