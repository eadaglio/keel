<!--
  MEMORY.md — Persistent memory index for Claude Code
  Place this at ~/.claude/projects/YOUR_PROJECT/memory/MEMORY.md
  Each entry points to a file in the memory/ directory.
  Claude reads this at session start to recall cross-session context.
  Keep entries under ~150 characters each.
  Lines after 200 will be truncated — keep the index concise.
-->

# Memory — [PROJECT_NAME]

## User
<!-- What Claude knows about you — role, expertise, preferences -->
- [user_role.md](memory/user_role.md) — [one-line description of content]

## Feedback
<!-- How you want Claude to work — corrections and confirmed approaches -->
- [feedback_example.md](memory/feedback_example.md) — [one-line description]

## Project
<!-- Ongoing work, decisions, deadlines — things that change -->
- [project_state.md](memory/project_state.md) — [one-line description]

## References
<!-- Where to find things — external systems, dashboards, repos -->
- [reference_infra.md](memory/reference_infra.md) — [one-line description]
