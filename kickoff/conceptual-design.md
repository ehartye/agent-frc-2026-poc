# 2026 REBUILT conceptual design: three candidates

**Status: three candidates ready for the team's selection. Nothing is selected.** Break-even points and partner versatility: [break-even and versatility note](break-even-and-versatility.md). The modelled field ranks them close together, inside its own uncertainty. It cannot decide between them; the premises listed under [What decides it](#what-decides-it) can. `concept:select` cannot record a choice yet, because `concept:study` withholds its ranking for every 2026 match (see [Tool limits](#tool-limits)). Read [the strategy brief](strategy.md) first. The role here is provisional.

## Concept of operations

**Role:** independent HUB scorer in BLUE slot 1, provisional ([strategy brief](strategy.md)). **Scored event:** FUEL entering the active BLUE HUB opening (`thing.hub-opening blue 1`, 1.829 m) and passing its sensor array. **Fallback:** wait full and staged while the HUB is inactive, or feed partners.

One FUEL's path:

1. **Approach.** From the ROBOT STARTING LINE (x ≈ 4.75 m), drive to the DEPOT (AUTO) or through a TRENCH (0.565 m clearance) or over a BUMP to the NEUTRAL ZONE staging block (x ±0.91 m, y ±2.31 m).
2. **Capture.** A full-width floor intake sweeps FUEL from the carpet into the hopper.
3. **Retention.** The hopper fills to a batch (12 FUEL before the robot heads to score) or to capacity.
4. **Transfer.** A powered floor feeds the shooter, 0.1–0.15 s.
5. **Placement.** Back in the ALLIANCE ZONE (G407), the robot stops at the shooting spot about 1.8 m from the HUB centre, aims and empties the hopper while the HUB is active.
6. **Reset.** Scored FUEL drops back into the NEUTRAL ZONE. If the HUB is inactive, the robot waits full and fires when the next window opens.

The robot can drive while intaking, but a stopped shooter cannot score while driving. The alliance shares one shooting spot and one TOWER approach.

## The candidates

Each is a `frc-design-kernel/concept@1` file in [`concepts/`](concepts/). Every number carries a label and a basis. Each allocation is modelled on a 2026 archetype from the private FRC wiki page `compendium-2026-rebuilt` (top-20 championship robots).

| | **trench-drum** (v3) | **turret-trench** (v3) | **bump-hauler** (v2) |
| --- | --- | --- | --- |
| Allocation | Fixed multi-stream drum, mid hopper, fits under the TRENCH full | Single-stream turret, smaller hopper, fits under the TRENCH, LEVEL 1 climb | Tall net hopper, wide fixed dumper, BUMPS only |
| Gives up | Shooting on the move, turret, TOWER | Peak throughput | TRENCH routes, TOWER |
| Archetype | 1768, 254, 9470, 2910 | 2056, 125 | 7769, 6369; no climb like 254, 2910, 9470 |
| Frame / height | 27 × 27 in / **21 in, required** | 26 × 26 in / **21 in, required** | 27 × 27 in / 27 in stowed, 29.5 in net |
| Hopper | 40 FUEL | 30 FUEL | 50 FUEL (tool maximum; evidence 60–70) |
| Shooter (premise) | ~22 FUEL/s, stopped, 0.88 | ~12 FUEL/s turret ±170°, 0.85 | ~25 FUEL/s, stopped, 0.88 |
| Intake (premise) | 24 in, ~12.5 FUEL/s | 22 in, ~11 FUEL/s | 25 in, ~14 FUEL/s |
| Endgame | none | LEVEL 1, 3 s | none |
| Mass budget | 86–109 lb (75–95% of the 115 lb R103 limit) | same | same |

### Official limits screen (design intent)

`concept:check` against the native 2026 rules (kernel `dbf91e7`, `event.regional-district`). The screen does not read a concept's own body. Hand-written design-intent claims ([`limits/claims/`](limits/claims/)) give numeric margins for the rules a concept can decide. They are not inspection evidence, and coverage stays **open** until the robot is measured. Results: [`limits/`](limits/).

| Rule | Limit | trench-drum | turret-trench | bump-hauler |
| --- | --- | --- | --- | --- |
| R104 starting perimeter | 110 in | PASS, 2 in spare | PASS, 6 in spare | PASS, 2 in spare (v1 at 28 × 28 in had 112 in) |
| R104 / R107 height | 30 in | PASS, 9 in spare | PASS, 9 in spare | PASS, **0.5 in spare** |
| R105 extension | 12 in | PASS, 2 in | PASS, 2 in | PASS, 2 in |
| R103 robot weight | 115 lb | PASS at budget max | PASS | PASS |

Each screen also lists 162 rules that need measured claims (CANNOT_TELL) and 158 that inspectors or referees judge.

## Rehearsal evidence

