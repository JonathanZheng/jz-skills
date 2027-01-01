# CI checks that judge a change

## A change could pass its own check

The `Conventions` workflow checked out the pull request head and ran `scripts/attribution.py` from it. A change could replace the script, or add `scripts/argparse.py`, which Python finds before the standard library because the script's folder comes first on its import path.

**Fix:** copy the scripts from the base commit into a temporary folder and run them with `python3 -I`. `ConventionsWorkflow` in `tests/test_attribution.py` runs the workflow's own script against a tampered change.

**Still open:** a pull request can edit the workflow file itself under the `pull_request` trigger.

## A check that reads one line of frontmatter

The description check read only the first line, so a folded YAML value passed at any length. Reject continuation lines and unclosed quotes.
