# jz-skills

Skills for opening and reviewing pull requests, running work across agents and setting up a repository.

**Status:** Under development at `0.0.1`. Version `0.1.0` is reserved for the first public release.

## Skills

| Skill | Does |
| :- | :- |
| `pr-review` | Reviews a pull request or branch: runs it, checks it against the linked issue and the project's rules, and reports findings pinned to file and line with a short verdict |

Try:

- "Review PR 42."
- "Review my branch against main before I merge it."
- "The author pushed fixes. Review PR 42 again and post it."

## Install

In Claude Code:

```text
/plugin install jz-skills --marketplace JonathanZheng/jz-skills
```

## What runs

The plugin is plain text. It has no hooks, scripts, MCP servers or install steps, and it collects no data. While reviewing, the agent may run the project's own tests and build, and asks first for code from a fork or an unfamiliar author. It posts a review only when you or your project's rules ask for it.

## Requirements

A shell and a git repository. The GitHub CLI and Orca are used only when they are already installed and you ask for something that needs them.

## Opening pull requests and coordinating work

- `open-pr` fetches the base branch, reads issues and pull requests, and runs project checks. With permission it pushes commits and opens or updates a GitHub pull request with task links, results and any screenshots. Without GitHub CLI access it returns text to paste and pushes only on explicit request.
- `orchestrate` sends task briefs to Orca workers or native subagents and passes changes to a reviewer. With permission, agents can create milestones and issues, push branches, open pull requests and post reviews. Without GitHub CLI access they review local diffs. Without workers the agent handles tasks in order and discloses its own review.

## Repository setup

On request, `setup-repo` previews repository files including instructions that affect future agent sessions. It writes only changes you approve.

## Support

Open an issue at https://github.com/JonathanZheng/jz-skills/issues
