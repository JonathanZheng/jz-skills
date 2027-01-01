# Review each revision

1. Assign one dedicated reviewer per project. Queue each pushed head immediately, even while the PR is being prepared. Use a fresh reviewer for a large unrelated change or a blind second opinion.
2. Give the reviewer the base, exact head, acceptance items and applicable project rules. Ask before running code from forks or unknown authors. In isolation, run checks and exercise the change. Compare behavior to the spec and inspect correctness, security, edge cases, tests, performance, accessibility and docs.
3. Request a short verdict, verified and skipped checks, and findings pinned to file and line with commit permalinks where available. Recheck the head before posting. Post only authorized comment reviews. Otherwise return the review locally.
4. Send concrete findings to the original worker. Have them verify each problem, fix it on the same branch and rerun affected checks. Return new commits and prior findings to the same reviewer. Repeat for any head change, including changes before merge.
5. Leave approval and merge to the owner unless explicitly requested. Before an authorized merge, require the posted review, resolved blockers and passing required checks. Use a merge commit conditional on the exact reviewed head and retain the branch. Stop if the host cannot enforce the head match.
