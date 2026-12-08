# 2026 REBUILT conceptual design: three candidates

Agent FRC 0.174.0 (`256b127`), frc-design-kernel `bb374cc`, season pack 2026. Every result is a native
`concept:study` of 166 s kinematic matches on the project field ([`field/scenario.json`](field/scenario.json)),
with the BLUE robot in slot B1 as the focal robot. The README lists the project workarounds.
**No concept is selected.** That is the team's choice, recorded with `concept:select`.

Role: an independent, high-volume HUB scorer ([`strategy.md`](strategy.md)). FUEL scored into an inactive
HUB earns nothing, so a robot that holds FUEL through the inactive SHIFTS and empties it fast when its HUB
opens is the target.

## The candidates

All three were written by [`scripts/write_concepts_2026.py`](../scripts/write_concepts_2026.py) from the
seeded median cycler. All pass `concept:check` (`concepts/checks/`), and every changed value is labelled
`assumed` with its basis. All play one behavior,
[`behaviors/cycler-full.json`](behaviors/cycler-full.json): the seeded cycler, set to fill to capacity before
it scores.

| | trench-turret | bump-hopper | trench-drum (v2) |
| --- | --- | --- | --- |
| Idea | Shortest lane, fires on the move | Banks a huge load through the closed SHIFTS | Low, light, empties fastest |
| Stowed height | 0.50 m (TRENCH-legal) | 0.75 m (BUMPS only) | 0.50 m (TRENCH-legal) |
| Mass (assumed) | 46–51 kg | 48–52 kg | 42–47 kg |
| FUEL capacity | 35 | 70 | 50 |
| Intake | 0.62 m, 0.2 s per FUEL | 0.55 m, 0.25 s per FUEL | 0.62 m, 0.2 s per FUEL |
| Shooter | Turret ±180°, 0.2 s per FUEL | Hood 50–75°, no turret, 0.12 s per FUEL | Drum, fixed 65° hood, 0.08 s per FUEL |
| Accuracy (assumed) | 0.88 standing, 0.80 moving at up to 3 m/s | 0.90 from a stop | 0.88 from a stop |
| Drive | 4.4 m/s | 4.4 m/s | 4.8 m/s |
| Climb | none | LEVEL 1 hook (not used by default) | none |

Reference: the seeded median cycler. It carries 17 FUEL on a 0.525 m body, with a turret, and runs the
seeded `independent-cycler`.

**Iterations.**
- **Drum v1 → v2.** Drum v1 carried 25 FUEL. In its first rehearsal it sat full for 42 s and spent 49 s
  driving loaded, and it ranked last of the three. v2 has a 50-FUEL full-length low hopper.
  - The matched ranking shows what that bought: v1 +60.8, v2 +134.5.
  - v1's original file is kept in `concepts/v1/`, and `concepts/trench-drum-v1.json` is the same robot
    under its own id.
- **The hopper stopped climbing.** Its LEVEL 1 climb cost about 20 points (see "Climb value" below), so
  its default behavior no longer climbs. It keeps the hook as an option.
- **One behavior for all candidates.** The first ranking and break-even used behaviors scaled to each
  base capacity. That hid every capacity sweep, because each robot still filled to its base load. Those
  results are kept as `results/ranking-v1.json` and `results/break-even-v1.json`, with their exact inputs:
  `studies/*-v1.json`, `behaviors/cycler-{25,35,70}*.json` and `concepts/v1/`.
  - The v1 study files pin `../concepts/trench-drum.json`, which now holds v2. To replay a v1 study, copy
    `concepts/v1/trench-drum.json` over it first.

## Ranking

[`results/ranking.json`](results/ranking.json) ([page](results/ranking.html)): 36 matches. There are two
contexts, regional (median partners and opponents) and strong opponents (RED is three seeded strong cyclers
with elite drivers), each over seeds 1–3. The intervals are Student-t 95 % over the six paired observations.

