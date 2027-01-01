# Project files

Adapt to existing template locations and formats. Replace examples with project facts.

## README.md

```markdown
# Project name

What the project does and who uses it.

## Getting started

Prerequisites and the shortest verified example.

## Checks

Test and build commands with expected results.
```

## .github/ISSUE_TEMPLATE/task.md

```markdown
---
name: Task
about: Describe one outcome and how to verify it
---

Use a plain sentence for the title and assign a descriptive milestone. Omit type prefixes on both.

## Outcome

## Tasks

- [ ] Describe an observable acceptance check
```

## .github/pull_request_template.md

```markdown
<!-- Use a type without scope, as in fix: handle empty input on fix/empty-input. -->
<!-- Keep one link per issue. Replace n and remove unused placeholders. -->
Closes #n
Refs #n

## Tasks

- [ ] Copy each issue task and explain any unfinished item

## Verification

- Ran and observed:
- Did not run:
- Screenshots inspected for visual changes:

## Merge risk
```

For optional CI, draft a read-only job using the detected runtime, lockfile and verified checks. For a licence, confirm the licence and rights holder before proposing the full text.
