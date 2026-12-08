# REBUILT 2026 conceptual design: three candidates

**Status:** three candidates are ready for the team's selection. **Nothing is selected.** `concept:select`
records the team's choice and its reason in the team's words, so it has not been run.

**Role (provisional):** independent high-volume HUB scorer ([strategy brief](strategy.md)).

**Evidence basis:** Agent FRC 0.169.0, frc-design-kernel `8bd82df` with the project's credit-lead shim,
kinematic tier, full native 2026 field (360 NEUTRAL ZONE FUEL, DEPOTS, CHUTE feeds, 8-FUEL preloads),
event `event.regional-district`. Every study plays 167 s, so that the 166 s TOWER assessment pays climbs.
Field obstacles are off and the BUMPS carry an assumed 0.6 speed factor (see [README](../README.md#how-the-evidence-was-produced)).

## The candidates

All three share a 27 × 27 in frame (108 in perimeter, 2 in inside R104), a 43–52.16 kg mass budget
(R103) and a front over-bumper roller. Each passes `concept:check` on perimeter and height
([checks](concepts/checks/)). They differ in how they divide the job.

| Candidate | Body | Storage and shooter | Field access | Endgame | What it gives up |
| --- | --- | --- | --- | --- | --- |
| [trench-drum](concepts/trench-drum.json) (v2) | 21.25 in, fits under the TRENCH | 40 FUEL; fixed 68° drum at about 10 FUEL/s, 0.9 accuracy | TRENCH and BUMP | None | A climb, and shooting on the move |
| [bump-hopper](concepts/bump-hopper.json) | 28.5 in (29.5 in with hook) | 60 FUEL; adjustable hood at 8 FUEL/s, 0.9 accuracy | BUMP only | LEVEL 1 | The TRENCH; it has 0.5 in of height margin |
| [trench-turret](concepts/trench-turret.json) (v2) | 21.25 in, fits under the TRENCH | 40 FUEL; turret at 8.3 FUEL/s, 0.88 still and 0.8 moving | TRENCH and BUMP | None | A climb; it relies on moving-fire accuracy |

Reference: the seeded median cycler (18 FUEL, 4.4 m/s, 0.549 m tall, so it cannot use the TRENCH)
running the same behavior.

## How the candidates changed

| Version | Change | Why (evidence) |
| --- | --- | --- |
| v1 | Three allocations written from the role | [v1 ranking](results/ranking.json) (163 s, climbs unpaid): bump-hopper +117, trench-drum +94, trench-turret +44, reference −30 |
| drum v2 | Fixed hood 55° → 68° | In one v1 match, traffic pushed the drum 0.98 m from the HUB. A 55° shot from 18 in cannot rise 1.37 m at that range. It held 40 FUEL for 130 s without firing (876 "no solution" ticks), and that single match scored 202–300. At 68° the shortest solvable range falls to about 0.7 m |
| all | Studies play 167 s | At 163 s the TOWER award is never assessed, so climbs paid 0. At 167 s a LEVEL 1 climb pays 10 |
| turret v2 | Climber dropped; hopper 30 → 40; second feeder, 0.15 → 0.12 s per FUEL | The break-even study showed its margin follows moving-fire accuracy (0.5, 46 and 81 at 0.4, 0.6 and 0.8) and capacity pays (hopper: 93 at 30 FUEL, 136 at 60). A LEVEL 1 climb is worth 10 points and took about 8 % of the v1 match |

## Final ranking

[`results/ranking-final.json`](results/ranking-final.json) ([page](results/ranking-final.html)): native
`concept:study`, the final candidates, two contexts, seeds 1–3 (24 matches, 23 min on 8 workers). The
study is complete. It has no sweeps, so it says nothing about fragility; the [break-even points](#break-even-points) do.

| Candidate | Mean margin | 95 % interval | Regional | Strong opponents | Worst | Seed spread (max) | Pareto |
| --- | --- | --- | --- | --- | --- | --- | --- |
| trench-drum v2 | **124.7** | 92.8–156.5 | 148.0 | 101.3 | 101.3 | 77 | yes |
| bump-hopper | 120.3 | 104.2–136.5 | 131.0 | 109.7 | 109.7 | 36 | no |
| trench-turret v2 | 119.5 | 90.7–148.3 | 148.7 | 90.3 | 90.3 | 38 | no |
| median-reference | −32.3 | −56.8 to −7.9 | −15.7 | −49.0 | −49.0 | 63 | yes |

- **The three candidates are statistically tied.** Their means lie within 5.2 points of each other, and every interval overlaps the others.
  - **The drum** leads on mean margin only (`leaderDecidedBy: meanMargin`). Its seed spread is the largest (77 points).
  - **The hopper** has the best worst case (109.7) and the tightest interval. It holds up best against strong opponents.
  - **The turret v2** matches the drum in the regional context but trails both against strong opponents.
- **Each beats the median reference by about 150 points.** One robot that carries 40–60 FUEL and shoots fast is worth roughly 150 points to an alliance of median cyclers.
- **Pareto.** The `Pareto` column compares mean margin against mass and feature count. With equal mass budgets, the drum's fewer features make it the only Pareto candidate of the three.
- **Open referee tests.** These are listed beside the ranking (`native.openRefereeTests`): the AUTO-leader credit state before it is decided, and judge-only FUEL-control tests. None of them changes the paid match points.

## Break-even points

[`results/break-even.json`](results/break-even.json) ([page](results/break-even.html)): native `concept:study`,
the final candidates, regional context, seeds 1–2 (30 matches). Each sweep moves one premise and holds the
others at base. Intervals are paired-bootstrap 95 %. With two seeds, a difference smaller than the seed spread
(8–45 points) is unresolved. The drum and hopper rows repeat the turret-v1 run exactly
([`break-even-turret-v1.json`](results/break-even-turret-v1.json)), because the rehearsal is deterministic
for a given seed.

Base margins: trench-turret v2 160 (CI 152–168), trench-drum 158.5 (114–203), bump-hopper 136 (105–167).
The turret and drum are tied. **The ranking is fragile:** each of four turret variants hands the lead to the
drum.

| Candidate | Premise (base) | Mean margin at each value | Where it stops leading |
| --- | --- | --- | --- |
| trench-turret v2 | Still accuracy (0.88) | 111.5 at 0.6, 121 at 0.75, 160 at 0.88 | Below 0.75 the drum leads (break-even 0.75, interval 0.75–0.75; no break-even in 24.5 % of resamples) |
| trench-turret v2 | Moving accuracy (0.8) | 111 at 0.4, 125 at 0.6, 160 at 0.8 | Below 0.6 the drum leads (break-even 0.6, interval 0.6–0.6; no break-even in 24.5 % of resamples) |
| trench-drum v2 | Time per FUEL (0.1 s) | 158.5 at 0.1, 63.5 at 0.2, 43.5 at 0.35 | Second at base by 1.5 points (a tie). Halving the cadence costs about 95 points |
| trench-drum v2 | Accuracy (0.9) | 72.5 at 0.6, 119 at 0.75, 158.5 at 0.9 | Each 0.15 of accuracy is worth about 40–47 points |
| bump-hopper | Capacity (60) | 93 at 30, 103.5 at 45, 136 at 60 | Never catches the turret in range; each 15 FUEL of hopper is worth about 10–30 points (+10.5, then +32.5) |
| bump-hopper | Accuracy (0.9) | 34.5 at 0.6, 84.5 at 0.75, 136 at 0.9 | Never catches it; the steepest premise in the study (about 50 points per 0.15) |

**Measure first:** the turret's accuracy standing and moving, and the drum's sustained cadence. Those
three premises decide which of the two leads.

**BUMP crossing** ([`results/bump-speed.json`](results/bump-speed.json), base candidates, speed factor on every BUMP edge):

| Speed factor | trench-drum v2 | bump-hopper | trench-turret v2 |
| --- | --- | --- | --- |
| 0.3 (slow loaded crossing) | 148 | 134.5 | 127 |
| 0.6 (scenario premise) | 158.5 | 136 | 160 |
| 1.0 (no penalty) | 209 | 154.5 | 99 |

- **The drum leads at 0.3 and 1.0, and ties the turret at 0.6.** Why it loses only 10 points at 0.3 was not traced. It mostly crosses the BUMPS (in one v1 match, 144 frames over a BUMP against 12 under the TRENCH), and the project graph reaches the TRENCH only through the `zone_n` and `zone_s` nodes, which lengthens that route.
- **The hopper barely notices the BUMP:** it loses 1.5 points from 0.6 to 0.3. Its 60-FUEL loads mean few crossings.
- **The turret's curve is not monotonic and is unexplained:** 160 at 0.6 but 99 at 1.0. Treat its BUMP sensitivity as unknown.
- **What the BUMP sweep does not measure.** The real time and risk of crossing a 0.165 m BUMP loaded is untested, because the kinematic tier cannot drive over a BUMP (see the README).

**Climb value** ([`results/climb-value.json`](results/climb-value.json), runner `scripts/run_matches.py`,
bump-hopper only, seeds 1–3, 167 s). The hopper is the only candidate with a climber.

| Seed | With LEVEL 1 climb | Without | Difference |
| --- | --- | --- | --- |
| 1 | +152 (latched 152.9 s, 10 points) | +173 | −21 |
| 2 | +120 (did not latch) | +166 | −46 |
| 3 | +121 (latched 152.9 s, 10 points) | +163 | −42 |

- **The climb costs the hopper about 36 points.** It pays 10, but the robot gives up 22–30 FUEL of scoring to reach the TOWER from 14 s out.
- **This makes the hopper's place in the ranking and partner study conservative.** Both had it attempt the climb. Without the climb its regional margin is 167 (mean of 173, 166 and 163) against 131 with it. That is above the drum (148) and turret (148.7) in the same regional context, but the hopper was **not re-ranked** without the climb.
- **Recommendation.** If the hopper is chosen, its climber is optional mass. Climb only when an RP or a close match needs it.

## Performance across alliance partners

[`results/partners.json`](results/partners.json) ([page](results/partners.html)): native `concept:study`
`partnerSets` with the median cycler as `referenceCandidate`, the final candidates, seeds 1–2 (48 matches).
Only BLUE's two partners change; RED stays three median cyclers, so the margin isolates the partner effect
([partner sets](partners/)). **Lift** is the candidate's margin minus the reference's margin with the same partners.

| Partners (B2, B3) | trench-drum lift | bump-hopper lift | trench-turret v2 lift | Reference margin |
| --- | --- | --- | --- | --- |
| Weak: two 6-FUEL shooters at 0.7 accuracy, rookie drivers | +155.5 | **+170.0** | +146.5 | −124.5 |
| Mid: two median cyclers, veteran | +156.5 | +134.0 | **+158.0** | +2.0 |
| Strong: two strong cyclers, elite | **+145.0** | +139.5 | +135.0 | +19.5 |
| Mixed: one strong elite, one weak rookie | **+138.0** | +137.0 | +93.0 | −25.5 |
| Same role: two copies of the candidate | **+414.0** | +364.5 | +385.0 | +2.0 |
| Broken down: two robots that never move, parked at the start line | −67.5 | −60.0 | **+28.0** | −188.5 |

The seed noise within each cell is about ±27 points (`withinSetSeedSE` 26.8–27.8).

- **All three are versatile across working partners.** Weak, mid, strong and mixed partners all leave each candidate's lift between about 135 and 170 points. The only exception is the turret with mixed partners (+93, paired SE 36). Weaker partners do not make any candidate less valuable: the lift is as large beside weak shooters as beside strong ones.
- **Same role.** An alliance of three copies does best with the drum (+414). The hopper gains least (+364.5). Unverified: three 60-FUEL robots may compete for the same NEUTRAL ZONE FUEL; the matches were not traced.
- **Broken-down partners separate the candidates.**
  - The drum and hopper scored *below* the reference. A replay of the drum (seed 1) showed why: with a stopped partner standing near the centre shooting spot, it spent 150 s trying to reach that pose with 40 FUEL aboard and never switched to one of the other two (logged as a kernel limit). The hopper's case was not replayed; its similar result suggests the same cause.
  - The turret shoots on the move, so it kept scoring and beat the reference by 28.
  - This is partly a model limit: a real drive team would move to another spot. It is also a real hint: a fixed-pose shooter depends on a clear shooting lane.
- **The native `signalToNoiseRatio` (4.0–5.2) is driven by the same-role and broken-down sets.** Leave those two out and the between-set spread is within about two seed standard errors for the drum and hopper.

Superseded: [`results/partners-seeded-kit.json`](results/partners-seeded-kit.json) used the seeded kit workhorse as the "weak" partner. That bot cannot score 2026 FUEL, so the run is kept only as the source of the broken-down case.

## What to measure first

1. **Turret accuracy, standing and moving.** The turret leads only above about 0.75 still and 0.6 moving accuracy.
2. **Drum sustained cadence and accuracy.** It ties the turret at about 10 FUEL/s and 0.9; at 5 FUEL/s it falls about 95 points.
3. **Hopper accuracy and real capacity.** Every 0.15 of accuracy is worth about 50 points, and capacity is its margin. Re-rank it without the climb before deciding against it.
4. **Loaded BUMP crossing.** Time and stability on a real BUMP, above all for the 28.5 in hopper.
5. **Climb value.** A LEVEL 1 climb cost the hopper about 36 points in qualification play. TRAVERSAL needs 50 TOWER points, which three LEVEL 1 climbs cannot reach.

## Open findings carried forward

- **Native limits.** `concept:check` passes perimeter and height for all three. Mass is a budget only; the inspection claims remain open (`limit.g302-b`, `g303-f`, `g303-i` and others, see each check file).
- **Model limits.** The rehearsal does not model shot drag or spin, accuracy that varies with range, or contact while crossing the BUMP. Its motion is optimistic.
- **Tier.** Every result comes from the kinematic tier. A whole-match 3D (`physics3d`) comparison was not run.
