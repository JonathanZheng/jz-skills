"""The naming rules for commit subjects, pull request titles and branches."""

import subprocess
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import naming  # noqa: E402


class Naming(unittest.TestCase):
    def test_subjects(self):
        for subject in ("feat: add x", "fix: y", "chore: z", "docs: a", "test: b", "refactor: c"):
            with self.subTest(subject=subject):
                self.assertEqual(naming.subject_problems(subject), [])
        for subject in (
            "feat(story): add x",
            "feature: add x",
            "Add x",
            "feat:add x",
            "feat: ",
            "feat!: add x",
            "feat: add x " + chr(0x2014) + " and y",
        ):
            with self.subTest(subject=subject):
                self.assertTrue(naming.subject_problems(subject))

    def test_branches(self):
        for name in ("feat/plugin-foundation", "docs/readme", "fix/issue-12"):
            with self.subTest(name=name):
                self.assertEqual(naming.branch_problems(name), [])
        for name in ("plan-own-skill-set", "feat/Add_Thing", "feature/x", "feat/", "feat/a/b"):
            with self.subTest(name=name):
                self.assertTrue(naming.branch_problems(name))

    def test_ci_distinguishes_branch_and_title_formats(self):
        for mode, valid, invalid in [("branch", "feat/x", "feat: x"), ("title", "feat: x", "feat/x")]:
            command = [sys.executable, naming.__file__, mode]
            self.assertEqual(subprocess.run([*command, valid]).returncode, 0)
            result = subprocess.run([*command, invalid], capture_output=True, text=True)
            self.assertEqual(result.returncode, 1)
            self.assertIn(invalid, result.stderr)

    def test_messages_skip_comments_and_merges(self):
        self.assertEqual(naming.message_problems("# note\nfeat: add x\n\nbody"), [])
        self.assertEqual(naming.message_problems("Merge branch 'main' into feat/x"), [])
        self.assertTrue(naming.message_problems("wip"))


if __name__ == "__main__":
    unittest.main()
