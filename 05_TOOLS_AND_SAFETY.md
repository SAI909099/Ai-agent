# 05_TOOLS_AND_SAFETY.md

## Tool inventory

### File tool
Responsibilities:
- list files
- read files
- create files
- update files
- append content
- replace selected blocks
- create backups before overwrite

### Terminal tool
Responsibilities:
- run controlled commands
- capture stdout/stderr
- enforce timeout
- require permission for risky actions

### Audit tool
Responsibilities:
- inspect code files
- identify security problems
- generate remediation suggestions
- output strict JSON

### Search tool
Responsibilities:
- search for latest CVEs, advisories, patches
- use only when local KB or project context is insufficient
- cache or summarize results when useful

### Report tool
Responsibilities:
- summarize audits
- summarize chained tool outputs
- generate future PDF/text reports

---

## Safety requirements

### Workspace boundary
Never read or write outside `WORKSPACE_ROOT` unless explicitly allowed.

### Backups
Before changing an existing file:
- create `filename.ext.bak`
- for later versions, optionally add timestamped backup storage

### Dry run
Default dry-run for risky actions:
- file overwrites
- package installs
- dangerous shell commands
- network scanning if configured

### Permission prompts
Require explicit confirmation before:
- overwriting files
- deleting files
- package manager commands
- privileged operations
- broad scans or destructive commands

### Logging
Every major action should be logged to:
- `storage/logs/agent_history.log`

Log fields:
- timestamp
- session_id
- action
- target
- dry_run
- permission_result
- outcome
- summary

---

## Risk examples
High risk:
- `rm`, destructive overwrite, privilege escalation, system config changes

Medium risk:
- package installs, network scans, changes to executable code

Low risk:
- read-only file access, safe listing, help text generation

---

## Suggested JSON result shape
```json
{
  "status": "success",
  "action": "write_file",
  "file_path": "/workspace/app.py",
  "backup_created": true,
  "dry_run": false,
  "summary": "Patched unsafe subprocess usage."
}
```
