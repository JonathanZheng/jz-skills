"""Checks that the eval table still covers the skills. Running the evals costs money, this does not."""

import json
import sys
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

    def test_case_names_are_unique_and_fixtures_exist(self):
        cases = list(run.trigger_cases()) + list(run.behaviour_cases())
        names = [name for name, *_ in cases]
        self.assertEqual(len(names), len(set(names)))
        fixtures = (REPO / "evals/fixtures.sh").read_text(encoding="utf-8")
        for _, fixture, *_ in cases:
            self.assertIn(f"\nfixture_{fixture}() {{", fixtures)


if __name__ == "__main__":
    unittest.main()
