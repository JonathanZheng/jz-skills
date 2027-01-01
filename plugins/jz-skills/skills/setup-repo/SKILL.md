---
name: setup-repo
license: MIT
description: "Bootstrap a repository or add working conventions to an existing project. Use on request for agent instructions, contribution templates and optional issue planning. Preview every file before writing."
---

# Set up a repository

Work only in the requested repository. Existing project rules take precedence.

1. Inspect without writing. Check the root, working tree, remotes, visibility if known, licence, manifests, lockfiles, test and build commands, CI, templates, ignore patterns and instruction files including symlinks. In an empty repository start with the project purpose. Leave unknown commands out.
2. Ask only about missing decisions. Recommend a choice for each based on what you found. Offer CI and a licence separately if missing. Ask before including shared lessons in a public repository or one of unknown visibility.
3. Draft [context files](references/context.md), [working rules](references/rules.md) and [project files](references/templates.md). State the naming rules from the working rules in the preview and include them in the generated instructions. Offer [attribution protections](references/attribution.md) individually.
4. Match existing sections by meaning. Preserve custom text and local edits. Resolve conflicts with the owner. Show every proposed path and its full resulting contents, omitting unchanged files. Never expose secrets. If a file contains sensitive values, leave it alone and explain the omission.
5. Wait for approval. Recheck the originals and show a fresh preview if they changed. Apply only approved additions in place. Never replace an existing file wholesale. Read back the diff and repeat the comparison. An unchanged second run must produce no edits, duplicate sections or new dates.
6. Offer a milestone and one issue per task using the issue template. List proposed titles, bodies and target repository. With `gh`, check for existing milestones and issues including closed ones before creating anything. Require an explicit yes to each proposed GitHub change. Without access, leave a list to paste.

Never create a GitHub repository, change visibility or push. Leave global instructions, permissions and agent settings alone unless explicitly requested. Offer only the attribution keys as agent settings. Report changes, skipped items and checks run.
