# REBUILT 2026 robot project

A design-first FRC project for the `2026` game **REBUILT**.

**Where it stands:** **preliminary design `Outpost Banker 1.4` effective — ready for detailed design in Fusion, with complete `CP1 -> CP2 -> CP3a -> CP3b -> CP4` Kickoff storyboard approved.** Seven concepts (`outpost-banker`, `trench-drum`, `trench-climber-l3`, `bump-hopper-l2`, `trench-turret`, `median-cycler`, `bump-hopper`) pass `concept:check` (`7/7` valid & feasible, turret/hopper clearance verified under kernel `972af0a4a0eeb21f1cde0302032cf483f664017f`); `solo-scoring` passes `18/18` 3D MuJoCo Strict QC (`selfHitCount: 0` across all 18 trials); `ranking` evaluates 72 paired kinematic matches (`71/72` Strict QC pass, `0` rule violations, `0` self-hits across all 432 robot-matches; 1 non-focal partner `B3` endgame `stop` finding on `bump-hopper-l2 regional s1` `[156.3, 162.9]`); the team selected `outpost-banker` ([`kickoff/concept-selection.json`](kickoff/concept-selection.json), `#3` overall at `+39.83` mean margin, `+66.17` regional, `3.750` mean RP), preserved `Outpost Banker 1.0`, `1.1`, `1.2`, and `1.3` as superseded baselines (`1.2` unstepped `Z = 492 mm` `turret_well_front` fails `v0.196.0` `cargo.launchPorts` at `-68.23 mm`; `1.3` introduced the stepped turret well prior to `cargo.launchPorts`), and promoted `Outpost Banker 1.4` (`82` solids, `44.76 kg` loaded [`39.60 kg` dry + `5.16 kg` stationary `fuel_payload` on `structure`], full-height `Z = 492 mm` enclosed open-top hopper walls, stepped rear `turret_well` shroud with first-class `cargo.launchPorts` `hub_turret_launcher` clearing `12.61 mm` min across `+/-35 deg` yaw x `55-72 deg` elevation, `24` discrete non-overlapping `150.114 mm` FUEL spheres, `bayContainmentOk = true`, `packedGridCount = 26 >= 24`, hydrated official `2026` field GLB in the preliminary viewer), verified `floor_acquire` (planar) and `corral_bank` (planar + 3D MuJoCo), passed the `3/3` stage gate, and marked release `1.4` **effective**.

- [Strategy brief (provisional role)](kickoff/strategy.md)
- [Conceptual design: candidate pool, ConOps, 3D studies, ranking & selection](kickoff/conceptual-design.md)
- [Solo 3D expected-vs-actual audit (18/18 PASS)](kickoff/solo-evaluation.md)
- [Interactive conceptual design showcase (CP1–CP4)](docs/concept/index.html)
- [Preliminary design interactive review (`Outpost Banker 1.4`, effective)](docs/preliminary-design/index.html)
- [Detailed design handoff (`Outpost Banker 1.4`)](cad/preliminary-design/releases/1.4/HANDOFF.md)
- [Controlled failing launch-cone regression (`Outpost Banker 1.2`)](cad/preliminary-design/releases/1.4/records/regression-1.2-launch-cone.json)
- [Superseded baselines (`Outpost Banker 1.3` / `1.2` / `1.1` / `1.0`)](cad/preliminary-design/releases/1.3/design.json)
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
