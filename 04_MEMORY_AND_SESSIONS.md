# 04_MEMORY_AND_SESSIONS.md

## Goal
Implement persistent short-term memory with per-session isolation.

## Required behavior
- each chat/session has its own history
- starting a new session begins with clean active context
- re-opening the same session restores its history
- history persists across restarts
- old sessions are deleted or archived by age

---

## Default config
```python
MEMORY_RETENTION_DAYS = 7
MAX_ACTIVE_TURNS = 8
SESSION_STORAGE_DIR = "storage/chats"
```

---

## Session data model
Each message item should include:

```python
{
    "timestamp": "2026-03-22T10:15:00Z",
    "session_id": "session_abc123",
    "role": "user",
    "content": "Scan that port again",
    "metadata": {
        "host": "192.168.1.10",
        "port": 22,
        "file_path": null,
        "command": "nmap -p 22 192.168.1.10",
        "tool_name": "terminal",
        "tool_result": "22/tcp open ssh",
        "vulnerability_id": null,
        "risk_level": null,
        "notes": "last confirmed scan target"
    }
}
```

---

## Storage recommendation
One file per session:
- `storage/chats/<session_id>.json`

Optional metadata:
- `created_at`
- `updated_at`
- `session_title`
- `message_count`

---

## Active memory policy
Use the last `MAX_ACTIVE_TURNS` user-assistant pairs for prompt context.

Do not load the entire historical conversation into every prompt.

Suggested approach:
- keep full persisted history on disk
- use only recent relevant turns in the active context window
- later add summarization if needed

---

## Reference resolution rules
The agent should resolve:
- `it`
- `that file`
- `that command`
- `that port`
- `fix it`
- `optimize that code`

Use recent messages and metadata first.

### Good resolution examples
- "scan it again" -> last known host or target
- "check that port" -> last numeric port in session metadata
- "fix that file" -> last referenced file path

### Ambiguity policy
If multiple valid matches exist:
- do not guess silently
- return structured clarification JSON

Example:
```json
{
  "status": "needs_clarification",
  "ambiguity_detected": true,
  "possible_references": ["scanner.py", "app.py"],
  "message": "The reference 'that file' is ambiguous."
}
```

---

## Retention cleanup
Run cleanup:
- on startup
- optionally on session save
- optionally via manual maintenance command

Delete or archive sessions older than `MEMORY_RETENTION_DAYS`.

---

## Stage 1 checklist
- [ ] save sessions to disk
- [ ] reload by session id
- [ ] trim active memory window
- [ ] delete/archive expired sessions
- [ ] integrate into prompt builder
- [ ] preserve strict JSON behavior
- [ ] test restart persistence
