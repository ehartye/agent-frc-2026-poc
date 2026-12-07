# 2026 REBUILT conceptual design: three candidates

**Status: three candidates ready for the team's selection. Nothing is selected.** The ranking below is a recommendation from the modelled field, not a decision. `concept:select` cannot record a choice yet, because `concept:study` withholds its ranking for every 2026 match (see [Tool limits](#tool-limits)). Read [the strategy brief](strategy.md) first. The role here is provisional.

## Concept of operations

**Role:** independent HUB scorer in BLUE slot 1, provisional ([strategy brief](strategy.md)). **Scored event:** FUEL entering the active BLUE HUB opening (`thing.hub-opening blue 1`, 1.829 m) and passing its sensor array. **Fallback:** sit full and staged while the HUB is inactive, or feed partners.

One FUEL's path:

1. **Approach.** From the ROBOT STARTING LINE (x ≈ 4.75 m), drive to the DEPOT (AUTO) or through a TRENCH (0.565 m clearance) or over a BUMP to the NEUTRAL ZONE staging block (x ±0.91 m, y ±2.31 m).
2. **Capture.** A full-width floor intake sweeps FUEL from the carpet into the hopper.
3. **Retention.** The hopper fills to a batch (12 FUEL before the robot heads to score) or to capacity.
4. **Transfer.** A powered floor feeds the shooter, 0.1–0.15 s.
5. **Placement.** Back in the ALLIANCE ZONE (G407), the robot stops at the shooting spot about 1.8 m from the HUB centre, aims and empties the hopper while the HUB is active.
6. **Reset.** Scored FUEL drops back into the NEUTRAL ZONE. If the HUB is inactive, the robot waits full and fires when the next window opens.

The robot can drive while intaking. With a stopped shooter it cannot score while driving. The alliance shares one shooting spot and one TOWER approach.

## The candidates

Each is a `frc-design-kernel/concept@1` file in [`concepts/`](concepts/). Every number carries a label and a basis. Each allocation is modelled on a 2026 archetype from the private FRC wiki page `compendium-2026-rebuilt` (top-20 championship robots).

| | **trench-drum** | **turret-trench** | **bump-hauler** (v2) |
| --- | --- | --- | --- |
| Allocation | Fixed multi-stream drum, mid hopper, fits under the TRENCH full | Single-stream turret, smaller hopper, fits under the TRENCH, LEVEL 1 climb | Tall net hopper, wide fixed dumper, BUMPS only |
| Gives up | Shooting on the move, turret, TOWER | Peak throughput | TRENCH routes, TOWER |
| Archetype | 1768, 254, 9470, 2910 | 2056, 125 | 7769, 6369; no climb like 254, 2910, 9470 |
| Frame / stowed height | 27 × 27 in / 21.5 in | 26 × 26 in / 21.75 in | 27 × 27 in / 27 in (raised net 29.5 in) |
| Hopper | 40 FUEL | 30 FUEL | 50 FUEL (tool maximum; evidence 60–70) |
| Shooter | ~22 FUEL/s, stopped, 0.88 | ~12 FUEL/s turret ±170°, 0.85 | ~25 FUEL/s, stopped, 0.88 |
| Intake | 24 in, ~12.5 FUEL/s | 22 in, ~11 FUEL/s | 25 in, ~14 FUEL/s |
| Endgame | none | LEVEL 1, 3 s | none |
| Mass budget | 86–109 lb (75–95% of the 115 lb R103 limit) | same | same |

### Official limits screen (design intent)

`concept:check` against the native 2026 rules (kernel `dbf91e7`, `event.regional-district`). Design-intent claims ([`limits/claims/`](limits/claims/)) give numeric margins for the rules a concept can decide. They are not inspection evidence, and coverage stays **open** until the robot is measured. Results: [`limits/`](limits/).

| Rule | Limit | trench-drum | turret-trench | bump-hauler |
| --- | --- | --- | --- | --- |
| R104 starting perimeter | 110 in | PASS, 2 in spare | PASS, 6 in spare | PASS, 2 in spare (v1 at 28 × 28 in failed with 112 in) |
| R104 / R107 height | 30 in | PASS, 8.5 in spare | PASS, 8.25 in spare | PASS, **0.5 in spare** |
| R105 extension | 12 in | PASS, 2 in | PASS, 2 in | PASS, 2 in |
| R103 robot weight | 115 lb | PASS at budget max | PASS | PASS |

Each screen also lists 162 rules that need measured claims (CANNOT_TELL) and 158 that inspectors or referees judge.

## Rehearsal evidence

Engine: Agent FRC 0.165.0 `concept-rehearsal.mjs match --mode kinematic` on the full native field with the native `game_model` referee. Six robots, 408 FUEL, 163 s, active-HUB shifts and TOWER assessment. The candidate plays B1 and nothing else changes. Two contexts: **regional-peers** (two mid-pack partners against three mid-pack opponents) and **strong-defended** (two championship-class cyclers and a corridor-warden defender on RED). Six field seeds each. Every paid score was complete, and no candidate launched from outside its ALLIANCE ZONE. Inputs: [`scenario.json`](scenario.json), [`scenario-strong-defended.json`](scenario-strong-defended.json), built by [`../scripts/build_kickoff_2026.py`](../scripts/build_kickoff_2026.py). Results: [`evidence/summary.json`](evidence/summary.json).

| B1 | Mean margin (12) | Regional | Strong + defended | Worst | Climbs |
| --- | --- | --- | --- | --- | --- |
| **trench-drum** | **61.8** | 64.0 | 59.5 | +16 | — |
| **bump-hauler** v2 | **60.0** | 65.7 | 54.3 | +3 | — |
| turret-trench | 42.6 | 55.2 | 30.0 | +8 | 12 of 12 |
| reference mid-pack cycler | −17.3 | 4.2 | −38.8 | −114 | — |

