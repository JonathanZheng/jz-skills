# jz-skills

Skills for opening and reviewing pull requests, running work across agents and setting up a repository.

**Status:** Under development at `0.0.2`. Version `0.1.0` is reserved for the first public release.

## Example prompts

- “Use open-pr to prepare a pull request for issue 42. Show me the body before posting.”
- “Use pr-review to run checks on PR 43 and report findings by file and line.”
- “Use orchestrate to split issues 44 and 45 between workers and arrange a separate review.”
- “Use setup-repo to preview contribution guidelines for this repository.”

## Install

In Claude Code:

```text
/plugin install jz-skills --marketplace JonathanZheng/jz-skills
```

## What runs

The plugin is plain text. It has no hooks, scripts, MCP servers or install steps, and it collects no data. During review, the agent may run the project's own tests and build, and asks first for code from a fork or an unfamiliar author. It posts a review only when you or your project's rules ask for it.

## Requirements

A shell and a git repository. The GitHub CLI and Orca are used only when they are already installed and you ask for something that needs them.

## Reviewing pull requests

`pr-review` checks the diff and reports findings by file and line.

## Opening pull requests and coordinating work

- `open-pr` fetches the base branch, reads issues and pull requests, and runs project checks. With permission it pushes commits and opens or updates a GitHub pull request with task links, results and any screenshots. Without GitHub CLI access it returns text to paste and pushes only on explicit request.
- `orchestrate` sends task briefs to Orca workers or native subagents and passes changes to a reviewer. With permission, agents can create milestones and issues, push branches, open pull requests and post reviews. Without GitHub CLI access they review local diffs. Without workers the agent handles tasks in order and discloses its own review.

## Repository setup

On request, `setup-repo` previews repository files including instructions that affect future agent sessions. It writes only changes you approve.

## Privacy

The plugin has no telemetry or storage service. Your agent can read repository files and command output and share context with its model provider and delegated workers. GitHub receives content you authorize the agent to publish, including screenshots. Review public posts for secrets and personal information. Project tests may contact external services under your local settings.

## Support

Open an issue at https://github.com/JonathanZheng/jz-skills/issues
