# jz-skills

Skills for opening and reviewing pull requests, running agents and setting up a repository, for Claude Code and Codex.

**Status:** being built. The `pr-review` skill is in, and the others follow. Progress is tracked in the [First public release](https://github.com/JonathanZheng/jz-skills/milestones) milestone, and the design is in [docs/PLAN.md](docs/PLAN.md).

## Install

```text
claude plugin marketplace add JonathanZheng/jz-skills
claude plugin install jz-skills@jz-skills
```

```text
codex plugin marketplace add JonathanZheng/jz-skills
codex plugin add jz-skills@jz-skills
```

For the separate [jz-correct plugin](plugins/jz-correct/README.md), add the marketplace above and run the command for your client.

```text
claude plugin install jz-correct@jz-skills
codex plugin add jz-correct@jz-skills
```

## Working on this repository

Turn on the commit hook once in each clone. It rejects co-author and session trailers, and commit subjects that do not follow the naming rules in [AGENTS.md](AGENTS.md).

```text
git config core.hooksPath .githooks
```

Run the checks before pushing. The second one needs the `claude` and `codex` command line tools and uses throwaway settings folders.

```text
python3 -m unittest discover -s tests
sh tests/validate.sh
```

To credit a real human co-author, add their address to `.github/coauthor-allowlist` and merge that change first.

## Layout

| Path | Holds |
| :- | :- |
| `.claude-plugin/marketplace.json` | The marketplace |
| `plugins/jz-skills/` | The plugin, and the only folder meant for the directory |
| `plugins/jz-correct/` | The marketplace-only plugin for preventing recurring mistakes |
| `tests/`, `scripts/` | Checks |
| `docs/PLAN.md` | Design and decisions |

## Credits

Ideas come from [superpowers](https://github.com/obra/superpowers), [ECC](https://github.com/affaan-m/ECC), [mattpocock/skills](https://github.com/mattpocock/skills), [pstack](https://github.com/cursor/plugins/tree/main/pstack), [Orca](https://github.com/stablyai/orca), [andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills) and [PR-Agent](https://github.com/The-PR-Agent/pr-agent). The text here is written fresh.

## Licence

[MIT](LICENSE)
