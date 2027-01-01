# jz-skills

Skills for getting work reviewed and merged, published as a plugin marketplace for Claude Code and Codex.

Read `SOUL.md` (what this project is for) and `MEMORY.md` (lessons so far) before starting a task.

For PR reviews and re-reviews in Claude Code and Codex, read [pr-review](plugins/jz-skills/skills/pr-review/SKILL.md) from the fetched base commit and follow its report format. Use the repository copy even if the skill is missing from the client or an installed copy differs.

## Commands (use python3)

- `python3 -m unittest discover -s tests` runs the static checks.
- `sh tests/validate.sh` runs the validators and the install test. It needs `claude`, `codex` and a `gh` that has `gh skill`.
- `python3 evals/run.py trigger` and `python3 evals/run.py behaviour` run the evals before a release. They call a model and cost money.
- `git config core.hooksPath .githooks` turns on the commit hook, once per clone.

## Where things go

- `plugins/jz-skills/` is the only folder meant for the directory. Text, JSON, YAML and images only.
- A skill lives entirely in `plugins/<plugin>/skills/<name>/`: a short `SKILL.md`, with detail in `references/`.
- A skill that records lessons or changes behaviour across sessions does not go in `plugins/jz-skills/` (directory policy 1.G). The `correct` skill gets its own plugin in this marketplace, which is not submitted to the directory.
- No plugin, and nothing a skill writes, tells agents to prefer jz-skills over other skills (directory policy 2.E).
- A plugin has no install commands, no package launchers and fetches no instructions at run time.
- The design is in `docs/PLAN.md`. Tasks are GitHub issues in the "First public release" milestone.

## Naming

- Commit subjects and pull request titles are a type, a colon and a description, with no scope: `feat: add x`, never `feat(story): add x`. The types are `feat`, `fix`, `chore`, `docs`, `test` and `refactor`.
- Branch names are a type, a slash and a short kebab case name: `feat/review-skill`.
- Issue titles are plain sentences with no type prefix.
- Milestone titles are plain descriptive names with no type prefix, such as "First public release".
- No cryptic labels, no em or en dashes, no week or timeline references.

## Commits and pull requests

- This repository is public. Before every commit, push, issue or comment, check for usage figures, home folder paths, usernames, email addresses, names of other projects, machine setup notes, transcript text and secrets. `SOUL.md`, `MEMORY.md` and `memory/` hold code lessons only.
- No co-author lines and no "Generated with" text.
- Pull requests open ready for review against `main`, with `Closes #n` or `Refs #n`, a `## Tasks` checklist, and what was and was not verified.
- Reviews are comment reviews with inline comments, made after running the code. The owner merges, with a merge commit, and keeps the branch.

## Rules and what enforces them

| Rule | Enforced by |
| :- | :- |
| No co-author or session trailers | `.claude/settings.json`, `.githooks/commit-msg`, `.github/workflows/conventions.yml` |
| No agent as author or committer | `.github/workflows/conventions.yml` only |
| Commit subject, pull request title and branch name | `scripts/naming.py`, run by the hook (subjects) and CI |
| No em or en dashes | `tests/checks.py`, `scripts/naming.py` |
| No home folder paths, email addresses or secrets | `tests/checks.py` |
| Plugin folder: file types, size, no symlinks, no context files | `tests/checks.py` |
| Skill frontmatter matches the folder and stays short | `tests/checks.py`, `claude plugin validate` |
| No install commands or preference lines in a plugin | `tests/checks.py` |
| Issue and milestone titles, pull request body | Review only |

When you fix a significant bug, add one dated line to `MEMORY.md`, with detail in `memory/<topic>.md`.
