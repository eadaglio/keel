<!--
  PROJECT_STATUS.md — Current project state for Claude Code
  Place this at docs/PROJECT_STATUS.md inside your project.
  Update at the end of each session using /close (or /checkpoint for mid-session saves).
-->

# Project Status — [PROJECT_NAME]

**Updated:** YYYY-MM-DD (Session N)

---

## Last Session (YYYY-MM-DD — Session N — [DESCRIPTIVE TITLE])

### Goal
[1-2 sentences describing the main objective of the session]

### Completed
- [Task 1 completed — enough detail to pick up where we left off]
- [Task 2]

### Files modified
| File | Change |
|---|---|
| `file1.py` | Description of change |

### Verifications done
- [What was verified and how (curl, browser test, query, unit test)]

### Bugs found
- [Bug 1: description + context for follow-up] (or "None")

### Decisions made
- [Decision 1: what was decided and why] (or "None new")

---

## Current State
[1-2 sentences: what state is the project in right now. What works, what's broken, what's in progress.]

---

## What's next (prioritized)
- [ ] Pending task 1 (most important first)
- [ ] Pending task 2
- [x] ~~Completed task~~ (mark with [x] when done)

### Pipeline (to develop later)
- [ ] Future idea or non-urgent task
- [x] ~~Idea already implemented~~

---

## Previous Session (YYYY-MM-DD — Session N-1 — [TITLE])

(Move the current "Last Session" here when closing a new session with /close)

---

<!--
INSTRUCTIONS FOR CLAUDE (do not delete):
- /checkpoint: updates "Last Session" with partial progress, appends "(partial checkpoint, session in progress)" to title. Does NOT move previous session.
- /close: updates "Last Session" with final summary, moves previous to "Previous Session". Marks completed tasks with [x] in "What's next".
- /open: reads "Last Session" to detect resume vs new mode. If it says "partial checkpoint", it's resume mode.
- Keep max 2 sessions with detail (last + previous). Older sessions are summarized in 1-2 lines or removed.
-->
