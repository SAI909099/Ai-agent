# 08_TESTING_AND_ACCEPTANCE.md

## Testing strategy

### Unit tests
Test focused components:
- session load/save
- retention cleanup
- active memory trimming
- reference resolution
- workspace path validation
- backup creation
- terminal command safety checks

### Integration tests
Test combined flows:
- session restore after restart
- prompt builder receives correct context
- file write with backup + log
- command run with permission + log
- RAG + memory + tool orchestration

---

## Stage 1 acceptance criteria
Stage 1 is complete only if:
1. session history persists across restart
2. new session starts clean
3. session histories are isolated
4. retention cleanup removes/archive-expired data
5. prompt builder includes relevant recent context
6. pronoun/reference resolution works in simple follow-ups
7. ambiguity returns structured JSON
8. existing RAG behavior still works

---

## Example Stage 1 test cases

### Case 1 — simple reuse
1. user: "Scan port 22 on 192.168.1.10"
2. assistant stores host and port metadata
3. user: "Scan that port again"
4. system resolves `that port = 22`

### Case 2 — file follow-up
1. user: "Audit scanner.py"
2. assistant stores file metadata
3. user: "Fix that file"
4. system resolves `that file = scanner.py`

### Case 3 — ambiguity
1. user references `app.py`
2. user references `scanner.py`
3. user says: "Fix that file"
4. system returns clarification JSON

### Case 4 — restart persistence
1. save session
2. restart program
3. reopen session id
4. history loads correctly

### Case 5 — retention
1. create session older than retention window
2. run cleanup
3. expired session is removed or archived
