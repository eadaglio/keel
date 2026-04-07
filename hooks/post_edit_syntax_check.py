"""
Hook: PostToolUse (Edit|Write) - Python syntax validation.

After any Edit or Write to a .py file, compile-checks it immediately.
If a syntax error is found, prints a warning to stderr and exits with code 2
so Claude sees the error and can fix it before moving on.

Reads JSON from stdin per the Claude Code hook protocol.

Configuration:
- SKIP_DIRS: directory name fragments whose files are never checked.
  Extend if your project has additional generated or vendor directories.
"""
import sys
import json
import os
import py_compile


# --- Configuration ---

# Directory name fragments — files inside these are never checked
SKIP_DIRS = ('__pycache__', '.git', 'node_modules', 'venv', '.venv', '.claude')

# --- End Configuration ---


def main():
    try:
        data = json.load(sys.stdin)
    except Exception:
        return

    tool_input = data.get('tool_input', {})
    file_path = tool_input.get('file_path', '')

    if not file_path:
        return

    # Only check .py files
    if not file_path.lower().endswith('.py'):
        return

    # Skip files that don't exist (e.g., failed writes)
    if not os.path.isfile(file_path):
        return

    # Skip known non-source directories
    norm = os.path.normpath(file_path).lower()
    if any(d in norm for d in SKIP_DIRS):
        return

    try:
        py_compile.compile(file_path, doraise=True)
    except py_compile.PyCompileError as e:
        basename = os.path.basename(file_path)
        print(
            f"SYNTAX ERROR in {basename}: {e.msg}\n"
            f"File: {file_path}\n"
            f"Fix this before continuing.",
            file=sys.stderr
        )
        sys.exit(2)


if __name__ == '__main__':
    main()
