# REBUILT 2026 robot project

A design-first FRC project for the 2026 game REBUILT. It is built with Agent FRC 0.176.0 (`9e695060`) on the
rules kernel `frc-design-kernel` `bd608d1` (model 33, answers 3).

**Where it stands:** conceptual design. Three robot concepts are ready for the team to choose from. None is
selected.

- [Strategy brief (provisional role)](kickoff/strategy.md)
- [Conceptual design: three candidates, ranking, break-even points, partner versatility, climb value](kickoff/conceptual-design.md)
- [Workflow index](docs/workflow.md)
- **Showcase:** the candidates, two best regional replays each and the study pages. It is git-ignored (about 150 MB); rebuild it with `scripts/build_showcase_2026.sh`, which also says how to serve it.

## How the evidence was produced

Every rehearsal ran in the kinematic tier against the native 2026 referee, for 166 s. Two project choices
apply, each logged in the team wiki backlog:

1. **A project field.** The seeded starter scenario plays, but scores only about 120 a side, and four robots
   overlap field solids. [`scripts/build_kickoff_2026.py`](scripts/build_kickoff_2026.py) builds
   `kickoff/field/` from the installed geometry, with the native stock, field obstacles on and an assumed 0.6
   BUMP edge factor.
2. **One project behavior.** [`scripts/write_concepts_2026.py`](scripts/write_concepts_2026.py) sets the
   seeded cycler to fill to capacity (`cycler-full.json`) and removes its seeded climb, so capacity sweeps
   mean something. `cycler-full-climb.json` keeps the climb.

No kernel or plugin shim is needed on 0.175.0.

## Rerun

```sh
export FRC_GAME_RUNTIME=~/.agent-frc/game-runtime-2026poc   # private: other projects share the default
node <plugin>/scripts/check-environment.mjs --task game-model --prepare-game-runtime
node <plugin>/scripts/seed-cast.mjs --season 2026 --out-dir kickoff/seeded-cast
<runtime python> scripts/build_kickoff_2026.py
python scripts/write_concepts_2026.py
python scripts/write_studies_2026.py roles ranking break_even bump_speed partners
node <plugin>/scripts/concept-tournament.mjs kickoff/studies/ranking.json \
  --out kickoff/results/ranking.json --html kickoff/results/ranking.html --workers 4 --allow-long
```

A full-field match takes about 18–22 s of solver time. Studies on 3–4 workers took 2–11 minutes each; under a saturated CPU three of them
stopped in a pre-match step (`spawnSync ... ETIMEDOUT`) and passed on retry. `python scripts/study_table.py kickoff/results/<study>.json` prints a
ranking.
