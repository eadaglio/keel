"""
Hook: SessionStart - Auto-initialize session context based on CWD.

On startup, reads a configurable list of context files from the working
directory and injects their contents as additionalContext so Claude
immediately knows the project state.

Also initializes a session focus file that other hooks (e.g., PostCompact)
can re-inject after context compaction.

Only runs on 'startup' source (not resume/clear/compact).

Reads JSON from stdin per the Claude Code hook protocol.
Outputs JSON to stdout with hookSpecificOutput.

Configuration:
- CONTEXT_FILES: list of paths relative to CWD to inject at session start.
  Paths that don't exist are silently skipped.
- SESSION_FOCUS_PATH: where the session focus file is written.
  Defaults to a temp file so it survives across compaction.
- MAX_LINES_PER_FILE: cap how many lines are read from each context file.
"""
import sys
import json
import os
import datetime


# --- Configuration ---

# Files to inject at session start, relative to the working directory.
# Paths that don't exist are silently skipped.
CONTEXT_FILES = [
    'CLAUDE.md',
    'docs/PROJECT_STATUS.md',
]

# Where to write the session focus file (used by PostCompact to re-inject context)
SESSION_FOCUS_PATH = os.path.join(
    os.environ.get('TEMP', os.environ.get('TMPDIR', '/tmp')),
    'claude_session_focus.md'
)

# Maximum lines to read from each context file (prevents injecting huge files)
MAX_LINES_PER_FILE = 60

# --- End Configuration ---


def read_context_file(path, max_lines=MAX_LINES_PER_FILE):
    """Read up to max_lines from a file. Returns None if file doesn't exist."""
    if not os.path.isfile(path):
        return None
    try:
        with open(path, 'r', encoding='utf-8') as f:
            lines = []
            for i, line in enumerate(f):
                if i >= max_lines:
                    lines.append(f'... (truncated at {max_lines} lines)\n')
                    break
                lines.append(line)
        return ''.join(lines).strip()
    except Exception:
        return None


def set_session_focus(project_name, project_path):
    """Initialize the session focus file with project info."""
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    content = f"""# Session Focus
**Updated**: {timestamp}
**Project**: {project_name}
**Path**: {project_path}
**Task**: (session just started — not yet defined)
"""
    try:
        with open(SESSION_FOCUS_PATH, 'w', encoding='utf-8') as f:
            f.write(content)
    except Exception:
        pass


def detect_project_name(cwd):
    """Derive a human-readable project name from CWD."""
    if not cwd:
        return os.path.basename(os.getcwd()) or 'unknown'
    return os.path.basename(os.path.normpath(cwd)) or 'unknown'


def main():
    try:
        data = json.load(sys.stdin)
    except Exception:
        return

    # Only run on fresh startup, not resume/compact/clear
    source = data.get('source', '')
    if source != 'startup':
        return

    cwd = data.get('cwd', '') or os.getcwd()
    project_name = detect_project_name(cwd)

    # Initialize session focus
    set_session_focus(project_name, cwd)

    # Build context to inject
    parts = [f"Session started in: {project_name}\nPath: {cwd}\n"]

    for relative_path in CONTEXT_FILES:
        full_path = os.path.join(cwd, relative_path)
        content = read_context_file(full_path)
        if content:
            parts.append(f"--- {relative_path} ---\n{content}")

    if len(parts) > 1:  # more than just the header line
        output = {
            "hookSpecificOutput": {
                "hookEventName": "SessionStart",
                "additionalContext": '\n\n'.join(parts)
            }
        }
        json.dump(output, sys.stdout)


if __name__ == '__main__':
    main()
