"""Checks that the eval table still covers the skills. Running the evals costs money, this does not."""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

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


if __name__ == "__main__":
    unittest.main()
