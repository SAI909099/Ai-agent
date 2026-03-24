# 06_CODING_STANDARDS.md

## General rules
- Use Python clearly and conservatively.
- Prefer modular functions over giant methods.
- Keep each module focused on one responsibility.
- Avoid unnecessary dependencies.
- Preserve backward compatibility where possible.

## Naming
- use descriptive function names
- use lowercase module names
- use constants for config values
- keep JSON field names consistent across tools

## File design
- small reusable modules
- explicit imports
- avoid circular dependencies
- keep I/O at the edges where possible

## Error handling
Every tool should return structured errors.

Example:
```json
{
  "status": "error",
  "action": "read_file",
  "error_type": "file_not_found",
  "message": "Target file does not exist."
}
```

## Logging
- log important state-changing actions
- avoid logging secrets
- keep logs append-only where practical

## JSON discipline
- valid JSON only for agent/program outputs
- avoid extra text around machine-readable outputs
- include booleans and status fields consistently

## Testing discipline
- add tests for every new critical behavior
- test both success and failure paths
- especially test path validation, retention cleanup, and ambiguity handling

## Security discipline
- never trust user paths directly
- normalize and validate filesystem paths
- avoid dangerous shell patterns
- prefer list-form subprocess arguments over shell strings where possible
