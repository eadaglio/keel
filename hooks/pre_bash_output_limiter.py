"""
Hook: PreToolUse (Bash) - Command output bloat detection.

Detects shell commands that produce large output without limiters,
to prevent token waste in the context window.

Exit 0 = allow (with warning to stderr for marginal cases)
Exit 2 = block with suggested fix (for clear offenders)

Reads JSON from stdin per the Claude Code hook protocol.

Configuration:
- OUTPUT_LIMITERS: regex patterns that indicate the command's output is already bounded.
  Add project-specific patterns here if needed.
- BLOCK_RULES: commands that are always blocked unless a limiter is present.
- WARN_RULES: commands that trigger a warning but are still allowed.
"""
import sys
import json
import re


# --- Configuration ---

# Limiters that indicate the output is already bounded
OUTPUT_LIMITERS = [
    r'\|\s*head\b',
    r'\|\s*tail\b',
    r'\|\s*wc\b',
    r'--oneline\b',
    r'\s-n\s+\d',          # git log -n 10
    r'--max-count',
    r'--count\b',
    r'-1\b',               # git log -1
    r'--format=',
    r'--pretty=',
    r'--since\b',
    r'--after\b',
    r'--until\b',
    r'--before\b',
    r'-maxdepth\s+1\b',
    r'\|\s*grep\b',        # piped to grep = already filtering
    r'\|\s*awk\b',
    r'--stat\b',           # git log --stat is bounded per commit
    r'-l\b',               # grep -l = files only, not content
    r'-c\b',               # grep -c = count only
    r'--files-with-matches',
]

# BLOCK: clearly unbounded, always produces huge output
BLOCK_RULES = [
    {
        'pattern': r'(?<!\w)git\s+log\b(?!\s+--show-signature)',
        'exclude': [],
        'name': 'git log',
        'suggestion': (
            'git log produces unbounded output.\n'
            'Use one of:\n'
            '  git log --oneline -20\n'
            '  git log --oneline --since="1 week ago"\n'
            '  git log -n 10\n'
            '  git log -1  (latest commit only)'
        ),
    },
    {
        'pattern': r'(?<!\w)git\s+diff\b',
        'exclude': [r'--stat\b', r'--name-only\b', r'--name-status\b', r'HEAD\^', r'HEAD~', r'\.\.'],
        'name': 'git diff',
        'suggestion': (
            'git diff can produce huge output on large changesets.\n'
            'Use one of:\n'
            '  git diff --stat\n'
            '  git diff --name-only\n'
            '  git diff HEAD~1..HEAD --stat'
        ),
    },
]

# WARN: potentially large, but common enough that blocking would be annoying
WARN_RULES = [
    {
        'pattern': r'(?<!\w)find\s+[./]',
        'exclude': [r'-name\b', r'-type\b.*-name\b', r'-maxdepth\s+1'],
        'name': 'find',
        'suggestion': 'find can return many results. Consider adding | head -30 or -maxdepth 1.',
    },
    {
        'pattern': r'\bls\s+-[a-zA-Z]*R',
        'exclude': [],
        'name': 'ls -R',
        'suggestion': 'ls -R can produce large output. Consider adding | head -50.',
    },
    {
        'pattern': r'(?<!\w)grep\s+-r\b',
        'exclude': [r'-l\b', r'-c\b', r'--files-with-matches', r'--count'],
        'name': 'grep -r',
        'suggestion': 'grep -r returns full line matches. Consider adding -l (files only) or | head -30.',
    },
]

# --- End Configuration ---


def has_limiter(command):
    return any(re.search(p, command, re.IGNORECASE) for p in OUTPUT_LIMITERS)


def check_rules(command, rules, block=False):
    """
    Check command against a list of rules.
    Returns (triggered, name, suggestion) or (False, None, None).
    """
    for rule in rules:
        if not re.search(rule['pattern'], command, re.IGNORECASE):
            continue
        # Check if any exclusion applies
        excluded = any(re.search(exc, command, re.IGNORECASE) for exc in rule['exclude'])
        if excluded:
            continue
        # Check if already has a limiter
        if has_limiter(command):
            continue
        return True, rule['name'], rule['suggestion']
    return False, None, None


def main():
    try:
        data = json.load(sys.stdin)
    except Exception:
        return

    command = data.get('tool_input', {}).get('command', '')
    if not command:
        return

    # Check BLOCK rules first
    triggered, name, suggestion = check_rules(command, BLOCK_RULES, block=True)
    if triggered:
        msg = (
            f"OUTPUT BLOAT BLOCKED: {name}\n"
            f"{suggestion}\n"
            f"\nCommand output enters the context window and consumes tokens."
        )
        print(msg, file=sys.stderr)
        sys.exit(2)

    # Check WARN rules
    triggered, name, suggestion = check_rules(command, WARN_RULES, block=False)
    if triggered:
        msg = (
            f"OUTPUT BLOAT WARNING: {name} — {suggestion}"
        )
        print(msg, file=sys.stderr)
        # exit 0: allow but warn


if __name__ == '__main__':
    main()
