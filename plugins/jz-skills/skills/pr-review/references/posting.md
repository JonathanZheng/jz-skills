# Posting a review

Post only when the request or the project's rules say so.

## Before posting

- The head commit is still the one you reviewed: `gh pr view <n> --json headRefOid`. If it moved, review the new commits first.
- Every finding in the body links to the code at that commit.
- The text and any pasted output hold no local folder paths, user names, email addresses or secrets. A review on a public repository is public.

## Permalinks

Use the full commit so the link keeps pointing at the reviewed code:

`https://github.com/<owner>/<repo>/blob/<full sha>/<path>#L10-L14`

## One review with inline comments

Write a JSON file outside the repository:

```json
{
  "commit_id": "<full head sha>",
  "event": "COMMENT",
  "body": "<the report, with a permalink on each finding>",
  "comments": [
    {"path": "src/cart.py", "line": 8, "side": "RIGHT", "body": "<finding, trigger and fix>"},
    {"path": "src/cart.py", "start_line": 12, "start_side": "RIGHT", "line": 15, "side": "RIGHT", "body": "<finding over several lines>"}
  ]
}
```

Send it in one request, then give the user the review's `html_url`:

```text
gh api repos/{owner}/{repo}/pulls/<n>/reviews --method POST --input <file>
```

- `line` counts lines in the file at the head commit. Use `"side": "LEFT"` and the old line number for a removed line.
- An inline comment must point at a line that the diff shows, or the whole request is rejected. Put any other finding in the body with a permalink.
- Show a fix as an ordinary code block, not a `suggestion` block: applying a suggestion on GitHub adds its writer as co-author. The author edits the branch.

## Without gh

Post nothing. Give the whole report in the chat, or in a file outside the repository if asked, with `path:line` on each finding.

## Reviewing again

`gh api repos/{owner}/{repo}/pulls/<n>/reviews` and `gh api repos/{owner}/{repo}/pulls/<n>/comments` list what was said before. `git diff <reviewed sha> <new head>` shows what changed. Post a new comment review.

## Merging, only when asked

Post the review first. Then `gh pr merge <n> --merge --match-head-commit <reviewed sha>`: a merge commit, not a squash, which fails if the head moved. Keep the branch.
