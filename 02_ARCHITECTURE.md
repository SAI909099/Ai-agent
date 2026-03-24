# 02_ARCHITECTURE.md

## High-level architecture

The project should use a layered design.

### Layer 1 — Interface layer
- CLI
- terminal chat
- local API
- future GUI adapter

This layer collects user input and sends requests to the orchestrator.

### Layer 2 — Orchestration layer
Main brain of the agent:
- decide when to use memory
- decide when to use RAG
- decide when to inspect workspace
- decide when to call tools
- decide when web search is needed
- format structured output

Main files:
- `agent/orchestrator.py`
- `agent/prompt_builder.py`
- `agent/response_parser.py`

### Layer 3 — Knowledge and memory layer
- session memory
- persisted chat history
- local RAG knowledge base
- workspace metadata

Main files:
- `agent/memory_manager.py`
- `agent/session_manager.py`
- `rag/retrieve.py`

### Layer 4 — Tool layer
- file reading and writing
- terminal execution
- code audit
- web search
- report generation

Main files:
- `tools/file_tool.py`
- `tools/terminal_tool.py`
- `tools/audit_tool.py`
- `tools/search_tool.py`
- `tools/report_tool.py`

### Layer 5 — Storage layer
- `storage/chats/`
- `storage/logs/`
- `storage/backups/`
- `storage/chroma/`

---

## Request flow
1. User sends request
2. Session manager loads session context
3. Memory manager fetches recent relevant turns
4. RAG retrieves local knowledge
5. Orchestrator decides whether tools are needed
6. Prompt builder assembles context
7. Model returns structured result
8. Response parser validates or repairs JSON
9. Tools run if authorized
10. Session/log storage is updated

---

## Priority order for context
1. Local KB
2. Session memory
3. Workspace context
4. Web search fallback

---

## Safety architecture
Every action that can change state should pass through safety checks:
- workspace validation
- dry-run check
- permission requirement
- backup creation if file write
- log entry before and after action

---

## Design principles
- small modules
- explicit interfaces
- strict boundaries
- auditability
- deterministic file paths
- configurable limits
- clear JSON contracts
