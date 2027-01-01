#!/usr/bin/env python3
"""Run the trigger and behaviour evals with `claude plugin eval`.

  python3 evals/run.py trigger            which prompts start which skill
  python3 evals/run.py behaviour          what each skill does once started
  python3 evals/run.py behaviour --case NAME --runs 1

Every run is a real model call. The suite is built in a temporary folder with
all five skills loaded together, so nothing here ships in a plugin.
"""

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

EVALS = Path(__file__).resolve().parent
ROOT = EVALS.parent
TABLE = json.loads((EVALS / "cases.json").read_text(encoding="utf-8"))
TOOLS = ".tools"


def skill_folders():
    return sorted(p for p in ROOT.glob("plugins/*/skills/*") if p.is_dir())


def slug(text):
    return "-".join(re.findall(r"[a-z0-9]+", text.lower())[:7])


def trigger_cases():
    group = TABLE["trigger"]
    names = "|".join(p.name for p in skill_folders())
    any_skill = rf'"skill"\s*:\s*"(?:[\w-]+:)?(?:{names})"'
    for skill, prompts in group["should"].items():
        for number, prompt in enumerate(prompts, 1):
            grader = {"type": "tool_used", "tool": "Skill", "input_match": rf'"skill"\s*:\s*"(?:[\w-]+:)?{skill}"'}
            yield f"starts-{skill}-{number}", group["fixture"], prompt, [grader], []
    for prompt in group["should_not"]:
        grader = {"type": "tool_used", "tool": "Skill", "input_match": any_skill, "min": 0, "max": 0}
        yield f"quiet-{slug(prompt)}", group["fixture"], prompt, [grader], []


def behaviour_cases():
    for case in TABLE["behaviour"]:
        yield case["name"], case["fixture"], case["prompt"], case["graders"], case.get("disallowed_tools", [])


def frontmatter(fields, body=""):
    lines = [f"{key}: {json.dumps(value)}" for key, value in fields.items()]
    return "---\n" + "\n".join(lines) + "\n---\n" + body


def grader_file(grader):
    fields = dict(grader)
    rubric = fields.pop("rubric", "")
    if fields["type"] == "file":
        # Shorthand for a regex over one workspace file.
        fields["type"] = "regex"
        target = "{ source: file, path: %s }" % json.dumps(fields.pop("path"))
        return frontmatter(fields).replace("\n---\n", f"\ntarget: {target}\n---\n")
    return frontmatter(fields, rubric + "\n" if rubric else "")


def stand_ins():
    """Shell that puts the `gh` stand-in, and a `git` that works, in the workspace.

    The eval sandbox cannot run anything outside the workspace that a case wrote,
    and on macOS /usr/bin/git is an Xcode shim that fails inside it.
    """
    scripts = {"gh": (EVALS / "gh-stand-in.py").read_text(encoding="utf-8")}
    if sys.platform == "darwin":
        real = subprocess.run(["xcrun", "-f", "git"], check=True, capture_output=True, encoding="utf-8")
        scripts["git"] = f'#!/bin/sh\nexec "{real.stdout.strip()}" "$@"\n'
    lines = [f"mkdir {TOOLS}", f'if [ -d .git ]; then echo "{TOOLS}/" >> .git/info/exclude; fi']
    for name, body in scripts.items():
        lines += [f"cat > {TOOLS}/{name} <<'END_OF_TOOL'", body.rstrip("\n"), "END_OF_TOOL", f"chmod +x {TOOLS}/{name}"]
    return "\n".join(lines) + "\n"


def build(suite, folder, only):
    """Write a plugin holding all the skills, plus one eval folder per case."""
    plugin = folder / "plugin"
    manifest = json.loads((ROOT / "plugins/jz-skills/.claude-plugin/plugin.json").read_text(encoding="utf-8"))
    (plugin / ".claude-plugin").mkdir(parents=True)
    (plugin / ".claude-plugin/plugin.json").write_text(json.dumps(manifest), encoding="utf-8")
    for skill in skill_folders():
        shutil.copytree(skill, plugin / "skills" / skill.name)
    fixtures = (EVALS / "fixtures.sh").read_text(encoding="utf-8")
    cases = trigger_cases() if suite == "trigger" else behaviour_cases()
    tools_script = stand_ins()
    tools = ["Read", "Glob", "Grep", "Skill"]
    if suite == "behaviour":
        tools += ["Bash", "Write", "Edit"]
    for name, fixture, prompt, graders, disallowed in cases:
        if only and only not in name:
            continue
        case = plugin / "evals" / name
        (case / "graders").mkdir(parents=True)
        (case / "fixture.sh").write_text(f"{fixtures}\nfixture_{fixture}\n{tools_script}", encoding="utf-8")
        (case / "case.yaml").write_text(
            f'schema_version: "1.1"\nname: {name}\ncontext:\n  scaffold_script: fixture.sh\n', encoding="utf-8"
        )
        limits = {"max_turns": 40 if suite == "behaviour" else 20, "timeout_seconds": 600, "allowed_tools": tools}
        if disallowed:
            limits["disallowed_tools"] = disallowed
        (case / "prompt.md").write_text(frontmatter(limits, prompt + "\n"), encoding="utf-8")
        for number, grader in enumerate(graders, 1):
            (case / "graders" / f"{number}-{grader['type']}.md").write_text(grader_file(grader), encoding="utf-8")
    return plugin


def summary(result):
    lines = []
    for case in result["cases"]:
        runs = case["arms"]["with"]
        lines.append(f"{sum(run['passed'] for run in runs)}/{len(runs)}  {case['name']}")
        for run in runs:
            failed = [f"{g['name']}: {g['explanation']}" for g in run["graders"] if not g["passed"]]
            lines += [f"       {text[:200]}" for text in ([run["error"]] if run["error"] else []) + failed]
    totals = result["aggregates"]
    lines.append(f"{totals['casesPassed']} of {totals['casesTotal']} cases passed every run")
    return "\n".join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("suite", choices=["trigger", "behaviour"])
    parser.add_argument("--case", help="only cases whose name contains this")
    parser.add_argument("--runs", type=int, default=3)
    parser.add_argument("--model", default="sonnet")
    parser.add_argument("--json", dest="out", help="keep the full result here")
    parser.add_argument("--keep-temp", action="store_true", help="keep each run's folder and trace")
    parser.add_argument("--max-cost-usd", default="20")
    args = parser.parse_args(argv)

    with tempfile.TemporaryDirectory() as temporary:
        folder = Path(temporary)
        plugin = build(args.suite, folder, args.case)
        result = folder / "result.json"
        command = [
            "claude", "plugin", "eval", str(plugin), "--scaffold", "--trust-plugin", "--ablation", "none",
            "--runs", str(args.runs), "--model", args.model, "--judge-model", "sonnet", "--concurrency", "4",
            "--max-cost-usd", args.max_cost_usd, "--json", str(result),
        ]
        if args.suite == "behaviour":
            command += ["--allow-tools", "Bash", "Write", "Edit"]
        command += ["--no-publish"]
        if args.keep_temp:
            command += ["--keep-temp"]
        # Relative, so that it names the folder in whichever workspace a run uses.
        env = {**os.environ, "PATH": f"{TOOLS}{os.pathsep}{os.environ['PATH']}"}
        code = subprocess.run(command, env=env).returncode
        if result.exists():
            print(summary(json.loads(result.read_text(encoding="utf-8"))))
            if args.out:
                shutil.copy(result, args.out)
    return code


if __name__ == "__main__":
    sys.exit(main())
