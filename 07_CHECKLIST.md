# 07_CHECKLIST.md

## Master project checklist

### Repository foundation
- [ ] create modular project tree
- [ ] create config module
- [ ] initialize storage directories
- [ ] add AGENTS.md
- [ ] add docs folder

### Stage 1 — Context memory
- [ ] define session schema
- [ ] save session history to disk
- [ ] reload session by ID
- [ ] isolate new sessions from old sessions
- [ ] trim active memory window
- [ ] implement retention cleanup
- [ ] implement reference resolution
- [ ] return clarification JSON on ambiguity
- [ ] add unit tests

### Stage 2 — File operations
- [ ] workspace path validator
- [ ] file reader
- [ ] file writer
- [ ] safe overwrite
- [ ] `.bak` backups
- [ ] dry-run mode
- [ ] permission prompt
- [ ] file tool tests

### Stage 3 — Web search
- [ ] choose provider
- [ ] implement search adapter
- [ ] define freshness trigger rules
- [ ] add search result normalization
- [ ] add fallback logic
- [ ] test failure handling

### Stage 4 — Multi-tool orchestration
- [ ] define planner flow
- [ ] chain tools safely
- [ ] pass outputs between tools
- [ ] log each tool step
- [ ] add multi-step tests

### Stage 5 — Safety guards
- [ ] action logger
- [ ] risk classification
- [ ] confirm-before-write flow
- [ ] confirm-before-command flow
- [ ] timeout handling
- [ ] denial behavior test

### Interface readiness
- [ ] CLI entrypoint works
- [ ] terminal chat loop works
- [ ] API skeleton exists
- [ ] future GUI compatibility preserved

### Quality gates
- [ ] code style consistent
- [ ] docs updated
- [ ] tests passing
- [ ] strict JSON preserved
- [ ] Arch Linux target verified
