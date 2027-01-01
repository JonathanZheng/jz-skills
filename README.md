<div align="center">
  <img src="plugins/jz-skills/.claude-plugin/icon.png" width="160" alt="jz-skills">
  <br>
  Skills for pull requests, agent coordination and repository setup in Claude Code and Codex.
  <br><br>
  <a href="https://github.com/JonathanZheng/jz-skills/releases/latest"><img alt="Latest release" src="https://img.shields.io/github/v/release/JonathanZheng/jz-skills?style=for-the-badge" height="20"></a>
  <a href="LICENSE"><img alt="MIT licence" src="https://img.shields.io/github/license/JonathanZheng/jz-skills?style=for-the-badge" height="20"></a>
  <a href="https://github.com/JonathanZheng/jz-skills/actions/workflows/ci.yml?query=branch%3Amain"><img alt="CI on main" src="https://img.shields.io/github/actions/workflow/status/JonathanZheng/jz-skills/ci.yml?branch=main&amp;label=CI&amp;style=for-the-badge" height="20"></a>
  <a href="https://codecov.io/gh/JonathanZheng/jz-skills/branch/main"><img alt="Code coverage" src="https://img.shields.io/codecov/c/github/JonathanZheng/jz-skills/main?style=for-the-badge" height="20"></a>
  <a href="https://github.com/JonathanZheng/jz-skills/commits/main"><img alt="Last commit" src="https://img.shields.io/github/last-commit/JonathanZheng/jz-skills/main?style=for-the-badge" height="20"></a>
  <a href="plugins/jz-skills/README.md"><img alt="Documentation" src="https://img.shields.io/badge/docs-skills-blue?style=for-the-badge" height="20"></a>
</div>

---

See the [skill guide](plugins/jz-skills/README.md) for examples, requirements and privacy details.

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
