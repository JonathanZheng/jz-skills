# Attribution choices

Preview each change separately and require its own yes. Record only active checks in the enforcement table.

1. Offer to merge just these keys into repository `.claude/settings.json`, preserving unrelated settings.
   ```json
   {"attribution": {"commit": "", "pr": "", "sessionUrl": false}}
   ```
2. Separately suggest that the owner check Codex account or workspace attribution policy. A repository instruction alone cannot override a forced trailer.
3. Offer a local `commit-msg` hook. Draft it for the project's tools, preserving existing hooks. Check subject syntax and reject co-author trailers, generation credits (including `_Generated with Claude Code_`) and session links with actionable errors. Show activation separately for each clone. Cherry-picks, rebases, bypassed hooks and remote commits can escape it.
4. Offer pull request CI checking every commit message, author and committer for agent attribution, plus branch, title and body conventions. Use trusted base checks and a base-controlled allowlist for approved human co-authors. Treat pull request text as data. Test allowed and rejected examples. Review workflow changes manually. Apply suggested edits by hand to avoid automatic attribution.
5. Offer merge commits only and requiring the passing check as separate repository decisions. Verify availability and check names first. If unavailable, explain manual review. The final merge message still needs inspection. A push check on the default branch can report violations only.

## Hook template

Adapt these examples to the repository. Preview the checker implementation too. The hook passes the message file as data to a local checker that exits nonzero on violations.

```sh
#!/bin/sh
exec python3 -I scripts/check_message.py "$1"
```

## Workflow template

Use `pull_request_target` only for metadata checks. Check out the exact base commit only. Never check out, import or run head code, build the change, or consume artifacts or caches from the pull request. Pin actions to verified full commit SHAs. Give the job read-only contents access, no repository secrets and no persisted credentials.

```yaml
name: Contribution rules
on:
  pull_request_target:
    types: [opened, synchronize, reopened, edited]
permissions:
  contents: read
jobs:
  metadata:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1
        with:
          ref: ${{ github.event.pull_request.base.sha }}
          persist-credentials: false
      - name: Check metadata with the base revision
        env:
          GH_TOKEN: ${{ github.token }}
        run: python3 -I scripts/check_pr.py "$GITHUB_EVENT_PATH"
```

Land the checker on the trusted base before requiring the job. Have it read the event JSON and use the read-only job token for the repository compare API with the event's base and head SHAs. Paginate all commits and fail on missing or incomplete results. Treat all messages, identities, titles, bodies and branch names as data. Never interpolate them into shell commands. Exercise clean and rejected inputs, including italic generation credits in both messages and bodies.
