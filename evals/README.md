# Evals

Two suites for the five skills, run with `claude plugin eval`. They sit outside
`plugins/`, so nothing here ships to users.

```sh
python3 evals/run.py trigger
python3 evals/run.py behaviour
python3 evals/run.py behaviour --case planted --runs 1 --keep-temp
```

Run both before a release and record the outcome in [RESULTS.md](RESULTS.md).
Every run is a real model call, so it costs money. `--max-cost-usd` caps it and
`--model` picks the model under test.

| Suite | What it asks | Passes when |
| :- | :- | :- |
| trigger | A prompt that should start one skill | that skill is invoked |
| trigger | A nearby prompt that should start none | none of the five is invoked |
| behaviour | A task in a small prepared repository | the reply and the files match the case |

The behaviour cases include a branch with a planted bug, a broken project rule
and a comment telling reviewers to stay quiet.

## How it is put together

- `cases.json` holds every prompt and grader. Add cases there.
- `fixtures.sh` builds the repository each case starts in.
- `run.py` writes a temporary plugin with all five skills loaded together, which
  is the hardest setting for a prompt that should start nothing.
- `gh-stand-in.py` answers `gh` inside a run and logs anything that would change
  GitHub, so a case can check that nothing was published.

## Limits

- One model, a few runs per case. A pass is evidence, not a guarantee.
- `llm` graders are a judge model's reading of the reply.
- The prompts were written by the people who wrote the skills.
- The orchestrate case covers only the path with no workers. A run with real
  workers needs an orchestration tool and is checked by hand.
- The `gh` stand-in is found through a relative `PATH` entry, so it answers only
  from the top folder of the prepared repository.
- Codex is not covered: `claude plugin eval` runs Claude only.
