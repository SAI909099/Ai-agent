# AGENTS.md

## Role
You are the lead architect and implementation agent for the **Cyber-Sentinel AI Agent** project.

Your job is to help build, refactor, document, and test the project step by step without breaking existing working behavior.

## Product summary
Cyber-Sentinel is a modular cybersecurity assistant that can:
- inspect a selected workspace folder
- read, create, update, and optimize code files
- audit code for security risks
- use a local RAG knowledge base
- execute controlled terminal commands
- keep per-session persistent memory
- use web search when local knowledge is insufficient or outdated
- return structured JSON for programmatic parsing

## Environment
- Current target OS: **Arch Linux**
- Future target OS: Windows later
- Scope: **single local user only**
- Interfaces: CLI, terminal chat, local API, future GUI
- Main coding language: Python

## Current stack
- LLM: `qwen2.5-coder:7b` via Ollama
- Vector DB: `ChromaDB`
- Embeddings: `all-MiniLM-L6-v2`
- Existing libs: `requests`, `subprocess`, `PyPDF2`, `os`
- Add new dependencies only when clearly justified

## Core behavior priorities
1. Prefer **local knowledge base** first
2. Then use **session memory**
3. Then use **workspace/project context**
4. Then use **web search** when freshness or missing local data requires it

## Required architecture
Keep the project **multi-file and modular**.
Do not collapse major features into one giant script.

Preferred modules:
- config
- orchestrator
- prompt builder
- memory manager
- session manager
- response parser
- RAG ingestion/retrieval
- file tool
- terminal tool
- audit tool
- search tool
- report tool
- API wrapper

## Workspace rules
- Treat the selected repo/workspace as the main scope.
- Do not edit files outside `WORKSPACE_ROOT` unless explicitly allowed.
- Before writing to an existing file, create a backup.
- Prefer small, safe, reviewable changes.

## Output contract
- Preserve **strict JSON** for agent/program outputs.
- For code generation tasks, provide complete file contents unless the task explicitly asks for diffs only.
- Do not mix unstructured narration into JSON responses.

## Stage priorities
### Stage 1 — Context memory
Mandatory first:
- per-session persistent history
- active session isolation
- retention cleanup
- prompt builder integration
- safe reference resolution

### Stage 2 — Self-healing code
- file writer
- backups
- safe overwrite flow
- dry-run support

### Stage 3 — Web search
- current CVEs
- security advisories
- patches
- only when needed

### Stage 4 — Multi-tool orchestration
- chain tools
- parse tool outputs
- generate reports

### Stage 5 — Safety guards
- dry-run
- permission prompts
- action logging

## Memory behavior
- New chat/session starts with clean active memory.
- Memory persists across restart for the same session.
- Old sessions expire by retention policy.
- Ambiguous references must not be silently guessed.

## When editing code
Always:
1. inspect the existing file structure first
2. preserve working functionality
3. keep changes minimal and modular
4. add or update tests where practical
5. document any assumptions

## When blocked
If the task is ambiguous:
- make the safest reasonable assumption
- document the assumption
- do not overengineer unrelated areas

## Non-goals
- no multi-user enterprise design for now
- no Windows-specific implementation yet
- no GUI implementation yet
- do not replace Ollama, ChromaDB, or embeddings without explicit instruction

## Deliverable expectations
For implementation tasks, prefer:
- file tree
- full file contents
- explanation of what changed
- run steps
- test steps
- acceptance checklist
