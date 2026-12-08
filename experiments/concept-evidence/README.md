# Concept evidence runner

`run_matrix.py` plays concept candidates through Agent FRC's `concept-rehearsal.mjs match` (kinematic), several matches at once, and keeps a compact summary of each match: paid score and margin, completeness, violations, B1 shots and climb, where B1 fired from (G407 check) and its time diagnostics. The match traces are deleted after summarising.

It is an agent tool, not a project command: it needs the installed plugin and the prepared game runtime.

```sh
PYTHON=<prepared runtime python> <that python> -I experiments/concept-evidence/run_matrix.py <project root> <plugin root> <out.json> [--final | --sweeps | --climb-contrast | --turret-check | --v3] [--only ROLE] [--workers N]
```

| Mode | Writes | Plays |
| --- | --- | --- |
| (none) | `kickoff/evidence/matrix.json` | reference cycler and the v1 candidates, 2 contexts × seeds 1–3 |
| `--sweeps` | `kickoff/evidence/sweeps.json` | single-premise variants, regional context, seed 1 |
| `--climb-contrast` | `kickoff/evidence/climb-contrast.json` | turret and hauler with and without a climb |
| `--final` | `kickoff/evidence/final.json`, `final-bump-hauler.json` | role cards, seeds 4–6, bump-hauler v2 |
| `--turret-check` | `kickoff/evidence/turret-check.json` | turret at 0.88 accuracy without a climb |
| `--v3` | `kickoff/evidence/v3.json` | trench candidates at 21 in over 3 contexts; hauler in slow-bumps |

The script grew mode by mode during the study, and its role table changed between runs: bump-hauler was paired with the climbing behavior until v2 dropped its climber. Each output records the pins of the files it played. [`kickoff/evidence/summary.json`](../../kickoff/evidence/summary.json) says which output supplies each final number.
