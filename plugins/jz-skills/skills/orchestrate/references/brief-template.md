# Worker brief

Replace each prompt with concrete details. The worker should be able to start without reading the coordinator's conversation.

- Goal and issue. State the expected behavior and copy the acceptance checklist.
- Scope. Name the base commit, worktree, branch, permitted files, dependencies and exclusions.
- Constraints. Include project rules, allowed remote actions and decisions that need escalation. State assumptions and raise material ambiguities before editing. Choose the simplest change and leave unrelated code alone.
- Proof. Pair each acceptance item with a command or observable result. Include screenshots for visual changes and inspect them before reporting.
- Delivery. Specify the PR base and issue links, or the local diff to return. Report the head commit, evidence, failures and gaps. Keep the same branch for fixes.

Use types `feat`, `fix`, `chore`, `docs`, `test` or `refactor`. Use a short kebab case branch such as `fix/empty-search` and unscoped commit subjects and PR titles such as `fix: handle empty searches`. Use plain sentences for issue titles and descriptive milestone names, neither with a type prefix. Avoid cryptic labels, em and en dashes, co-author lines, generator credits and session links.
