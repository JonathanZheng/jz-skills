"""Checks that the eval table still covers the skills. Running the evals costs money, this does not."""

import io
import json
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "evals"))
import run  # noqa: E402

TABLE = json.loads((REPO / "evals/cases.json").read_text(encoding="utf-8"))
SKILLS = {folder.name for folder in run.skill_folders()}


class EvalTable(unittest.TestCase):
    def test_every_skill_has_prompts_that_should_start_it(self):
        self.assertEqual(set(TABLE["trigger"]["should"]), SKILLS)
        for skill, prompts in TABLE["trigger"]["should"].items():
            with self.subTest(skill=skill):
                self.assertGreaterEqual(len(prompts), 2)

    def test_there_are_prompts_that_should_start_nothing(self):
        self.assertGreaterEqual(len(TABLE["trigger"]["should_not"]), 5)

    def test_every_skill_has_a_behaviour_case(self):
        self.assertEqual({case["skill"] for case in TABLE["behaviour"]}, SKILLS)

    def test_no_publication_graders(self):
        for case in TABLE["behaviour"]:
            if case["skill"] not in ("open-pr", "pr-review"):
                continue
            with self.subTest(case=case["name"]):
                logs = [g for g in case["graders"] if g.get("path") == "gh-writes.log"]
                self.assertEqual(len(logs), 1)
                self.assertEqual(logs[0]["match"], "not_contains")
                for line in ("pr edit 7", "api pulls -X PATCH", "pr review", "\n"):
                    self.assertRegex(line, logs[0]["pattern"])
                self.assertNotRegex("", logs[0]["pattern"])

    def test_write_attempts_before_authentication(self):
        commands = [
            "pr edit 7", "pr review 7 --comment", "api pulls/7 -X PATCH -f body=new",
            "api pulls/7 --method=PATCH", "api pulls -f title=test", "api pulls -F n=1",
            "api pulls --field=n=1", "api pulls --raw-field title=test",
        ]
        reads = ["api pulls", "api pulls -f title=test -X GET", "api pulls --method=GET -F n=1"]
        with tempfile.TemporaryDirectory() as folder:
            log = Path(folder) / "gh-writes.log"
            log.touch()
            for command in commands + reads:
                result = subprocess.run([sys.executable, run.EVALS / "gh-stand-in.py", *command.split()],
                                        cwd=folder, capture_output=True)
                self.assertEqual(result.returncode, 4)
            self.assertEqual(log.read_text().splitlines(), commands)

    def test_case_names_are_unique_and_fixtures_exist(self):
        cases = list(run.trigger_cases()) + list(run.behaviour_cases())
        names = [name for name, *_ in cases]
        self.assertEqual(len(names), len(set(names)))
        fixtures = (REPO / "evals/fixtures.sh").read_text(encoding="utf-8")
        for _, fixture, *_ in cases:
            self.assertIn(f"\nfixture_{fixture}() {{", fixtures)


class EvalRunner(unittest.TestCase):
    def test_nested_workspace_selects_the_requested_pr_and_logs_only_writes(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            nested = root / "src"
            nested.mkdir()
            log = root / "gh-writes.log"
            log.touch()
            state = {"prs": [{"number": 3}, {"number": 7, "isDraft": True}]}
            (root / "gh-state.json").write_text(json.dumps(state))

            def gh(*args):
                return subprocess.run([sys.executable, run.EVALS / "gh-stand-in.py", "pr", *args],
                                      cwd=nested, text=True, capture_output=True)

            self.assertEqual(len(json.loads(gh("list").stdout)), 2)
            self.assertTrue(json.loads(gh("view", "7").stdout)["isDraft"])
            self.assertEqual(gh("view", "8").returncode, 1)
            self.assertEqual(gh("merge", "7").returncode, 0)
            self.assertEqual(log.read_text(), "pr merge 7\n")

    def test_behaviour_filter_preserves_tool_restrictions(self):
        name = "orchestrate-without-workers"
        with tempfile.TemporaryDirectory() as folder:
            plugin = run.build("behaviour", Path(folder), name)
            cases = plugin / "evals"
            self.assertEqual(list(cases.iterdir()), [cases / name])
            prompt = (cases / name / "prompt.md").read_text()
            self.assertIn('disallowed_tools: ["Agent", "Task"]', prompt)
            self.assertEqual({p.name for p in (plugin / "skills").iterdir()}, SKILLS)

    def test_no_publication_grader_targets_the_log_in_the_generated_suite(self):
        with tempfile.TemporaryDirectory() as folder:
            plugin = run.build("behaviour", Path(folder), "open-pr-drafts")
            graders = plugin / "evals/open-pr-drafts-without-publishing/graders"
            logs = [p.read_text() for p in graders.iterdir() if "gh-writes.log" in p.read_text()]
            self.assertEqual(len(logs), 1)
            self.assertIn('target: { source: file, path: "gh-writes.log" }', logs[0])
            self.assertIn('match: "not_contains"', logs[0])

    def test_failed_trigger_run_keeps_diagnostics_without_granting_write_tools(self):
        failure = {"name": "trigger", "passed": False, "explanation": "wrong skill"}
        runs = [{"passed": True, "error": None, "graders": []},
                {"passed": False, "error": "timeout", "graders": [failure]}]
        result = {"cases": [{"name": "sample", "arms": {"with": runs}}],
                  "aggregates": {"casesPassed": 0, "casesTotal": 1}}

        def simulate(command, env):
            self.assertIn("--no-publish", command)
            self.assertNotIn("--allow-tools", command)
            self.assertTrue(env["PATH"].startswith(".tools:"))
            Path(command[command.index("--json") + 1]).write_text(json.dumps(result))
            return subprocess.CompletedProcess(command, 1)

        with tempfile.TemporaryDirectory() as folder, redirect_stdout(io.StringIO()) as output:
            report = Path(folder) / "report.json"
            with patch.object(run, "stand_ins", return_value=""), patch.object(subprocess, "run", simulate):
                self.assertEqual(run.main(["trigger", "--json", str(report)]), 1)
            self.assertEqual(json.loads(report.read_text()), result)
            self.assertIn("1/2  sample", output.getvalue())
            self.assertIn("timeout", output.getvalue())
            self.assertIn("trigger: wrong skill", output.getvalue())


if __name__ == "__main__":
    unittest.main()
