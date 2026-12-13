# 2026 REBUILT conceptual design: candidates and scoring opportunities

Season pack `2026` (Agent FRC `0.188.0`, `frc-design-kernel` `eed2339`, study schema `agent-frc/concept-study@2`). Comparative
sweep studies run 166 s kinematic matches on the project field ([`field/scenario.json`](field/scenario.json)),
while capability and opportunity studies (`solo-scoring`, `tower-climb-levels`, `human-routes`,
`scoring-windows-rp`) plus all 32 showcase replays execute in 166 s 3D MuJoCo (`physics3d --strict-qc`)
with hydrated official FIRST 3D field CAD in [`artifacts/showcase/replays`](../artifacts/showcase/replays).
**No concept is selected.** That is the team's choice, recorded with `concept:select`.

Role: an independent, high-volume HUB scorer ([`strategy.md`](strategy.md)) expanded with R107-compliant
multi-stage TOWER climbing (`L1 Auto`, `L1/L2/L3 Teleop`, `TRAVERSAL RP`), two-way OUTPOST/CORRAL human
delivery routes (`G425-A`, `G425-B`, `G425-C`, `route.robot-to-corral`), and HUB shift window timing
(`ENERGIZED` & `SUPERCHARGED` RPs).

## The candidates

All candidates are written by [`scripts/write_concepts_2026.py`](../scripts/write_concepts_2026.py) with
R405-compliant `0.063 m` bumper ground clearance (`<= 0.0635 m` / `2.5 in` BUMPER ZONE lower bound) to clear
the `0.1654 m` BUMP crest. All pass `concept:check` (`concepts/checks/*.json`, `7/7` `designIntent` pass,
`0` fail), and every changed value is labelled `assumed` with its basis.

### Core FUEL cyclers (baseline tournament)

All base candidates play [`behaviors/cycler-full.json`](behaviors/cycler-full.json) (fill to capacity
before scoring, no climb by default):

| | trench-turret | bump-hopper | trench-drum (v2) |
| --- | --- | --- | --- |
| Idea | Shortest lane, fires on the move | Banks a huge load through the closed SHIFTS | Low, light, empties fastest |
| Stowed height | 0.50 m (TRENCH-legal) | 0.70 m (BUMPS only; 0.75 m max) | 0.50 m (TRENCH-legal) |
| Bumper clearance | 0.063 m (R405-legal) | 0.063 m (R405-legal) | 0.063 m (R405-legal) |
| Mass (assumed) | 46–51 kg | 48–52 kg | 42–47 kg |
| FUEL capacity | 35 | 70 | 50 |
| Shooter | Turret ±180°, 0.2 s per FUEL | Hood 50–75°, 0.12 s per FUEL | Drum, fixed 65° hood, 0.08 s per FUEL |
| Accuracy (assumed) | 0.88 standing, 0.80 moving | 0.90 from a stop | 0.88 from a stop |
| Climb | none | LEVEL 1 hook (0.74 m reach, off by default) | none |

Reference: the seeded median cycler (17 FUEL, turret) running the seeded `independent-cycler`.

### Opportunity variants (`scripts/write_concepts_2026.py`)

- **`bump-hopper-l2`** ([`concepts/bump-hopper-l2.json`](concepts/bump-hopper-l2.json),
  [`behaviors/cycler-l2-climb.json`](behaviors/cycler-l2-climb.json)): Tall 70-FUEL BUMP-crosser (`0.70 m` stowed, `49–52 kg`)
  with an R107-compliant 2-stage climber (`maxHeight = 0.75 m <= 0.762 m`, `reachHeight = 0.74 m`,
  `multiStage: true`, `maxStages: 2`, `climbTime: 4.0 s`) targeting `thing.rung-mid blue 1` (20 pts).