**Engine.** Agent FRC 0.165.0 `concept-rehearsal.mjs match --mode kinematic`, on the full native field with the native `game_model` referee: six robots, 408 FUEL, 163 s, active-HUB shifts and TOWER assessment. The candidate plays B1 and nothing else changes.

**Contexts.** Three contexts, six field seeds each, so 18 paired matches per candidate:
- **regional-peers:** two mid-pack partners against three mid-pack opponents.
- **strong-defended:** two championship-class cyclers and a corridor-warden defender on RED. That defender draws a 15-point MAJOR FOUL in AUTO every match, the same for every B1.
- **slow-bumps:** regional peers, with BUMP edges weighted at 30% speed in route planning. **Correction:** the engine uses that weight only to choose routes; robots still cross BUMPS at full speed ([break-even note](break-even-and-versatility.md#bump-crossing)). So this context tests TRENCH-capable robots routing through the TRENCH, not a slower BUMP.

Every paid score was complete, and no candidate launched from outside its ALLIANCE ZONE. Inputs: [`scenario.json`](scenario.json), [`scenario-strong-defended.json`](scenario-strong-defended.json) and [`scenario-slow-bumps.json`](scenario-slow-bumps.json), built by [`../scripts/build_kickoff_2026.py`](../scripts/build_kickoff_2026.py). Runner: [`../experiments/concept-evidence/`](../experiments/concept-evidence/README.md). Results: [`evidence/summary.json`](evidence/summary.json).

| B1 | Mean margin (18) | Regional | Strong + defended | Slow bumps | Worst | Climbs |
| --- | --- | --- | --- | --- | --- | --- |
| **trench-drum** v3 | **65.4** | 61.0 | 66.7 | 68.5 | +28 | — |
| **bump-hauler** v2 | **60.0** | 65.7 | 54.3 | 60.0 | +3 | — |
| **turret-trench** v3 | **50.7** | 42.0 | 44.3 | 65.7 | +11 | 17 of 18 |
| reference mid-pack cycler (12) | −17.3 | 4.2 | −38.8 | — | −114 | — |

Paired by context and seed:

| Comparison | Mean difference | Std. error | Wins |
| --- | --- | --- | --- |
| trench-drum − bump-hauler | +5.4 | 7.4 | 10 / 18 |
| trench-drum − turret-trench | +14.7 | 8.2 | 11 / 18 |
| bump-hauler − turret-trench | +9.3 | 8.4 | 13 / 18 |
| each candidate − reference cycler (12) | +60 to +81 | 13–15 | 12 / 12 |

**Reading it.**
- **All three candidates clearly beat a mid-pack cycler,** by 60–81 points in every pairing.
- **trench-drum and bump-hauler are not separable** (+5.4 ± 7.4). The slow-bumps context could not favour the trench robot, because BUMP crossings are never actually slowed.
- **turret-trench's gap comes from its premises, not its allocation.** Given the same 0.88 accuracy and no climb, it averaged 60.6 over 12 pairs: −1.2 ± 11.2 against trench-drum and +0.6 ± 12.0 against bump-hauler ([`evidence/turret-check.json`](evidence/turret-check.json), v1.4 height). Its lower assumed accuracy (0.85) and its climb account for the rest.
- **Field seeds alone spread one candidate's margin by ±25 points.** Treat any single-match difference smaller than that as noise.

### Trench use was checked, not assumed

In a replay at seed 1, the trench robots crossed under the TRENCH at 21 in (10 frames in the regional context, 37 with slow bumps). At their v1 heights of 21.5 and 21.75 in they never did. The route planner keeps a 0.02 m clearance margin under the 0.565 m arm, so it refused every TRENCH edge without saying so. The bump-hauler never uses the TRENCH, as intended. The kinematic engine models a BUMP as a slower edge only. Every peak pitch was 0°, so whether a loaded robot crosses a BUMP cleanly is untested.

### Single-premise sweeps (v1 heights, regional, seed 1: indicative only)

One seed against ±25 points of seed noise, so only the flat rows are findings. Results: [`evidence/sweeps.json`](evidence/sweeps.json).

| Premise | Result | Reading |
| --- | --- | --- |
| Shooter rate (×0.5 / ×2 time) | no change for any candidate | **Not modelled:** the engine fires at most once per 0.1 s tick (≤ 10 FUEL/s), so 12, 22 and 25 FUEL/s look the same |
| Intake rate (×0.5 / ×2 time) | no change | **Not modelled:** the engine takes everything in reach in one tick |
| Shot success (−0.15 / +0.08) | −52 to +37 | Large but noisy (trench-drum moved up at −0.15). Accuracy is the premise to measure first |
| Hopper (×0.6) | bump-hauler −16; others flat | Capacity matters most for the hauler |
| Top speed (×0.8 / ×1.15) | not monotonic | Traffic noise |

### Climb contrast (same concept, climb or keep scoring; v1, 6 paired matches)

- **turret-trench:** climbing scored −4.8 against not climbing (better in 1 of 6). LEVEL 1's 10 points roughly pays for the 10 s it costs.
- **bump-hauler v1:** climbing scored −24.5 (better in 0 of 6). About 15 of that is a MAJOR FOUL for exceeding the 30 in R107 limit (0.856 m). The engine lifts every climber a fixed 0.17 m, above the concept's own 29.5 in `maxHeight`. A climb that keeps a 27 in robot under 30 in, with 0.5 in to spare, cannot be tested here. The hauler dropped its climber; with a compliant mechanism it would cost about 10 points instead of 25. Results: [`evidence/climb-contrast.json`](evidence/climb-contrast.json).

## Iteration history

| Version | Change | Why |
| --- | --- | --- |
| v1 | Three candidates written from the compendium archetypes | — |
| v1.1 | bump-hauler frame 28 × 28 → 27 × 27 in | 112 in perimeter broke R104 (110 in) |
| v1.2 | Launch band 7–13 → 4.5–12 m/s for every candidate | No ballistic solution from the shooting spot stalled the tall robot for the whole match |
| v1.3 | Reference partners stop climbing | One TOWER approach per alliance: the partner took it first, so the candidate never latched |
| v1.4 | turret-trench moving fire off | 387 of its deliver frames were in the NEUTRAL ZONE, which G407 forbids; the engine does not enforce G407 |
| v2 | bump-hauler drops its climber | Its climb drew an R107 foul (engine lift) and cost 24.5 margin points |
| v3 | trench-drum and turret-trench at 21 in (required) | At 21.5–21.75 in the route planner never let them under the TRENCH; added the slow-bumps context (which later turned out to change routing only) |

## What decides it

The model cannot rank these three. The decision rests on premises it cannot test:

| Premise | Why it decides | Next test |
| --- | --- | --- |
| Stationary hub accuracy at 1.5–2.5 m (0.85–0.88 assumed) | Moves every result more than any other premise | Prototype shooter, 50 shots per distance |
| Real throughput, drum (≥ 20 FUEL/s) vs turret (~12) | The 2026 teams' main reason to choose a drum; invisible in the engine | Prototype rate test; engine fix ([Tool limits](#tool-limits)) |
| Loaded BUMP crossing cost and stability | Decides whether TRENCH fit (trench-drum, turret) beats capacity (bump-hauler) | Drive a loaded chassis over a BUMP replica; CAD centre-of-mass check |
| bump-hauler net ≤ 30 in in play (0.5 in spare) | One stack-up error makes it illegal | CAD height stack-up |
| trench robots ≤ 21 in with a full hopper | The TRENCH route exists only below that | CAD fit of hopper volume and drum under 21 in |
| turret moving fire inside the ALLIANCE ZONE | The turret's distinguishing capability, switched off here | Rerun once G407 is enforced; moving-shot accuracy test |
| turret LEVEL 1 climb ≤ 3 s, robot ≤ 30 in while climbing | Climb pays only if fast | Climb mechanism timing |

## Not run

- `meta:discover` (alliance meta matrix): its seeded cast is physically wrong for 2026 (see the [strategy brief](strategy.md)).
- The 3D physics tier (`--mode physics3d`): not used. Every result above is kinematic.
- `concept:select` and `concept:promote`: blocked by the open study.
- `proposal:check`: run once on the native box score of a trench-drum match. With the default model it failed `clock-exceeded` (226% of robot time), because it charges one round trip per FUEL. With a hopper premise of 0.3 s of robot time per FUEL it passed at 18% ([`proposals/`](proposals/)).

## Tool limits

These were found during this study and logged on the Agent FRC wiki backlog. They limit what the numbers above can show:

- `concept:study` never ranks a 2026 study. Every 2026 match carries judge-only undecided referee observations, so the study withholds its ranking, and `concept:select` / `concept:promote` cannot run. The ranking above was computed from the same engine's per-match paid scores. The study file is kept, pinned to the final candidates: [`concept-study.json`](concept-study.json) (last tool run, on the v2 candidates in two contexts: [`concept-results.json`](concept-results.json), status open).
- **Rules:** the engine credits HUB launches from outside the ALLIANCE ZONE (G407 not enforced).
- **Rates:** the engine fires at most once per 0.1 s tick and never uses intake rate.
- **Geometry:** the engine launches from stowed height + 5 cm, not `releaseHeight`, and raises every climber a fixed 0.17 m. The route planner refuses clearances inside a 0.02 m margin without a diagnostic.
- **Format:** the concept format caps hoppers at 50 FUEL, and `concept:check` does not screen a concept's own body.
- **Seeder:** `kickoff:seed-cast` crashed on 2026. It ran from a patched copy (one line in its piece-count reader), seeding 5–6 kg robots holding 5 FUEL and a defender that fouls in AUTO. Its output is kept in [`seeded-cast/`](seeded-cast/) as evidence; the project cast in [`cast/`](cast/) corrects it.
