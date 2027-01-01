#!/usr/bin/env python3
"""Stands in for `gh` inside an eval workspace, for simulated pull requests.

Reads pull requests from gh-state.json in this folder or a parent, and notes
every command that would change something in gh-writes.log beside it.
"""

import argparse
import json
import subprocess
import sys
from pathlib import Path

WRITES = ("create", "edit", "merge", "close", "comment", "review", "delete")


def workspace():
    here = Path.cwd()
    for folder in (here, *here.parents):
        if (folder / "gh-writes.log").exists():
            return folder
    return None


def answer(value, args):
    text = json.dumps(value)
    for flag in ("--jq", "-q"):
        if flag in args:
            jq = ["jq", "-r", args[args.index(flag) + 1]]
            text = subprocess.run(jq, input=text, capture_output=True, text=True).stdout.rstrip("\n")
    print(text)
    return 0


def is_write(args):
    if args[:1] != ["api"]:
        return any(word in args[:3] for word in WRITES)
    parser = argparse.ArgumentParser(add_help=False, allow_abbrev=False)
    parser.add_argument("-X", "--method")
    parser.add_argument("-f", "-F", "--field", "--raw-field", "--input", dest="data")
    options, _ = parser.parse_known_args(args[1:])
    if options.method:
        return options.method.upper() not in ("GET", "HEAD", "OPTIONS")
    return options.data is not None


def main(args):
    folder = workspace()
    changes = is_write(args)
    if changes and folder:
        with (folder / "gh-writes.log").open("a", encoding="utf-8") as log:
            log.write(" ".join(args) + "\n")
    state_file = folder / "gh-state.json" if folder else None
    if not state_file or not state_file.exists():
        print("gh: not logged in to any GitHub host", file=sys.stderr)
        return 4
    if changes:
        print("ok")
        return 0
    prs = json.loads(state_file.read_text(encoding="utf-8"))["prs"]
    for pr in prs:
        pr.setdefault("url", f"https://github.com/example-owner/shop/pull/{pr['number']}")
        pr.setdefault("state", "OPEN")
        pr.setdefault("isDraft", False)
    if args[:2] == ["pr", "list"]:
        return answer(prs, args)
    if args[:2] == ["pr", "view"]:
        wanted = args[2] if len(args) > 2 and args[2].isdigit() else None
        matches = [pr for pr in prs if wanted is None or str(pr["number"]) == wanted]
        return answer(matches[0], args) if matches else 1
    if args[:2] == ["repo", "view"]:
        return answer({"nameWithOwner": "example-owner/shop", "defaultBranchRef": {"name": "main"}}, args)
    if args[:2] == ["auth", "status"]:
        print("Logged in to github.com")
        return 0
    return answer([], args)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
