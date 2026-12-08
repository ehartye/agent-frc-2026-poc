# REBUILT 2026 robot project

A design-first FRC project for the 2026 game REBUILT. It is built with Agent FRC 0.174.0 (`256b127`) on the
rules kernel `frc-design-kernel` `bb374cc` (model 33, answers 3).

**Where it stands:** conceptual design. Three robot concepts are ready for the team to choose from. None is
selected.

- [Strategy brief (provisional role)](kickoff/strategy.md)
- [Conceptual design: three candidates, their evidence, break-even points and partner versatility](kickoff/conceptual-design.md)
- [Workflow index](docs/workflow.md)
- Conceptual design showcase: three candidates, their best regional replays and the study pages. It is git-ignored; rebuild it with `scripts/build_showcase_2026.sh`, which also says how to serve it.

## How the evidence was produced

Every rehearsal ran in Agent FRC 0.174.0's kinematic tier against the native 2026 referee, for 166 s per match.
Four project workarounds apply, and each is logged in the team wiki backlog:

1. **A project scenario.** The seeded starter scenario (`kickoff/seeded-cast/scenario.json`) does not play: it
   ends 16–15 with four robots idle all match. Its corridor graph is mirrored, BLUE's HUB shot point is in
   the NEUTRAL ZONE, and two starts overlap the BUMPS.
   [`scripts/build_kickoff_2026.py`](scripts/build_kickoff_2026.py) writes
   [`kickoff/field/scenario.json`](kickoff/field/scenario.json) and its corridor graph from the installed field
   geometry. It uses the native season stock (408 FUEL), field obstacles on (BUMPS crossable; HUB and TOWER
   blocked natively), and an assumed 0.6 speed factor on BUMP edges.
2. **A parallel-study shim.** At 0.174.0, `concept:study` and `meta:discover` crash with more than one
   worker (`ProcessPoolExecutor` has no `imap_unordered`).
   [`scripts/kernel_shim/sitecustomize.py`](scripts/kernel_shim/sitecustomize.py) adds that one method when
   `scripts/kernel_shim` is on `PYTHONPATH`. The plugin's code then runs unchanged.
3. **A `proposal:check` shim.** The same `sitecustomize.py` aliases the missing `game_model.terms` module, so
   `proposal:check` runs at all. Its automatic SHIFT split still does nothing at this kernel, so the
   whiteboard logs the leader-split achievements by hand.
4. **One project behavior.** [`scripts/write_concepts_2026.py`](scripts/write_concepts_2026.py) sets the
   seeded `independent-cycler` to fill to capacity before scoring (`kickoff/behaviors/cycler-full.json`), for
   every candidate. A behavior scaled to each base capacity hid every capacity sweep. A climbing copy
   (`cycler-full-climb.json`) adds `endgame_climb`, because no seeded behavior climbs.

## Rebuild and rerun

Prepare a private game runtime, because other projects on the same machine share and replace the default
one. Then run from the project root:

```sh
export FRC_GAME_RUNTIME=~/.agent-frc/game-runtime-2026poc
node <plugin>/scripts/check-environment.mjs --task game-model --prepare-game-runtime
node <plugin>/scripts/check-environment.mjs --task game-model --install-season 2026
node <plugin>/scripts/seed-cast.mjs --season 2026 --out-dir kickoff/seeded-cast
<runtime python> scripts/build_kickoff_2026.py    # kickoff/field/scenario.json and corridor-graph.json
python scripts/write_concepts_2026.py             # kickoff/concepts/*.json and kickoff/behaviors/cycler-*.json
python scripts/write_studies_2026.py roles ranking break_even bump_speed partners
export PYTHONPATH="$PWD/scripts/kernel_shim"
node <plugin>/scripts/concept-tournament.mjs kickoff/studies/ranking.json \
  --out kickoff/results/ranking.json --html kickoff/results/ranking.html --workers 4 --allow-long --budget-seconds 3600
```

`<runtime python>` is the `python` that `check-environment.mjs --task game-model` reports. A 2026
full-field match takes about 130 s of solver time. The studies in `kickoff/studies/` played 192 matches,
plus 25 in `meta:discover`.
`python scripts/study_table.py kickoff/results/<study>.json` prints a study's ranking.
