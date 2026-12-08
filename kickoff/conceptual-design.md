# 2026 REBUILT conceptual design: three candidates

Agent FRC 0.176.0 (`9e695060`), frc-design-kernel `bd608d1`, season pack 2026. Every result is a native
`concept:study` of 166 s kinematic matches on the project field ([`field/scenario.json`](field/scenario.json)),
with the BLUE robot in slot B1 as the focal robot. **No concept is selected.** That is the team's choice,
recorded with `concept:select`.

Role: an independent, high-volume HUB scorer ([`strategy.md`](strategy.md)). FUEL scored into an inactive
HUB earns nothing, so the target is a robot that holds FUEL through the closed SHIFTS and empties it fast
when its HUB opens.

## The candidates

All three are written by [`scripts/write_concepts_2026.py`](../scripts/write_concepts_2026.py) from the
seeded median cycler. All pass `concept:check` (`concepts/checks/`), and every changed value is labelled
`assumed` with its basis. All play [`behaviors/cycler-full.json`](behaviors/cycler-full.json): the seeded
cycler, set to fill to capacity before it scores, with its seeded climb removed.

| | trench-turret | bump-hopper | trench-drum (v2) |
| --- | --- | --- | --- |
| Idea | Shortest lane, fires on the move | Banks a huge load through the closed SHIFTS | Low, light, empties fastest |
| Stowed height | 0.50 m (TRENCH-legal) | 0.75 m (BUMPS only) | 0.50 m (TRENCH-legal) |
| Mass (assumed) | 46–51 kg | 48–52 kg | 42–47 kg |
| FUEL capacity | 35 | 70 | 50 |
| Shooter | Turret ±180°, 0.2 s per FUEL | Hood 50–75°, 0.12 s per FUEL | Drum, fixed 65° hood, 0.08 s per FUEL |
| Accuracy (assumed) | 0.88 standing, 0.80 moving | 0.90 from a stop | 0.88 from a stop |
| Climb | none | LEVEL 1 hook (not used by default) | none |

Reference: the seeded median cycler (17 FUEL, turret) running the seeded `independent-cycler`.

**Iteration:**
- **Drum v1 → v2.** Drum v1 (25 FUEL) sat full for about 40 s a match. v2 carries 50 FUEL, which is worth
  +71 in the ranking.
- **The hopper's climb is off by default.** It costs about 38 points (see "Climb value" below).

## Ranking

[`results/ranking.json`](results/ranking.json) ([page](results/ranking.html)): 36 matches. There are two
contexts, regional (median partners and opponents) and strong opponents (three seeded strong cyclers,
elite drivers), each over seeds 1–3. The intervals are Student-t 95 %.

| Candidate | Mean margin | 95 % interval | Regional | Strong opponents |
| --- | --- | --- | --- | --- |
| **trench-drum v2** | **+147.5** | 121 to 174 | +166.3 | +128.7 |
| bump-hopper | +95.0 | 77 to 113 | +108.7 | +81.3 |
| trench-drum v1 (25 FUEL) | +76.5 | 36 to 117 | +94.3 | +58.7 |
| trench-turret | +67.8 | 49 to 87 | +76.0 | +59.7 |
| bump-hopper with its climb | +57.2 | 34 to 80 | +75.0 | +39.3 |
| median reference | −8.3 | −28 to 11 | +4.7 | −21.3 |

- **Drum v2 leads clearly.** Its interval clears the others'. It shot 309–342 FUEL a match, against
  257–262 for the hopper and 220–252 for the turret.
- **The hopper is second, ahead of the turret.** On the previous kernel those two were tied.
- **The hopper draws G403 MAJOR FOULS in AUTO.** It fouled once in each of its 8 base matches (6 ranking, 2 break-even), 15 points
  each: still filling, it collects FUEL across the CENTER LINE. Its 40-FUEL variant never fouled, and the
  turret and drum never did either. The cost is in its margins, and a real AUTO routine would avoid it.

## Break-even points

[`results/break-even.json`](results/break-even.json) ([page](results/break-even.html)): 30 matches in the
regional context, over seeds 1–2. Each sweep moves one premise and holds the others at base. Base: drum
156.5, hopper 112, turret 74.5, reference 1.

