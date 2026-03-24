# 00_PROJECT_CONTEXT.md

## Project name
Cyber-Sentinel AI Agent

## Product goal
Build a professional cybersecurity AI assistant that combines:
- local RAG
- code auditing
- file read/write/update
- controlled terminal execution
- persistent session memory
- optional web intelligence
- strict JSON responses

## Who it is for
- one local user
- developer / security-focused workflow
- local project analysis and controlled automation

## Supported interfaces
- CLI
- terminal chat
- local API
- future GUI

## Current target platform
- Primary: **Arch Linux**
- Later: Windows

## Main product capabilities
1. Read a workspace folder
2. Understand multi-file codebases
3. Audit code for security risks
4. Suggest and apply safe improvements
5. Execute selected terminal commands
6. Use local knowledge base first
7. Search the web for current security information when needed
8. Save per-session chat history and operational context

## Key design rules
- local knowledge has priority
- modular multi-file design
- strict filesystem boundaries
- backups before writes
- permission prompts for risky actions
- structured outputs
- production-minded simplicity

## Important decisions already made
- memory must **not** reset on restart
- a **new chat** should start with clean active context
- old sessions should be deleted or archived using a retention window
- web search is allowed
- the agent should optimize code when useful