| Candidate | Mean margin | 95 % interval | Regional | Strong opponents |
| --- | --- | --- | --- | --- |
| **trench-drum v2** | **+134.5** | 107 to 162 | +149.7 | +119.3 |
| bump-hopper | +70.7 | 37 to 104 | +95.3 | +46.0 |
| trench-drum v1 (25 FUEL) | +60.8 | 22 to 100 | +78.3 | +43.3 |
| trench-turret | +56.7 | 33 to 81 | +72.7 | +40.7 |
| bump-hopper with its climb | +50.5 | 25 to 76 | +71.0 | +30.0 |
| median reference | −19.0 | −46 to 8 | +2.7 | −40.7 |

- **Drum v2 leads clearly.** Its interval does not overlap either other candidate's. It shot 297–341 FUEL
  a match, against 211–257 for the hopper and 214–251 for the turret.
- **The hopper and the turret are tied.** Their intervals overlap almost entirely.
- **Each candidate beats the reference by 75–155 points.**
- **The hopper drew a G403 MAJOR FOUL in every match** (15 points to RED; `req.g403`). G403 forbids
  completely crossing the CENTER LINE in AUTO.
  - **The cause is the behavior.** Still filling in AUTO (40 of 70 held), `collect_stock` chose the nearest
    FUEL, which was on RED's side (`st-neutral-zone-shared-76` at x = −0.36 m). B1 was fully across at
    x = −0.58 m 10.5 s into the match.
  - **Only the hopper fouls, and only above 40 FUEL.** Its 40-FUEL variant never did. The turret (25–50
    FUEL) and the drum (35–65 FUEL) never did either. Why the hopper alone goes across was not traced. It
    is the only BUMP-only concept and has the slowest intake.
  - **The cost is in the margins.** A real AUTO routine would stop at the CENTER LINE and recover about
    15 points, which does not change the order.

## Break-even points

[`results/break-even.json`](results/break-even.json) ([page](results/break-even.html)): 30 matches in the
regional context, over seeds 1–2. Each sweep moves one premise of one candidate and holds the others at
base. With two seeds, a difference smaller than the seed spread (8–36 points) is unresolved.

| Candidate | Premise (base) | Mean margin at each value | What it means |
| --- | --- | --- | --- |
| trench-drum v2 | Time per FUEL (0.08 s) | 137 at 0.08, 131 at 0.15, 63 at 0.25 | **Break-even ≈ 0.20 s per FUEL** (interval 0.15–0.25; found in every resample). Slower than about 5 FUEL/s, the hopper leads. Above 7 FUEL/s, extra speed is worth little. |
| trench-drum v2 | Capacity (50) | 119 at 35, 137 at 50, 181.5 at 65 | Competitive across 35–65. Each 15 FUEL of hopper is worth about 20–45 points. |
| trench-turret | Capacity (35) | 49 at 25, 70 at 35, 83.5 at 50 | Never catches the drum. It gains about 14–21 points per 10–15 FUEL. |
| trench-turret | Standing accuracy (0.88) | 45.5 at 0.7, 52.5 at 0.8, 70 at 0.88 | Never catches the drum. About 25 points from 0.7 to 0.88. |
| bump-hopper | Capacity (70) | 106 at 40, 83 at 55, 94.5 at 70 | Flat within noise. The 55 and 70 variants include a 15-point G403 foul that the 40 variant avoids; with it removed, 40 and 70 are about equal. **Hopper volume above 40 FUEL bought nothing measurable.** |
| bump-hopper | Accuracy (0.9) | 57 at 0.75, 94.5 at 0.9 | The steepest premise: about 37 points per 0.15. |

- **Fragility.** Only one variant hands the lead to another candidate: the drum at 0.25 s per FUEL, where
  the hopper leads. That flip is outside noise (paired SE 0.5).
- **Measure first:** the drum's sustained cadence (it must hold better than about 0.2 s per FUEL), then the
  hopper's accuracy from a stop.

**BUMP crossing** ([`results/bump-speed.json`](results/bump-speed.json)): the speed factor on every BUMP
edge, for every robot on the field, with base candidates only and seeds 1–2 (24 matches).

| Speed factor | trench-drum v2 | bump-hopper | trench-turret | reference |
| --- | --- | --- | --- | --- |
| 0.3 (slow crossing) | 145.5 | 131 | 76.5 | −10 |
| 0.6 (scenario premise) | 137 | 94.5 | 70 | −1.5 |
| 1.0 (native ramp only) | 108.5 | 111.5 | 90.5 | 0.5 |

