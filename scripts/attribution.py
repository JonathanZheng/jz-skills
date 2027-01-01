#!/usr/bin/env python3
"""The one place that knows what counts as automatic attribution.

  attribution.py message FILE   check one commit message (the commit-msg hook)
  attribution.py range RANGE    check every commit in a git range (CI)
  attribution.py text           check a pull request body read from stdin (CI)

--allow FILE lists the addresses of people who may appear as co-authors.
"""

import argparse
import re
import subprocess
import sys

TRAILER = re.compile(r"(?im)^[ \t]*(co-authored-by|claude-session)[ \t]*:(.*)$")
GENERATED = re.compile(r"(?im)^[\W_]*generated (?:with|by) \[?(?:claude code|codex)(?![A-Za-z0-9])")
SESSION_LINK = re.compile(r"https://claude\.ai/code/session_")
AGENT_EMAIL = re.compile(
    r"(?i)^(?:noreply@anthropic\.com|noreply@openai\.com|cursoragent@cursor\.com)$"
    r"|(?:claude|codex|copilot|cursor|devin-ai-integration|google-labs-jules)[^@]*\[bot\]@users\.noreply\.github\.com$"
    r"|\+copilot@users\.noreply\.github\.com$"
)
AGENT_NAME = re.compile(
    r"(?i)^(?:claude|codex|copilot|cursor|devin-ai-integration|google-labs-jules)\[bot\]$|^copilot-swe-agent"
)
SCISSORS = "# ------------------------ >8 ------------------------"


def load_allowed(path):
    if not path:
        return set()
    try:
        with open(path, encoding="utf-8") as handle:
            lines = [line.strip().lower() for line in handle]
    except FileNotFoundError:
        return set()
    return {line for line in lines if line and not line.startswith("#")}


def text_problems(text, allowed=frozenset()):
    problems = []
    for match in TRAILER.finditer(text):
        key, value = match.group(1).lower(), match.group(2)
        email = re.search(r"<([^>]*)>", value)
        address = email.group(1).strip().lower() if email else ""
        if key == "co-authored-by" and address in allowed and not AGENT_EMAIL.search(address):
            continue
        problems.append(f"remove the line '{match.group(0).strip()}'")
    if GENERATED.search(text):
        problems.append("remove the 'Generated with' line")
    if SESSION_LINK.search(text):
        problems.append("remove the agent session link")
    return problems


def commit_message_problems(message, allowed=frozenset()):
    """Like text_problems, ignoring the comment lines git strips from a message."""
    message = message.split(SCISSORS)[0]
    kept = "\n".join(line for line in message.splitlines() if not line.startswith("#"))
    return text_problems(kept, allowed)


def identity_problems(role, name, email):
    if AGENT_EMAIL.search(email) or AGENT_NAME.search(name):
        return [f"the {role} is an agent ({name}); commit as yourself"]
    return []


def range_problems(revisions, allowed=frozenset(), cwd=None):
    log = subprocess.run(
        ["git", "log", "--format=%h%x00%an%x00%ae%x00%cn%x00%ce%x00%B%x01", revisions, "--"],
        cwd=cwd,
        check=True,
        capture_output=True,
        encoding="utf-8",
        errors="replace",
    ).stdout
    problems = []
    for record in log.split("\x01"):
        if not record.strip():
            continue
        sha, author, author_email, committer, committer_email, body = record.lstrip("\n").split("\x00")
        found = identity_problems("author", author, author_email)
        found += identity_problems("committer", committer, committer_email)
        found += text_problems(body, allowed)
        problems += [f"commit {sha}: {problem}" for problem in found]
    return problems


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("mode", choices=["message", "range", "text"])
    parser.add_argument("target", nargs="?")
    parser.add_argument("--allow")
    args = parser.parse_args(argv)
    allowed = load_allowed(args.allow)

    if args.mode == "text":
        problems = [f"pull request body: {p}" for p in text_problems(sys.stdin.read(), allowed)]
    elif not args.target:
        parser.error(f"{args.mode} needs a target")
    elif args.mode == "message":
        with open(args.target, encoding="utf-8", errors="replace") as handle:
            problems = commit_message_problems(handle.read(), allowed)
    else:
        problems = range_problems(args.target, allowed)

    for problem in problems:
        print(f"attribution: {problem}", file=sys.stderr)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
