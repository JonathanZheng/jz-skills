# jz-skills

Skills for opening and reviewing pull requests, running work across agents and setting up a repository.

**Status:** this plugin does not contain any skill yet. Each one is added by its own pull request.

## Install

In Claude Code:

```text
/plugin install jz-skills --marketplace JonathanZheng/jz-skills
```

## What runs

The plugin is plain text. It has no hooks, scripts, MCP servers or install steps, and it collects no data.

## Requirements

A shell and a git repository. The GitHub CLI and Orca are used only when they are already installed and you ask for something that needs them.

## Repository setup

On request, `setup-repo` previews repository files including instructions that affect future agent sessions. It writes only changes you approve.

## Support

Open an issue at https://github.com/JonathanZheng/jz-skills/issues
