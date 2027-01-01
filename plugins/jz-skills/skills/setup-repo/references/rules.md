# Working rules for AGENTS.md

Replace the heading with the project name and insert verified commands under the opening paragraph.

Read `SOUL.md` and `MEMORY.md` before starting. State assumptions and resolve ambiguity before editing. Pick the smallest solution that meets the request. Change only relevant lines. Define a check for each outcome and run it.

## Naming

Use `feat`, `fix`, `chore`, `docs`, `test` or `refactor` followed by a colon and description for commit subjects and pull request titles. Omit scopes. Name branches with the type and a short kebab case slug, as in `fix/empty-input`. Write issue titles as plain sentences and milestones as descriptive names, both without prefixes. Avoid cryptic labels, em and en dashes, week and timeline references.

## Contributions

Track each task in a milestone with an issue and a `## Tasks` checklist. Omit automatic co-author trailers, generation credits and session links. Open pull requests ready for review against `main`. Keep `Closes #n` for completed issues and `Refs #n` for partial work through every edit. Copy issue tasks, tick completed items only and explain each gap. State checks run and skipped. Attach and inspect screenshots for visual work.

Review after push. Run the code and post a comment review with inline findings, commit permalinks and a short verdict. Return fixes to the author on the same branch and review new commits. Leave approval and merging to the owner unless asked. Merge only the reviewed head with a merge commit and keep the branch.

## Rules and enforcement

| Rule | Enforcement |
| --- | --- |
| Issue links and task coverage | Reviewer compares the pull request with each issue |
| Naming and attribution | Manual review until automated checks are active |
