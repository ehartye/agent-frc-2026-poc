# REBUILT 2026 robot project

A design-first FRC project for the `2026` game **REBUILT**.

**Where it stands:** **preliminary design `Outpost Banker 1.0` effective — ready for detailed design in Fusion.** Five robot concepts (`outpost-banker`, `trench-drum`, `trench-climber-l3`, `bump-hopper-l2`, `trench-turret`) plus `median-reference` were checked, solo-verified in 3D MuJoCo, and ranked; the team selected `#1 outpost-banker` ([`kickoff/concept-selection.json`](kickoff/concept-selection.json)), promoted it to whole-robot blockout `Outpost Banker 1.0` (`48` solids, `45.115 kg`, `486.6 mm` max height, `249.5 mm` max reach), verified `floor_acquire` (planar) and `corral_bank` (planar + 3D MuJoCo) `17/17` bracket checks, passed the stage gate (`3/3` readiness criteria met), and marked release `1.0` **effective**.

- [Strategy brief (provisional role)](kickoff/strategy.md)
- [Conceptual design: candidate pool, ConOps, 3D studies, ranking & selection](kickoff/conceptual-design.md)
- [Solo 3D expected-vs-actual audit (18/18 PASS)](kickoff/solo-evaluation.md)
- [Preliminary design interactive review (`Outpost Banker 1.0`, effective)](docs/preliminary-design/index.html)
- [Detailed design handoff (`Outpost Banker 1.0`)](cad/preliminary-design/releases/1.0/HANDOFF.md)
- [Workflow index](docs/workflow.md)

## How the evidence was produced

Every match rehearsal runs `166 s` against the `2026` field rules and geometry:

1. **Project field ([`scripts/build_kickoff_2026.py`](scripts/build_kickoff_2026.py)):** builds `kickoff/field/` from the 2026 field geometry with the native `408`-FUEL stock (`360` neutral zone + `24` per DEPOT + preloads + staffed CHUTE feeds), field obstacles active, R405-compliant `0.063 m` bumper ground clearance, and an assumed `0.6` BUMP edge speed factor.
2. **Concepts and behaviors ([`scripts/write_concepts_2026.py`](scripts/write_concepts_2026.py)):** writes the candidate pool in `kickoff/concepts/` and behaviors in `kickoff/behaviors/` (`cycler-full.json` fills to capacity with `when_closed: "defer"` and `stage_lead_s: 2.5 s`, plus climb, `banker-corral.json`, `cycler-human-route.json`, and `ferry-feeder.json` variants).
3. **Study definitions ([`scripts/write_studies_2026.py`](scripts/write_studies_2026.py)):** generates all nine study specs in `kickoff/studies/` with SHA-256 input pins (`roles`, `solo-scoring`, `tower-climb-levels`, `human-routes`, `scoring-windows-rp`, `ranking`, `break-even`, `bump-speed`, `partners`), pairing `physics3d --strict-qc` capability verification with multi-seed comparative sweeps.

## Regenerating project inputs and tables

Run with Python `>= 3.14` (and the 2026 game kernel installed in your Python environment):

```sh
python scripts/build_kickoff_2026.py
python scripts/write_concepts_2026.py
python scripts/write_studies_2026.py roles solo_scoring tower_climb_levels human_routes scoring_windows_rp ranking break_even bump_speed partners
bash scripts/build_showcase_2026.sh
python scripts/study_table.py kickoff/results/ranking.json kickoff/results/solo-scoring.json
```

`scripts/build_showcase_2026.sh` regenerates the field, concept, and study inputs and runs the corridor-graph clearance checks for both `0.50 m` TRENCH-stowed and `0.75 m` tall envelopes.
