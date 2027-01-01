# MEMORY.md

Durable lessons about this code, one dated line each, newest first. Details go in `memory/<topic>.md`. No secrets or personal details.

- 2027-01-01: Check manual decision reasons in the proposed lesson itself. See `memory/lesson-reasons.md`.
- 2027-01-01: Verify the base file and line before treating a review default as a project rule. See `memory/review-rules.md`.
- 2027-01-01: Check for an empty write log when an eval forbids publication. See `memory/eval-writes.md`.
- 2027-01-01: A CI check that runs its scripts from the pull request head can be passed by the change it is judging; run the base copies with `python3 -I`. See `memory/ci-checks.md`.
- 2027-01-01: Codex can switch commit attribution on from the server, and then tells the agent to ignore rules against it, so the git hook and CI enforce the co-author rule, not `AGENTS.md`.
- 2027-01-01: A `commit-msg` hook does not run on cherry-pick and is skipped by `--no-verify`; the CI check is the backstop.
- 2027-01-01: Codex 0.176.0 and later lists skills by name without descriptions, so a skill name has to say the job.
