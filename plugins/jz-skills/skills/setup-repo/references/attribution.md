# Attribution choices

Preview each change separately and require its own yes. Record only active checks in the enforcement table.

1. Offer to merge just these keys into repository `.claude/settings.json`, preserving unrelated settings.
   ```json
   {"attribution": {"commit": "", "pr": "", "sessionUrl": false}}
   ```
2. Separately suggest that the owner check Codex account or workspace attribution policy. A repository instruction alone cannot override a forced trailer.
3. Offer a local `commit-msg` hook. Draft it for the project's tools, preserving existing hooks. Check subject syntax and reject co-author trailers, generation credits and session links with actionable errors. Show activation separately for each clone. Cherry-picks, rebases, bypassed hooks and remote commits can escape it.
4. Offer pull request CI checking every commit message, author and committer for agent attribution, plus branch, title and body conventions. Use trusted base checks and a base-controlled allowlist for approved human co-authors. Treat pull request text as data. Test allowed and rejected examples. Review workflow changes manually. Apply suggested edits by hand to avoid automatic attribution.
5. Offer merge commits only and requiring the passing check as separate repository decisions. Verify availability and check names first. If unavailable, explain manual review. The final merge message still needs inspection. A push check on the default branch can report violations only.
