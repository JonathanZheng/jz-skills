#!/usr/bin/env python3
"""The one place that knows the naming rules for commits, pull requests and branches.

  naming.py message FILE    check the subject of a commit message (the commit-msg hook)
  naming.py range RANGE     check the subject of every commit in a git range, merges aside (CI)
  naming.py title "TEXT"    check a pull request title (CI)
  naming.py branch NAME     check a branch name (CI)
"""

import argparse
import re
import subprocess
import sys

TYPES = "feat|fix|chore|docs|test|refactor"
SUBJECT = re.compile(rf"(?:{TYPES}): \S.*")
BRANCH = re.compile(rf"(?:{TYPES})/[a-z0-9]+(?:-[a-z0-9]+)*")
DASHES = re.compile("[\u2013\u2014]")


def subject_problems(subject, what="commit subject"):
    problems = []
    if not SUBJECT.fullmatch(subject):
        problems.append(
            f"{what} '{subject}' must be 'type: description' with no scope; types: {TYPES.replace('|', ', ')}"
        )
    if DASHES.search(subject):
        problems.append(f"{what} '{subject}' has an em or en dash")
    return problems


def branch_problems(name):
    if BRANCH.fullmatch(name):
        return []
    return [f"branch '{name}' must be 'type/short-kebab-name'; types: {TYPES.replace('|', ', ')}"]


def message_problems(message):
    lines = [line for line in message.splitlines() if line.strip() and not line.startswith("#")]
    subject = lines[0].rstrip() if lines else ""
    # Git writes merge subjects itself.
    return [] if subject.startswith("Merge ") else subject_problems(subject)


def range_problems(revisions, cwd=None):
    log = subprocess.run(
        ["git", "log", "--no-merges", "--format=%s", revisions, "--"],
        cwd=cwd,
        check=True,
        capture_output=True,
        encoding="utf-8",
        errors="replace",
    ).stdout
    return [problem for subject in log.splitlines() for problem in subject_problems(subject)]


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("mode", choices=["message", "range", "title", "branch"])
    parser.add_argument("target")
    args = parser.parse_args(argv)

    if args.mode == "message":
        with open(args.target, encoding="utf-8", errors="replace") as handle:
            problems = message_problems(handle.read())
    elif args.mode == "range":
        problems = range_problems(args.target)
    elif args.mode == "title":
        problems = subject_problems(args.target, "pull request title")
    else:
        problems = branch_problems(args.target)

    for problem in problems:
        print(f"naming: {problem}", file=sys.stderr)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