- **`trench-climber-l3`** ([`concepts/trench-climber-l3.json`](concepts/trench-climber-l3.json),
  [`behaviors/cycler-auto-l1-teleop-l3.json`](behaviors/cycler-auto-l1-teleop-l3.json) &
  [`behaviors/cycler-l3-climb.json`](behaviors/cycler-l3-climb.json)): Low `0.50 m`
  TRENCH-capable 35-FUEL scorer (`0.60 m` narrow frame, `47–51 kg`, `±35°` aim trim) with a compact
  R107-compliant 3-stage telescoping climber (`maxHeight = 0.75 m <= 0.762 m`, `reachHeight = 0.74 m`, `climbTime: 4.5 s`)
  supporting **AUTO L1 (15 pts)**, Teleop unlatch (`unlatchAfterAuto: true`), and **TELEOP L3 (30 pts)** =
  45 solo TOWER pts (`thing.rung-high blue 1`).
- **`outpost-banker`** ([`concepts/outpost-banker.json`](concepts/outpost-banker.json),
  [`behaviors/banker-corral.json`](behaviors/banker-corral.json)): Fast `0.50 m` TRENCH-capable 45-FUEL
  collector/feeder (`43–48 kg`, `4.9 m/s`, `0.16 s/FUEL` intake) with both a ranged HUB shooter and a front
  low-release corral placer (`route.robot-to-corral` into `thing.corral` during closed HUB windows).

## Ranking & Solo 3D Baseline

[`results/ranking.json`](results/ranking.json) ([page](results/ranking.html)): 72 kinematic matches across
`regional` and `strong-opponents` over seeds 1–6, paired with strict-QC 3D MuJoCo consequential replays
and [`results/solo-scoring.json`](results/solo-scoring.json) (`physics3d`, seeds 1–3, 18/18 QC PASS):

| Candidate | Mean margin (kinematic) | 95 % interval | Regional | Strong | Solo 3D margin (`physics3d`) | 3D alliance replay (`strict-qc`) |
| --- | --- | --- | --- | --- | --- | --- |
| **trench-drum v2** | **+141.0** | 123.5 to 158.5 | +150.0 | +132.0 | **+309.3** | `trench-drum-s6` (`428–348`) |
| bump-hopper | +81.0 | 56.4 to 105.6 | +108.2 | +53.8 | +271.0 | `bump-hopper-s4` (`456–323`) |
| trench-drum v1 (25 FUEL) | +77.3 | 57.5 to 97.2 | +98.0 | +56.7 | +231.7 | `trench-drum-v1-s3` (`412–336`) |
| trench-turret | +67.1 | 46.8 to 87.3 | +95.7 | +38.5 | +230.7 | `trench-turret-s1` (`410–287`) |
| bump-hopper with climb | +63.8 | 40.6 to 86.9 | +91.3 | +36.2 | +254.3 | `bump-hopper-climb-s6` (`404–317`) |
| median reference | −24.6 | −43.4 to −5.7 | −1.8 | −47.3 | +121.3 | `median-reference-s1` (`331–324`) |

- **Drum v2 leads in both kinematic (`+141.0`) and solo 3D (`+309.3`)**, with 0 violations, 0 rim/wall
  collisions, and max peak pitch `<= 28.62°` across all packed `physics3d` replays.

## 3D Scoring-Opportunity Studies (`physics3d`, `--strict-qc`)

All three scoring-opportunity studies executed 100% in 3D MuJoCo with `--strict-qc` and `--pack-all-contexts`,
passing `matchQc` with `0` QC failures and `0` rule violations (`totalViolations: 0`) across all 40 matches:

