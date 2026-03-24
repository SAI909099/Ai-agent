# 03_IMPLEMENTATION_PLAN.md

## Phase order

### Phase 0 — Repository foundation
Create:
- project folders
- config module
- storage paths
- shared models / schemas
- basic CLI entrypoint

### Phase 1 — Context memory (first priority)
Build:
- session storage
- active memory window
- retention cleanup
- history metadata
- reference resolution
- prompt integration

### Phase 2 — File operations
Build:
- workspace-aware file reader
- safe writer
- backup creation
- dry-run support
- patch/replace helpers

### Phase 3 — Code audit improvements
Build:
- better code audit pipeline
- file grouping for multi-file analysis
- risk scoring
- remediation suggestions
- fix proposal handoff to file tool

### Phase 4 — Terminal execution
Build:
- safe command runner
- allowlist/denylist checks
- timeout controls
- permission prompts
- stdout/stderr capture

### Phase 5 — Web intelligence
Build:
- search adapter
- freshness-based trigger rules
- CVE/security news lookup
- fallback when local KB is insufficient

### Phase 6 — Multi-tool workflows
Build:
- step planner
- tool chaining
- result passing between tools
- report creation

### Phase 7 — API layer
Build:
- minimal local API wrapper
- session-aware endpoints
- tool-safe execution endpoints

---

## Immediate Stage 1 deliverables
Codex should first implement:
1. `config.py`
2. `agent/session_manager.py`
3. `agent/memory_manager.py`
4. `agent/prompt_builder.py`
5. storage folder initialization
6. retention cleanup function
7. basic tests for session persistence and cleanup

---

## Suggested implementation sequence for Stage 1
1. define config constants
2. define history item schema
3. implement session file naming
4. implement load/save session functions
5. implement trim logic
6. implement retention cleanup
7. implement reference extraction and resolution
8. integrate prompt builder
9. add tests
10. verify with example conversations

---

## Rules for Codex during implementation
- do not refactor unrelated modules first
- keep file APIs simple
- code for Arch Linux paths and behavior first
- prefer standard library where possible
- add comments only where they reduce confusion
