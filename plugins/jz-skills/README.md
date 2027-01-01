# jz-skills

Skills for opening and reviewing pull requests, running work across agents and setting up a repository.

**Status:** being built. Each skill is added by its own pull request.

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

## Repository setup

On request, `setup-repo` previews repository files including instructions that affect future agent sessions. It writes only changes you approve.

## Support

Open an issue at https://github.com/JonathanZheng/jz-skills/issues