1. **TOWER Climb Levels & TRAVERSAL RP** ([`results/tower-climb-levels.json`](results/tower-climb-levels.json),
   [page](results/tower-climb-levels.html)): 16 matches across `solo` (`field/scenario-tower-solo.json`) and
   `alliance-traversal` (`field/scenario-traversal.json`), `16/16` QC PASS, `0` violations, **100% `award.traversal-rp`
   in `alliance-traversal` across all 4 roles** (`meanRp: 5.0` overall).
   - `bump-hopper-climb`: `+272.8` mean margin (`+268.0` solo, `+277.5` alliance), earning `award.tower-level-1-teleop` (10 pts) and `award.traversal-rp`.
   - `trench-climber-l3-auto-and-l3`: `+264.0` mean margin (`+229.5` solo, `+298.5` alliance), earning
     `award.tower-level-1-auto` (15 pts), unlatching at TELEOP, and climbing to `award.tower-level-3` (30 pts)
     for **45 solo TOWER pts** plus `award.traversal-rp`.
   - `trench-climber-l3-teleop` ([`behaviors/cycler-l3-climb.json`](behaviors/cycler-l3-climb.json)): `+241.5` mean margin (`+239.5` solo, `+243.5` alliance), earning `award.tower-level-3` (30 pts) and `award.traversal-rp`.
   - `bump-hopper-l2`: `+232.0` mean margin (`+260.5` solo, `+203.5` alliance), earning `award.tower-level-2` (20 pts) and `award.traversal-rp`.
2. **OUTPOST / CORRAL Human Routes & Banking** ([`results/human-routes.json`](results/human-routes.json),
   [page](results/human-routes.html)): 16 matches across 4 isolated route scenarios (`chute-feed`,
   `corral-floor-feed`, `wall-throw-field`, `wall-throw-hub`), `16/16` QC PASS, `0` violations (`req.g303-d` fixed by starting `outpost_b1` on the BLUE starting line `[4.6898, 2.8]`).
   - `trench-drum-cycler`: `+336.1` mean margin (`344` chute/corral, `318` wall-field, `338.5` wall-hub).
   - `outpost-banker-corral`: `+206.8` mean margin, banking FUEL into `thing.corral` via `route.robot-to-corral`
     during closed HUB windows while Referee credits `ALLOWED` `route.g425-b-bottom-opening`, `ALLOWED` `route.g425-a-chute`, and `route.g425-c-over-alliance-wall` (`humanShots == humanScored`).
3. **HUB Shift Windows & RP Thresholds** ([`results/scoring-windows-rp.json`](results/scoring-windows-rp.json),
   [page](results/scoring-windows-rp.html)): 8 matches across `auto-leader` and `not-auto-leader`,
   `8/8` QC PASS, `0` violations, comparing `trench-turret` and `outpost-banker`.
   - `auto-leader`: BLUE wins Auto (`award.fuel-auto`: `82–84` pts), scores in SHIFTs 2 & 4
     (`award.fuel-teleop-auto-leader`: `205–264` pts) + `award.fuel-teleop-both-active` (`105–132.5` pts),
     and hits **100% `award.energized-rp` + 100% `award.supercharged-rp`** (`>= 360` FUEL).
   - `not-auto-leader`: RED wins Auto, activating BLUE in SHIFTs 1 & 3 (`award.fuel-teleop-not-auto-leader`:
     `117–129` pts) + `award.fuel-teleop-both-active` (`63–83.5` pts) + `award.fuel-auto` (`31–43.5` pts) and
     earning **100% `award.energized-rp`**.

## Break-even points, BUMP speed, and Partner versatility

The baseline sweep studies remain preserved alongside the new 3D opportunity studies:
- [`results/break-even.json`](results/break-even.json) ([page](results/break-even.html))
- [`results/bump-speed.json`](results/bump-speed.json) ([page](results/bump-speed.html))
- [`results/partners.json`](results/partners.json) ([page](results/partners.html))
- [`results/roles.json`](results/roles.json) ([page](results/roles.html))

## QC Summary

- [`artifacts/qc-telemetry-report.json`](../artifacts/qc-telemetry-report.json): `32` packed `physics3d`
  replays (`18` solo, `14` multi-bot), **`allQcPassed: true`**, **`allSoloIsoPassed: true`**,
  **`totalViolations: 0`**, `maxPeakPitchDeg: 28.62°` (`< 35°`), `totalRimOrWallCollisions: 0`.
- [`artifacts/solo-scoring-qc.json`](../artifacts/solo-scoring-qc.json): `6` packed solo `physics3d` runs,
  `allQcPassed: true`, `allIsoPassed: true`, `totalViolations: 0`, `maxPeakPitchDeg: 28.62°`, `totalRimOrWallCollisions: 0`.
