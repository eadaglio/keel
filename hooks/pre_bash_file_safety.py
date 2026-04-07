"""
Hook: PreToolUse (Bash) - Generic file safety check.

Before Bash commands that delete/move/rename files, checks if those files
are referenced elsewhere in the project. Blocks if references found.

Auto-detects project root from file paths in the command.
Falls back to the current working directory.

Reads JSON from stdin per the Claude Code hook protocol.

Configuration:
- SAFE_PATTERNS: file name fragments that are always safe to delete without checking.
  Add project-specific temp file names or extensions here.
- SEARCH_EXTENSIONS: file types that are scanned for references.
"""
import sys
import json
import subprocess
import os
import re


# --- Configuration ---

# Patterns that indicate a destructive command
DESTRUCTIVE_PATTERNS = [
    r'\bdel\b', r'\brmdir\b', r'\brm\b', r'\bRemove-Item\b',
    r'\bmove\b', r'\bmv\b', r'\brename\b', r'\bren\b',
    r'\bMove-Item\b', r'\bRename-Item\b',
]

# Files/patterns safe to delete without checking references
SAFE_PATTERNS = {
    '__pycache__', '.pyc', 'temp_', 'tmp_', '.tmp', '.bak',
    '.backup', 'cookies.txt', '.log', 'nul', '/dev/null',
    'deploy_pack.tar.gz',
}

# File extensions to scan when looking for references
SEARCH_EXTENSIONS = [
    '--include=*.py', '--include=*.html',
    '--include=*.js', '--include=*.md', '--include=*.json',
]

# Directories to skip when searching for references
SKIP_DIRS = [
    '--exclude-dir=.git',
    '--exclude-dir=node_modules',
    '--exclude-dir=__pycache__',
    '--exclude-dir=.venv',
    '--exclude-dir=venv',
]

# --- End Configuration ---


def is_destructive(command):
    """Check if command contains delete/move/rename operations."""
    for pattern in DESTRUCTIVE_PATTERNS:
        if re.search(pattern, command, re.IGNORECASE):
            is_move = any(kw in pattern for kw in [
                'move', 'mv', 'rename', 'ren', 'Move-Item', 'Rename-Item'
            ])
            return True, is_move
    return False, False


def looks_like_filepath(s):
    """Check if a string looks like a file path (has extension and path-like structure)."""
    basename = os.path.basename(s)
    if not basename:
        return False
    # Must have a file extension
    if not re.match(r'^[\w\-\.]+\.\w{1,5}$', basename):
        return False
    # Must contain a path separator or be just a filename with extension
    return ('/' in s or '\\' in s or '.' in basename)


def extract_filenames(command):
    """Extract potential filenames from a destructive command."""
    filenames = []
    seen = set()

    # Match quoted paths that look like actual file paths
    for match in re.finditer(r'"([^"]+)"', command):
        path = match.group(1)
        if looks_like_filepath(path):
            basename = os.path.basename(path)
            if basename not in seen:
                filenames.append(path)
                seen.add(basename)

    # Match unquoted tokens that look like files
    for token in command.split():
        token = token.strip('"').strip("'")
        if looks_like_filepath(token):
            basename = os.path.basename(token)
            if basename not in seen:
                filenames.append(token)
                seen.add(basename)

    return filenames


def is_safe(filename):
    """Check if file matches safe-to-delete patterns."""
    basename = os.path.basename(filename).lower()
    return any(p in basename for p in SAFE_PATTERNS)


def detect_project_dir(filenames):
    """Detect project root from file paths in the command, falling back to CWD."""
    cwd = os.getcwd()

    for f in filenames:
        norm = os.path.normpath(f)
        if os.path.isabs(norm):
            # Walk up to find the highest existing directory as project root
            parent = os.path.dirname(norm)
            while parent and os.path.isdir(parent):
                # Stop at a directory that contains a known project marker
                for marker in ('CLAUDE.md', '.git', 'pyproject.toml', 'setup.py', 'package.json'):
                    if os.path.exists(os.path.join(parent, marker)):
                        return parent
                next_parent = os.path.dirname(parent)
                if next_parent == parent:
                    break
                parent = next_parent

    # Fallback: use CWD, searching upward for a project marker
    candidate = cwd
    while candidate:
        for marker in ('CLAUDE.md', '.git', 'pyproject.toml', 'setup.py', 'package.json'):
            if os.path.exists(os.path.join(candidate, marker)):
                return candidate
        next_candidate = os.path.dirname(candidate)
        if next_candidate == candidate:
            break
        candidate = next_candidate

    return cwd


def check_references(filename, project_dir):
    """Search for references to this file in the project."""
    basename = os.path.basename(os.path.normpath(filename))
    name_no_ext = os.path.splitext(basename)[0]

    if not name_no_ext or len(name_no_ext) < 3:
        return []

    references = []

    for pattern in [basename, name_no_ext]:
        try:
            result = subprocess.run(
                ['grep', '-r', '-l'] + SKIP_DIRS + SEARCH_EXTENSIONS + [pattern, project_dir],
                capture_output=True, text=True, timeout=10
            )
            if result.stdout.strip():
                for line in result.stdout.strip().split('\n'):
                    line = line.strip()
                    # Exclude self-references
                    if line and os.path.basename(line) != basename:
                        references.append(line)
        except Exception:
            pass

    # Deduplicate
    return list(set(references))[:5]


def main():
    try:
        data = json.load(sys.stdin)
    except Exception:
        return

    tool_input = data.get('tool_input', {})
    command = tool_input.get('command', '')

    if not command:
        return

    destructive, is_move = is_destructive(command)
    if not destructive:
        return

    filenames = extract_filenames(command)
    if not filenames:
        return

    project_dir = detect_project_dir(filenames)
    if not project_dir:
        return

    blocked_files = []
    for filename in filenames:
        if is_safe(filename):
            continue
        refs = check_references(filename, project_dir)
        if refs:
            blocked_files.append({
                'file': os.path.basename(filename),
                'references': refs
            })

    if blocked_files:
        action = "moved/renamed" if is_move else "deleted"
        report = "FILE SAFETY CHECK: These files are referenced elsewhere:\n\n"
        for item in blocked_files:
            report += f"  {item['file']}:\n"
            for ref in item['references']:
                report += f"    -> {ref}\n"
            report += "\n"
        report += f"Cannot be safely {action} without updating references.\n"
        report += "Confirm with the user before proceeding."

        print(report, file=sys.stderr)
        sys.exit(2)


if __name__ == '__main__':
    main()