Paired by context and seed:

| Comparison | Mean difference | Std. error | Wins |
| --- | --- | --- | --- |
| trench-drum − bump-hauler | +1.8 | 11.6 | 6 / 12 |
| trench-drum − turret-trench | +19.2 | 10.5 | 8 / 12 |
| bump-hauler − turret-trench | +17.4 | 8.9 | 8 / 12 |
| each candidate − reference cycler | +60 to +79 | 11–15 | 11–12 / 12 |

**Reading it.**
- All three candidates beat a mid-pack cycler clearly.
- **trench-drum and bump-hauler are tied** in this model.
- turret-trench trails both by about 18 points and loses more under defense. Most of the gap comes from the two things the model cannot credit: fire rate above 10 FUEL/s, and moving fire inside the ALLIANCE ZONE (switched off, see below).
- Field seeds alone spread one candidate's margin by ±25 points. Treat any single-match difference smaller than that as noise.

### What moved the result (single-premise sweeps, regional context, seed 1)

Results: [`evidence/sweeps.json`](evidence/sweeps.json). Base margins: trench-drum 68, turret-trench 53, bump-hauler 68.

| Premise | trench-drum | turret-trench | bump-hauler | Reading |
| --- | --- | --- | --- | --- |
| Shot success −0.15 / +0.08 | +8 / +33 | −16 / +37 | −52 / +23 | The deciding premise. Measure accuracy first |
| Hopper ×0.6 / ×1.4 | 0 / 0 | +9 / 0 | −16 / (capped at 50) | Capacity matters for the hauler only |
| Top speed ×0.8 / ×1.15 | −7 / +1 | +20 / +44 | −10 / −32 | Not monotonic: traffic noise |
| Shooter rate ×0.5 / ×2 time | 0 / 0 | 0 / +4 | 0 / 0 | **Not modelled** above 10 FUEL/s |
| Intake rate ×0.5 / ×2 time | 0 / 0 | 0 / 0 | 0 / 0 | **Not modelled** |

### Climb contrast (same concept, climb or keep scoring; 6 paired matches)

- turret-trench: climbing scored −4.8 margin against not climbing (better in 1 of 6). LEVEL 1's 10 points about pays for the 10 s it costs.
- bump-hauler v1: climbing scored −24.5 (better in 0 of 6). Its 27 in body plus the climb lift reached 0.856 m, over the 30 in R107 limit, and drew a MAJOR FOUL in every match. Results: [`evidence/climb-contrast.json`](evidence/climb-contrast.json).

## Iteration history

| Version | Change | Why |
| --- | --- | --- |
| v1 | Three candidates written from the compendium archetypes | — |
| v1.1 | bump-hauler frame 28 × 28 → 27 × 27 in | 112 in perimeter broke R104 (110 in) |
| v1.2 | Launch band 7–13 → 4.5–12 m/s for every candidate | No ballistic solution from the shooting spot stalled the tall robot all match |
| v1.3 | Reference partners stop climbing | One TOWER approach per alliance: the partner took it first, so the candidate never latched |
| v1.4 | turret-trench moving fire off | Credited 387 deliver frames from the NEUTRAL ZONE, which G407 forbids; the engine does not enforce G407 |
| v2 | bump-hauler drops its climber | The climb broke R107 and cost 24.5 margin points on average |

## Deciding requirements and next tests

| Candidate | Requirement to carry into Preliminary Design | Next test |
| --- | --- | --- |
| all | Stationary hub accuracy ≥ 0.85 at 1.5–2.5 m: the premise every ranking hinges on | Shot-accuracy bench test with a prototype shooter, 50 shots per distance |
| trench-drum | Full hopper and drum under 22.25 in; 40 FUEL in that height | CAD fit of hopper volume under the trench line |
| trench-drum, bump-hauler | Throughput ≥ 20 FUEL/s, the advantage the model cannot show | Drum prototype rate test; a tool fix (see below) |
| bump-hauler | Raised net ≤ 30 in in play (0.5 in spare); BUMP traversal while loaded | CAD height stack-up; loaded bump crossing (the engine models bumps as a 15° grade at 60% speed) |
| turret-trench | Moving fire inside the ALLIANCE ZONE only; turret ±170° | Rerun once G407 is enforced; moving-shot accuracy test |
| turret-trench | LEVEL 1 climb ≤ 3 s, robot ≤ 30 in while climbing | Climb mechanism timing |

## Tool limits

These were found during this study and logged on the Agent FRC wiki backlog. They limit what the numbers above can show:

- `concept:study` never ranks a 2026 study. Every 2026 match carries judge-only undecided referee observations, so the study withholds its ranking and `concept:select` / `concept:promote` cannot run. The ranking above was computed from the same engine's per-match paid scores. The study file is kept, pinned to the final candidates: [`concept-study.json`](concept-study.json) (last tool run: [`concept-results.json`](concept-results.json), status open).
- The engine credits HUB launches from outside the ALLIANCE ZONE (G407 not enforced).
- The engine fires at most once per 0.1 s tick (≤ 10 FUEL/s) and never uses intake rate.
- The engine launches from stowed height + 5 cm, not `releaseHeight`, and raises every climber a fixed 0.17 m.
- The concept format caps hoppers at 50 FUEL.
- `kickoff:seed-cast` crashed on 2026 and seeded 5–6 kg robots holding 5 FUEL. Its output is kept in [`seeded-cast/`](seeded-cast/) as evidence; the project cast in [`cast/`](cast/) corrects it.
