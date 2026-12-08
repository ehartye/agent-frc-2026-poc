# Break-even, BUMP-cost and partner-versatility studies

These three studies answer two questions about the candidates in [`kickoff/conceptual-design.md`](../../kickoff/conceptual-design.md):

1. How accurate or how fast must bump-hauler and turret-trench be to beat trench-drum, and what BUMP-crossing cost separates the TRENCH robots from the BUMP robot?
2. How much does each candidate's margin depend on who its alliance partners are?

| Study | What varies | Matches |
| --- | --- | --- |
| [`study.json`](study.json) | turret-trench and bump-hauler shot success and seconds per FUEL (explicit `conceptSweeps` axes); trench-drum held at base | 18 candidates × 3 contexts × 3 seeds = 162 |
| [`bump-study.json`](bump-study.json) | loaded BUMP crossing at 15, 30, 45 and 60% speed (scenario variants from `scripts/build_kickoff_2026.py`) | 3 × 4 × 3 = 36 |
| [`bump-study-route30.json`](bump-study-route30.json) | the BUMP study again with the candidates' stock route limit at 30 m (at 14 m a slow BUMP left TRENCH robots idle). The engine applies BUMP speed to route choice only, so neither run measures crossing time | 36 |
| [`partner-study.json`](partner-study.json) | B2/B3 partner casts in [`kickoff/ecosystems/`](../../kickoff/ecosystems/): weak, mid, strong, mixed, ferry, and two of each candidate's archetype | 3 × 8 × 3 = 72 |

## Why a project script

Agent FRC 0.165.0 already has the analysis: `concept:study`'s `analyzeTournament` reports competitive ranges, break-evens and "overtakes" values. Partner casts are native study contexts (`ecosystem` pins). Three things stopped the native command on 2026, all logged on the Agent FRC wiki backlog:

- It withholds the analysis unless every trial is complete, and every 2026 trial is open for judge-only observations (`agent-frc-concept-study-2026-never-ranks`, `agent-frc-break-even-unreachable-2026`).
- It plays the whole study in one evaluator call with a 300 s timeout (`agent-frc-concept-study-eval-timeout`).
- It cannot sweep a field premise such as BUMP cost, and it has no partner-spread measure (`agent-frc-partner-versatility-sweep`).

[`native_shards.mjs`](native_shards.mjs) therefore calls the plugin's own `expandConceptStudy`, evaluator (`scripts/concept_study_eval.py evaluate`) and `analyzeTournament`, unchanged. It plays one context × seed × 3-candidate chunk per process, fills each cell's margin from its trial's complete paid score, and treats each context × seed as one paired context. It adds a bootstrap over those paired contexts (intervals for each break-even) and the spread of each candidate's mean margin across contexts.

```sh
PYTHON=<prepared runtime python> node experiments/break-even/native_shards.mjs run \
  --plugin <agent-frc plugin root> --study experiments/break-even/study.json \
  --out kickoff/evidence/break-even/study-results.json --workers 14
```

## Reading a break-even

`native.competitiveRanges[]` holds one row per swept quantity. A candidate is competitive at a value when its mean margin there is at least the runner-up's. For a candidate behind the leader, `overtakes.low` / `overtakes.high` is the nearest swept value at which it would match or beat the leader, or `null` when no swept value does. For the leader, `breakEven` is where it stops leading. `bootstrap.intervals[]` gives the 10th–90th percentile of that value across resamples, and how often it was `null`. Swept values below 0.1 s per FUEL all play as 10 FUEL/s, because the engine fires once per 0.1 s tick.
