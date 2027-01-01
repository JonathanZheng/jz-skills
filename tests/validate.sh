#!/bin/sh
# Validators and install test. Needs the claude, codex and gh command line tools.
# Uses throwaway settings folders, so nothing on this machine is installed or changed.
set -eu

root=$(cd "$(dirname "$0")/.." && pwd)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
export CLAUDE_CONFIG_DIR="$tmp/claude" CODEX_HOME="$tmp/codex"
mkdir -p "$CLAUDE_CONFIG_DIR" "$CODEX_HOME"

# The names and fields `gh skill publish` accepts. A dry run publishes nothing, and
# running it signed out makes it behave the same here and in CI.
GH_CONFIG_DIR="$tmp/gh" GH_TOKEN= GITHUB_TOKEN= gh skill publish --dry-run "$root"

claude plugin validate "$root" --strict
for plugin in "$root"/plugins/*/; do
  claude plugin validate "$plugin" --strict
  [ "$plugin" = "$root/plugins/jz-skills/" ] || continue
  claude plugin validate "$plugin" --profile directory --strict
done

claude plugin marketplace add "$root"
codex plugin marketplace add "$root"
for plugin in "$root"/plugins/*/; do
  name=$(basename "$plugin")
  claude plugin install "$name@jz-skills"
  codex plugin add "$name@jz-skills"
  details=$(claude plugin details "$name@jz-skills")
  listing=$(cd "$tmp" && codex debug prompt-input hi)
  for skill in "$plugin"skills/*/; do
    [ -d "$skill" ] || continue
    skill=$(basename "$skill")
    printf '%s' "$details" | grep -q -- "$skill" || { echo "Claude Code does not list $name:$skill" >&2; exit 1; }
    printf '%s' "$listing" | grep -q -- "$name:$skill" || { echo "Codex does not list $name:$skill" >&2; exit 1; }
    echo "listed in both: $name:$skill"
  done
done