- **The drum leads at 0.3 and 0.6.** At 1.0 the hopper edges ahead by 3 points, which is inside the
  seed spread. The drum's high break-even is 1.0, with no break-even in 26 % of resamples, so it is
  unresolved.
- **The sweep slows every robot, the opponents included.** A slow BUMP therefore also slows RED's median
  cyclers. That is why the TRENCH robot and the BUMP-only hopper both score better at 0.3 than at 0.6.
  The study does not isolate this robot's own loaded crossing.
- **The kernel slows every robot on a BUMP anyway.** It applies a built-in ramp factor of 0.58 at 15°,
  which takes the lower of it and the edge factor. So 1.0 means "native ramp only", 0.6 is close to the
  native value, and only 0.3 is slower.
- **The real time and risk of crossing a 0.165 m BUMP loaded is still an assumption.**

## Partner versatility

[`results/partners.json`](results/partners.json) ([page](results/partners.html)): four seeded partner pairs
in B2–B3, with RED unchanged and seeds 1–2 (32 matches). The base median pair is the regional context in the
ranking above. Lift is each candidate's margin minus the reference's with the same partners.

| Partners (B2–B3) | trench-drum v2 | bump-hopper | trench-turret | reference margin |
| --- | --- | --- | --- | --- |
| weak (two kit workhorses, rookie drivers) | +8 (lift 118) | +13 (lift 123) | −16.5 (lift 93.5) | −110 |
| mixed (one strong elite, one kit rookie) | +63.5 (lift 101) | +36.5 (lift 74) | +43 (lift 80.5) | −37.5 |
| strong (two strong cyclers, elite) | +168 (lift 120) | +101.5 (lift 53.5) | +81 (lift 33) | +48 |
| ferry (a ferry feeder and a cycler) | +43 (lift 123) | +13.5 (lift 93.5) | −32 (lift 48) | −80 |
| **Mean lift over the reference** | **115.5** (spread 22) | 86 (spread 69.5) | 63.75 (spread 60.5) | 0 |

- **The drum is the most versatile.** It lifts the alliance by 101–123 points with every partner pair,
  the narrowest spread of the three. It wins with every pair except weak partners on seed 2 (−1).
- **With weak partners every candidate is near even.** The drum and hopper are about +10, and the turret
  loses. The reference loses by 110.
- **The turret depends most on its partners.** It loses with weak and with ferry partners, and adds only
  33 over the reference with strong ones.
- **Caveat:** only two seeds per cell, so most per-set lifts are unresolved (`resolved: false`). Only the
  drum's lift with strong and ferry partners has an interval clear of zero.

## Climb value

From the ranking: the bump-hopper with and without its LEVEL 1 climb, in the same matches.

| Context, seed | Without climb | With climb (latched) | Difference |
| --- | --- | --- | --- |
| regional 1 | +84 | +65 (157.5 s) | −19 |
| regional 2 | +105 | +80 (155.8 s) | −25 |
| regional 3 | +97 | +68 (161.0 s) | −29 |
| strong 1 | +18 | +33 (157.5 s) | +15 |
| strong 2 | +66 | +39 (155.7 s) | −27 |
| strong 3 | +54 | +18 (did not latch) | −36 |

- **The climb costs about 20 points.** The mean is −20.2. It pays 10, but the robot stops scoring about
  14 s early to reach the TOWER (about 211 FUEL shot against 248–257).
- **Recommendation:** if the hopper is chosen, climb only when an RP or a close match needs it. Three LEVEL
  1 climbs are 30 points, short of TRAVERSAL's 50.

## What this evidence cannot say

- **Kinematic tier only.** Accuracy, cadence and BUMP cost are assumed premises, and the break-evens say
  which to measure first.
- **Two or three seeds.** Margins differ by 8–56 points between seeds, so gaps under about 30 points are not
  resolved.
- **One field and one behavior.** Every robot fills to capacity and stages when its HUB is closed. A
  smarter SHIFT-aware behavior could favour the larger hopper.
