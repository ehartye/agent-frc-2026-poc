# REBUILT 2026 robot project

A design-first FRC project for the 2026 game REBUILT, built with Agent FRC 0.169.0 on the rules kernel `frc-design-kernel` `8bd82df`.

**Where it stands:** conceptual design. Three robot concepts are ready for the team's selection. Nothing is selected.

- [Strategy brief (provisional role)](kickoff/strategy.md)
- [Conceptual design: three candidates, their evidence, break-even points and partner versatility](kickoff/conceptual-design.md)
- [Workflow index](docs/workflow.md)
- [Conceptual design showcase](docs/showcase/index.html): three candidates, their best match replays and the evidence page. Rebuild the git-ignored replays with `scripts/build_showcase_2026.sh`.

## How the evidence was produced

Every rehearsal ran in Agent FRC 0.169.0's kinematic tier against the native 2026 referee. Three project workarounds apply to every result, and each is logged in the team wiki backlog:

1. **Kernel shim.** At kernel `8bd82df`, the concept solver asserts the credit-lead state `ach.auto-fuel-leader`, which the same kernel's referee refuses, so no 2026 match can start. [`scripts/kernel_shim/sitecustomize.py`](scripts/kernel_shim/sitecustomize.py) drops only the states the referee refuses. Results are labelled "kernel 8bd82df + credit-lead shim".
2. **Project scenario.** No 2026 scenario or corridor graph ships. [`scripts/build_kickoff_2026.py`](scripts/build_kickoff_2026.py) writes them from the installed field, with the full 360 NEUTRAL ZONE FUEL.
3. **Field obstacles off.** The kinematic tier makes a BUMP a wall, so obstacles are off. The HUB and TOWER are blocked in the corridor graph instead, and BUMP crossings carry an assumed 0.6 speed factor.

## Rebuild and rerun

Prepare a private game runtime: other projects on the same machine share and replace the default one. Then run from the project root:

```sh
export FRC_GAME_RUNTIME=~/.agent-frc/game-runtime-2026poc
node <plugin>/scripts/check-environment.mjs --task game-model --prepare-game-runtime
node <plugin>/scripts/check-environment.mjs --task game-model --install-season 2026
export PYTHONPATH="$PWD/scripts/kernel_shim"
<runtime python> scripts/build_kickoff_2026.py      # kickoff/field/scenario.json and corridor-graph.json
python scripts/write_concepts_2026.py               # kickoff/concepts/*.json
python scripts/write_studies_2026.py                # kickoff/studies/*.json with fresh pins
export AGENT_FRC_PLUGIN=<plugin>
node scripts/run_study.mjs kickoff/studies/ranking.json --out kickoff/results/ranking-final.json --html kickoff/results/ranking-final.html --workers 8
```

`scripts/run_study.mjs` calls the plugin's own `runTournament` with a 2-hour budget. On 0.169.0, `concept-tournament.mjs` kills any study after 900 s; a 2026 match takes about 200 s, and the final ranking took 23 minutes. The studies are `ranking`, `break-even`, `bump-speed` and `partners` in `kickoff/studies/`.

`<runtime python>` is the `python` reported by `check-environment.mjs --task game-model`.
