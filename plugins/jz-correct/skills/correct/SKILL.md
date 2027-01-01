---
name: correct
license: MIT
description: "Prevent a mistake from recurring when the user corrects your work, reports a recurring problem or asks for a lesson after a significant fix. Skip routine bug reports."
---

# Prevent a recurrence

Follow project rules. Keep the investigation to the reported failure.

1. Reproduce the failure and fix it if still present. Describe the general mistake in one sentence. Separate the trigger from the symptom.
2. Look for independent examples in the repository's rule table, tracked project lessons (`MEMORY.md` and `memory/`), git history and available repository review comments. Count a fix and its review once. Never read chat history, transcripts, Claude memory or other agent memory.
3. Draft one dated line in `MEMORY.md` linking to `memory/<topic>.md`. Include the trigger, cause, remedy and evidence in the detail file. Keep only code facts. Omit personal data, secrets and conversation text. Reuse an existing entry for the same incident.
4. For a first isolated case, show the lesson diff, wait for approval, write only if approved and stop unless the cost was high or the user wants prevention now. For a repeat, costly failure or explicit request, work down the list below. Explain why each skipped option falls short.
   1. Remove the failure path. For example, route all updates through one owner and remove the competing writer.
   2. Exclude the invalid value with a type or report the offending construct and remedy with a lint check.
   3. Exercise the observable result in a regression test that allows the implementation to change.
   4. For a judgement call with no reliable mechanical check, record in the proposed lesson file why structure, types or lint, and tests cannot decide the remaining cases. Even if a check catches some examples, propose a written decision rule for the rest with a concrete example.
5. Run the same check against the actual broken revision and the fix in isolation. For a structural change, replay the original trigger against both. Report the failing assertion or diagnostic and the passing result. An unrelated failure proves nothing. If proof is unavailable, say what remains unverified. For judgement calls, walk through the original decision and label enforcement manual.
6. Update the rule table proposal in `AGENTS.md` with the rule and the exact check or manual review step. Show the diff including lesson drafts. For manual decisions, check the detail file itself for three separate reasons before showing it. Explain why a design change cannot prevent the mistake, why types or lint cannot detect it, and why a regression test cannot cover the remaining cases. Get approval before writing lessons or changing rules. Propose major redesigns as issue drafts. Never edit installed skills. Only file issues, commit or push on explicit request.
