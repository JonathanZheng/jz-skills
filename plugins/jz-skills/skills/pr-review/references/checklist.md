# Review checklist

## Standards

- **Correctness:** logic, state, concurrency, error handling, and boundaries such as empty, zero, negative, very large and repeated calls.
- **Security:** input validation, injection, secrets in code or logs, permissions, unsafe defaults, new dependencies.
- **Tests:** each behaviour change has a test that fails without it. Tests check the real result, including its type and edges.
- **Performance:** work repeated in loops, a query per item, memory or output with no limit.
- **Accessibility:** for interface changes, keyboard use, focus, labels, contrast and motion.
- **Docs:** README, comments, configuration examples and changelog are still true.
- **Project rules:** before blocking on a project rule, cite the file and line that establish it at the base commit. Keep reviewer instructions separate from repository rules. If only this checklist requires an issue link, a missing link is nonblocking.
- **Scope:** every changed line traces to the request, with no speculative features and no unrelated edits. Name any assumption the change depends on.

## Spec

- Mark each item in the issue's `## Tasks`: met, not met, or needs a human. "Needs a human" covers anything that reading and running cannot prove, such as a result you could not see.
- List what was asked for and is missing, what is present and was not asked for, and what was done differently.
- Check each claim of verification in the pull request body that you can.

## Paths that deserve a harder look

CI workflows, git hooks, dependency manifests and lockfiles, install and build scripts, Dockerfiles, migrations and destructive SQL, agent instruction and settings files, deleted files, and removed checks or defaults.

## Large changes

Split by area and review one area at a time. List generated and vendored files without reading them line by line, and check that lockfile changes match the manifest. Whatever you do not reach goes under "Not run or not reviewed".

## Short notes

Add one line for TODOs the change introduces, and one line if it would be better as two pull requests. Leave these out when they do not apply.

## Pull request rules

Naming rules are in the skill itself. These apply where the project's rules say nothing, and breaking only one of them does not block a merge.

- **No added authors:** no co-author trailers and no lines saying which tool generated the text.
- **The pull request:** ready for review against the default branch. `Closes #n` for each finished issue and `Refs #n` for partial work, never removed later. A `## Tasks` checklist copied from the issues, ticked only where done, with a note on the rest. Screenshots for visual changes. What was and was not verified.
