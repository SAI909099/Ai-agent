# 10_RUNBOOK.md

## Daily developer workflow

### 1. Start work
- open repository root
- review `AGENTS.md`
- review current phase in `03_IMPLEMENTATION_PLAN.md`
- pick one focused task from `09_CODEX_TASK_PROMPTS.md`

### 2. Before coding
- inspect current file tree
- confirm target modules
- confirm workspace root
- confirm expected JSON output shape

### 3. During coding
- change only files needed for the task
- keep modules small
- add tests with each critical change
- preserve old working behavior where possible

### 4. Before write actions
- ensure backup behavior exists
- ensure path validation exists
- ensure dry-run and permission rules are respected

### 5. Before finishing a task
- run tests
- check docs if behavior changed
- verify strict JSON output
- verify logs/errors remain structured

---

## Recommended command flow on Arch Linux
Example only; adapt to your repo:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pytest -q
python main.py
```

---

## Definition of done
A task is done when:
- code works
- tests pass
- docs are aligned
- safety rules are preserved
- output format is stable
- the next developer or Codex session can continue easily

---

## Maintenance reminders
- cleanup expired sessions regularly
- inspect logs for unsafe patterns
- review backup accumulation
- update docs when architecture changes
