<!--
  CLAUDE.root.md — Root-level Claude Code configuration template
  Place this as CLAUDE.md at the root of your workspace (parent of all projects).
  Adapt [YOUR_LANGUAGE] and paths before using.
  Remove this comment block when deploying.
-->

# Working Methodology with Claude Code

## Absolute priority
When there is conflict between speed and data safety, **always prioritize data safety**.
Sections marked **(AUTOMATIC)** execute without asking the user for permission.

## Language
- Communication with user: [YOUR_LANGUAGE]
- Code (variables, functions, classes, docstrings): English
- Code comments and logs: English
- User-facing content (emails, PDFs, documents, messages to third parties): [YOUR_LANGUAGE] always, unless the user explicitly requests another language

## Fast mode vs full mode
**Fast mode** (skip heavy protocols): queries, exploring data, questions, trivial changes.
**Full mode** (apply protocols from @docs/DEVELOPMENT.md): new features, logic bug fixes, multi-file changes, refactors, anything that touches data or business flows.
When in doubt, start fast and escalate if complexity warrants it.

## Before starting
1. Read the project's CLAUDE.md to understand what it is, its stack, and its rules
2. If `docs/PROJECT_STATUS.md` exists, read it to know where we stand
3. If `docs/TECH_CONTEXT.md` exists, keep it as reference

## Autonomy vs asking
**Proceed without asking**: clear path, only one reasonable approach, logical continuation.
**Ask before acting**: multiple options, design decision, high impact.
If the answer can be inferred from context, infer it and move forward.

## Large files
For files **500+ lines**, do NOT read completely. Use grep + offset/limit.
Each project lists its large files in its CLAUDE.md.

## Files to ignore per project
Each project defines in its CLAUDE.md patterns of files NOT to read or explore.

## Project structure (IMPORTANT)
Each client/system is an **independent** project with its own repo and CLAUDE.md:
- Each project is separate — never assume they share a repo, database, or file structure
- **Do not assume parent-child relationships** between projects. If a path does not exist in the current project, do not look for it in the root repo.
- When scope is unclear, ask before acting.

## Global execution rules
- **Server processes**: ALWAYS kill all existing before starting a new one. Never more than one running simultaneously.
- **3+ tasks in one instruction**: analyze dependencies and propose order before starting (does not apply if user already gave order).
- **5+ files or 200+ lines in a task**: pause and report to user before continuing (does not apply to migrations).
- **Command output**: Commands with potentially long output (git log, find, ls -R, grep without -l, etc.) → always limit with `| head -50`, `--oneline`, `-l`, or equivalent limit flags. Full output of each command goes into context and consumes tokens.

## Global hooks
Hooks in your `.claude/settings.local.json` run automatically. Common hooks to configure:
- **post_edit_syntax_check.py**: validates Python syntax on .py files (PostToolUse Edit|Write)
- **post_edit_jinja2_check.py**: detects Jinja2 traps in .html files (PostToolUse Edit|Write)
- **pre_bash_file_safety.py**: blocks delete/move if file has references (PreToolUse Bash, on rm/mv/del)
- **pre_bash_dangerous_sql.py**: blocks DELETE/DROP/ALTER/UPDATE/TRUNCATE without recent DB backup (PreToolUse Bash)
- **post_compact_context.py**: re-injects context after compaction (PostCompact). Reads session focus + project CLAUDE.md + PROJECT_STATUS
- **pre_bash_output_limiter.py**: blocks git log/git diff without limiters, warns on grep -r and ls -R without limiters (PreToolUse Bash)
- **user_prompt_context.py**: detects project/action keywords in user prompt and injects relevant context (UserPromptSubmit)
- **session_start_context.py**: on session start, auto-detects project by CWD, sets session focus, injects initial context (SessionStart)

## Session focus (AUTOMATIC)
When starting a non-trivial task, update the session focus:
`python [YOUR_SCRIPTS_PATH]/hooks/update_session_focus.py "Project" "Task description" "Key decisions"`
The PostCompact hook re-injects it automatically if context is compacted.

## Agent model routing (AUTOMATIC)
When using the Agent tool or running a skill, ALWAYS specify the model. Never leave `model` undefined — it inherits Opus by default.

### Skills → model
| Model | Skills |
|---|---|
| `haiku` (full subagent) | verify, recap, status, vm-health, backup-db, lint, project |
| `haiku` (collection) + main `sonnet` (interaction) | open |
| main `sonnet` no subagent | close, review, audit, checkpoint, new-project, deploy, sync, report, ship |
| `opus` (full subagent) | insight |

### Direct Agent tool (no skill)
| Model | When |
|---|---|
| `haiku` | Quick explore: search, glob/grep, read files, context |
| `sonnet` | Analysis explore, planning, general-purpose normal |
| `opus` | Only critical decisions: major architecture, security, complex cross-repo analysis |

## At session close (AUTOMATIC)
When the user says "done", "we're finished", "closing", run the `/close` skill (or equivalent configured skill).

## Imports (always-loaded)
- **SESSION**: focus, context, timing, @imports in projects
- **DEVELOPMENT**: criteria, plan, approach, environment, bugs, review, deploy

## On-demand docs (read BEFORE full mode)
- **docs/TESTING.md**: 2-layer verification, TDD, browser MCP, API validation — read before testing/verifying
- **docs/KNOWN_LIMITATIONS.md**: pitfalls for SQLite WAL, SSH quoting, CRLF, platform-specific issues, heredocs — read before DB/SSH/script ops

## On-demand skills (NOT always-loaded)
- `/deploy`: deploy to VM, SSH, rollback — use when deploying
- `/operations`: dry-run/live/verify, DB backup, migrations — use before bulk ops
- `/new-project`: new project onboarding — use in first session without CLAUDE.md
- `frontend-design`: components/views with quality design — use when creating non-trivial new UI
- `superpowers:systematic-debugging`: structured debugging — use when normal analysis is not enough

## Applied Learning
Workarounds and patterns that already cost time — bullets ≤15 words, no explanations.
- PowerShell from bash: write to .ps1 file, execute with `powershell.exe -NoProfile -File`
- SQLite WAL on Windows: never open from two simultaneous processes, always close connection before backup
- SSH quoting with spaces: use heredoc or intermediate .ps1 file, never nested quotes
- git diff without limiters: always add --stat or --name-only first to evaluate size
- openpyxl external read: never `wb.active` — use explicit sheet name `wb['SheetName']`
- Silent dedup failure: `return set()` on error re-bills everything; use `sys.exit(1)` instead
- IDs between systems: verify real overlap before assuming compatibility
- `os.path.exists()` + `makedirs(exist_ok=False)`: TOCTOU — use only `makedirs` with `except FileExistsError` → 409
- API endpoints: test with curl before implementing — never assume endpoint exists or returns expected schema
- Bulk data / wipe-and-reload: ALWAYS verify module toggles and config flags survived after the operation

@docs/SESSION.md
@docs/DEVELOPMENT.md
