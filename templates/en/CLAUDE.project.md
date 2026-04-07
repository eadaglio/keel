<!--
  CLAUDE.project.md — Per-project context for Claude Code
  Copy this as CLAUDE.md inside each project directory.
  Replace all [PLACEHOLDER] values before using.
-->

# [PROJECT_NAME] — Claude Context

## What this is
[One paragraph: what the project does, who uses it, why it exists]

## Stack
- Language/runtime: [e.g., Python 3.11]
- Database: [e.g., SQLite / PostgreSQL]
- Key libraries: [list main dependencies]
- Deployment: [local / VM at IP / cloud service]

## Large files (do NOT read completely — use grep + offset/limit)
- `path/to/large_file.py` — [what it does, why it's large]

## Files to ignore
- `venv/`, `node_modules/`, `*.log`, `__pycache__/`, `*.pyc`

## Key rules for this project
- [Rule 1: e.g., "Never modify X without checking Y first"]
- [Rule 2: e.g., "Always run migrations in this order: step1 → step2"]

## Environment
- Dev: [local path or connection string]
- Prod: [VM IP, URL, or cloud endpoint]

## Gotchas / Applied Learning
<!-- Bullets ≤15 words each — things that burned time once -->
- [e.g., "openpyxl: never use wb.active — use explicit sheet name wb['SheetName']"]

## @imports (for docs sections >30 lines)
@docs/PROJECT_STATUS.md
