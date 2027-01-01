# Context files

Use [working rules](rules.md) in the root `AGENTS.md`. If that is the only file, keep its rules, fill gaps there and add the missing context below. If rules live in a regular `CLAUDE.md`, propose moving shared rules once into `AGENTS.md` and retaining tool-specific guidance. Resolve overlaps before writing.

- For a missing `CLAUDE.md`, use the single line `@AGENTS.md`. Preserve an existing import or symlink. Flag a broken link without writing through it.
- In `SOUL.md`, use the project name as heading, then sections "Purpose" and "How to work" with the agreed goal and development approach.
- For shared lessons, start `MEMORY.md` with "# Code lessons" and "Put newest entries first. Give each lesson one dated line linking to its detail in memory/." Create `memory/` for topic files. Keep both available to git so other worktrees can read committed lessons. Exclude personal details, secrets and transcripts. If declined, omit these files and their reading instruction.
- Add missing ignore patterns for `/USER.md`, `CLAUDE.local.md`, `**/.claude/settings.local.json` and confirmed build outputs. Flag tracked private files since ignore rules cannot hide them. Leave the index alone.
