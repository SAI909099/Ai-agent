# Cyber-Sentinel AI Agent Docs Pack

This folder contains the Markdown documentation set for building the **Cyber-Sentinel AI Agent** with Codex.

## Goal
Build a modular, multi-file cybersecurity assistant for **Arch Linux first**, with:
- RAG over a local security knowledge base
- code audit and code optimization
- controlled terminal execution
- file read / create / modify support
- persistent session memory
- optional web search for current CVEs and security news
- strict JSON responses for programmatic use

## Recommended file order
1. `AGENTS.md`
2. `00_PROJECT_CONTEXT.md`
3. `01_REPOSITORY_STRUCTURE.md`
4. `02_ARCHITECTURE.md`
5. `03_IMPLEMENTATION_PLAN.md`
6. `04_MEMORY_AND_SESSIONS.md`
7. `05_TOOLS_AND_SAFETY.md`
8. `06_CODING_STANDARDS.md`
9. `07_CHECKLIST.md`
10. `08_TESTING_AND_ACCEPTANCE.md`
11. `09_CODEX_TASK_PROMPTS.md`
12. `10_RUNBOOK.md`

## How to use with Codex
- Put `AGENTS.md` in the repository root.
- Keep the rest of these docs in a `docs/` folder or project root.
- Ask Codex to read `AGENTS.md` first, then follow the numbered docs.
- Use the task prompts from `09_CODEX_TASK_PROMPTS.md` for focused work.

## Default product decisions
- OS target now: **Arch Linux**
- Windows support: later
- User scope: **single local user**
- Interfaces: **CLI**, terminal chat, local API, future GUI
- Session memory persists across restarts
- New session/chat starts clean
- Old sessions are cleaned by retention policy
- Web search is allowed when local KB is insufficient or freshness matters

## Suggested defaults
- `MEMORY_RETENTION_DAYS = 7`
- `MAX_ACTIVE_TURNS = 8`
- `DRY_RUN_DEFAULT = true` for risky actions
- `PERMISSION_REQUIRED = true` for writes, installs, scans, and destructive commands
- `WORKSPACE_ROOT` must be enforced
- `BACKUP_MODE = "same_folder_bak"` initially