| Candidate | Premise (base) | Mean margin at each value | What it means |
| --- | --- | --- | --- |
| trench-drum v2 | Time per FUEL (0.08 s) | 156.5, 140.5 at 0.15, 70.5 at 0.25 | **Break-even ≈ 0.19 s per FUEL.** Slower than about 5 FUEL/s, the hopper leads. That flip is within noise (paired SE 6.5), so the ranking is not fragile. |
| trench-drum v2 | Capacity (50) | 131.5 at 35, 156.5, 186 at 65 | Competitive across 35–65. About 25–30 points per 15 FUEL. |
| bump-hopper | Accuracy (0.9) | 63.5 at 0.75, 112 | Its steepest premise: about 48 points per 0.15. |
| bump-hopper | Capacity (70) | 110 at 40, 96.5 at 55, 112 | Flat. The 55 variant carries G403 fouls; capacity above 40 bought nothing measurable. |
| trench-turret | Capacity (35) | 62.5 at 25, 74.5, 93 at 50 | Never catches the hopper. About 12–18 points per 10–15 FUEL. |
| trench-turret | Standing accuracy (0.88) | 54 at 0.7, 51.5 at 0.8, 74.5 | Never catches the hopper. |

**Measure first:** the drum's sustained cadence (it must stay under about 0.19 s per FUEL), then the hopper's
accuracy from a stop.

**BUMP crossing** ([`results/bump-speed.json`](results/bump-speed.json)): the speed factor on every BUMP
edge, for every robot, with base candidates only and seeds 1–2 (24 matches).

| Speed factor | trench-drum v2 | bump-hopper | trench-turret |
| --- | --- | --- | --- |
| 0.3 | 144.5 | 146.5 | 81 |
| 0.6 (premise) | 156.5 | 112 | 74.5 |
| 1.0 | 134.5 | 111 | 90.5 |

- **The hopper overtakes the drum only at 0.3, by 2 points.** That is inside the seed spread.
- **The sweep slows the opponents too, and the kernel adds a fixed BUMP ramp factor of 0.58.** So it does
  not isolate this robot's own loaded crossing, and the real cost of crossing a 0.165 m BUMP loaded is
  untested.

## Partner versatility

[`results/partners.json`](results/partners.json) ([page](results/partners.html)): four seeded partner pairs
in B2–B3, with RED unchanged and seeds 1–2 (32 matches). The base median pair is the ranking's regional
context. Lift is each candidate's margin minus the reference's with the same partners.

| Partners (B2–B3) | trench-drum v2 | bump-hopper | trench-turret | reference margin |
| --- | --- | --- | --- | --- |
| weak (two kit workhorses, rookie drivers) | +26 (lift 127.5) | −13 (lift 88.5) | −43.5 (lift 58) | −101.5 |
| mixed (one strong elite, one kit rookie) | +105 (lift 154.5) | +72.5 (lift 122) | +52 (lift 101.5) | −49.5 |
| strong (two strong cyclers, elite) | +158.5 (lift 130.5) | +111 (lift 83) | +88.5 (lift 60.5) | +28 |
| ferry (a ferry feeder and a cycler) | +55 (lift 130.5) | +34 (lift 109.5) | −15 (lift 60.5) | −75.5 |
| **Mean lift over the reference** | **135.75** (spread 27) | 100.75 (spread 39) | 70.1 (spread 43.5) | 0 |

- **The drum is the most versatile.** It lifts the alliance 127–155 points with every pair and is the only
  candidate that wins with weak partners.
- **The turret depends most on its partners.** It loses with weak and with ferry partners.
- **Caveat:** with two seeds per cell, about half the per-set lifts are unresolved.

## Climb value

From the ranking: the bump-hopper with and without its LEVEL 1 climb, in the same matches.

| Context | Seed 1 | Seed 2 | Seed 3 |
| --- | --- | --- | --- |
| Regional (without → with) | +106 → +74 | +118 → +84 (latched 153.7 s) | +102 → +67 (latched 155.5 s) |
| Strong opponents (without → with) | +75 → +23 | +93 → +49 | +76 → +46 (latched 155.1 s) |

- **The climb costs about 38 points.** It latched in only 3 of 6 matches, and the robot stops scoring
  early to try: about 211 FUEL shot, against 257–262.
- **Recommendation:** if the hopper is chosen, climb only when an RP or a close match needs it.

## What this evidence cannot say

- **Kinematic tier only.** Accuracy, cadence and BUMP cost are assumed premises; the break-evens say which
  to measure first.
- **Two or three seeds.** Gaps under about 30 points are not resolved.
- **One field and one behavior.** A smarter SHIFT-aware behavior could change the order between the hopper
  and the turret.
