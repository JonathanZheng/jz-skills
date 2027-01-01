<div align="center">
  <img src="plugins/jz-skills/.claude-plugin/icon.png" width="160" alt="jz-skills">
  <br>
  Skills for pull requests, agent coordination and repository setup in Claude Code, Codex, Gemini CLI and OpenCode.
  <br><br>
  <a href="https://github.com/JonathanZheng/jz-skills/releases/latest"><img alt="Latest release" src="https://img.shields.io/github/v/release/JonathanZheng/jz-skills?style=for-the-badge" height="20"></a>
  <a href="LICENSE"><img alt="MIT licence" src="https://img.shields.io/github/license/JonathanZheng/jz-skills?style=for-the-badge" height="20"></a>
  <a href="https://github.com/JonathanZheng/jz-skills/actions/workflows/ci.yml?query=branch%3Amain"><img alt="CI on main" src="https://img.shields.io/github/actions/workflow/status/JonathanZheng/jz-skills/ci.yml?branch=main&amp;label=CI&amp;style=for-the-badge" height="20"></a>
  <a href="https://codecov.io/gh/JonathanZheng/jz-skills/branch/main"><img alt="Code coverage" src="https://img.shields.io/codecov/c/github/JonathanZheng/jz-skills/main?style=for-the-badge" height="20"></a>
  <a href="https://github.com/JonathanZheng/jz-skills/commits/main"><img alt="Last commit" src="https://img.shields.io/github/last-commit/JonathanZheng/jz-skills/main?style=for-the-badge" height="20"></a>
  <a href="plugins/jz-skills/README.md"><img alt="Documentation" src="https://img.shields.io/badge/docs-skills-blue?style=for-the-badge" height="20"></a>
</div>

---

## Install all five skills

The [jz-skills plugin](plugins/jz-skills/README.md) includes `open-pr`, `pr-review`, `orchestrate` and `setup-repo`. The separate [jz-correct plugin](plugins/jz-correct/README.md) adds `correct`.

### Claude Code and Codex

Run the three lines for each client you use.

```sh
# Claude Code
claude plugin marketplace add JonathanZheng/jz-skills
claude plugin install jz-skills@jz-skills
claude plugin install jz-correct@jz-skills

# Codex
codex plugin marketplace add JonathanZheng/jz-skills
codex plugin add jz-skills@jz-skills
codex plugin add jz-correct@jz-skills
```

### Gemini CLI and OpenCode

[Gemini CLI](https://geminicli.com/docs/cli/skills/) and [OpenCode](https://opencode.ai/docs/skills/) both read `~/.agents/skills`. Run this once for either or both clients from a directory where you can create a fresh clone. Check for matching skill names first. The copy can overwrite existing files and other clients that read this directory will also see the skills.

```sh
git clone --depth 1 https://github.com/JonathanZheng/jz-skills.git
mkdir -p ~/.agents/skills
cp -R jz-skills/plugins/jz-skills/skills/* jz-skills/plugins/jz-correct/skills/* ~/.agents/skills/
```

Start a new session. To update, pull changes in the clone and repeat the copy command.

These clients load the skill instructions directly. In `setup-repo`, the `CLAUDE.md` import and `.claude/settings.json` attribution settings are for Claude Code. The Codex attribution check applies only to Codex. In `orchestrate`, use the single-agent fallback if your client cannot dispatch workers.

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
