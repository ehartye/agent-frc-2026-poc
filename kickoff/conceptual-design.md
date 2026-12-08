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
study is complete and not fragile.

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

From [`results/break-even.json`](results/break-even.json) (regional context, seeds 1–2, 30 matches). Each
sweep moves one premise and holds the others at base. It plays drum v2, bump-hopper and turret **v1**,
because the sweep ran before the turret iteration. Intervals are paired-bootstrap 95 %. With two
seeds, a difference smaller than the seed spread (32–45 points) is unresolved.

| Candidate | Premise (base) | Mean margin at each value | Break-even against the runner-up |
| --- | --- | --- | --- |
| trench-drum | Time per FUEL (0.1 s) | 158.5 at 0.1, 63.5 at 0.2, 43.5 at 0.35 | Loses the lead to bump-hopper by 0.2 s per FUEL (5 FUEL/s). Interval 0.2–0.2 |
| trench-drum | Accuracy (0.9) | 72.5 at 0.6, 119 at 0.75, 158.5 at 0.9 | Loses the lead between 0.6 and 0.75 (interval 0.6–0.75) |
| bump-hopper | Capacity (60) | 93 at 30, 103.5 at 45, 136 at 60 | Never overtakes the drum in this range; each 15 FUEL of hopper is worth about 10–30 points (+10.5, then +32.5) |
| bump-hopper | Accuracy (0.9) | 34.5 at 0.6, 84.5 at 0.75, 136 at 0.9 | Never overtakes the drum; the steepest premise in the study |
| trench-turret v1 | Still accuracy (0.88) | 83 at 0.6, 59 at 0.75, 81 at 0.88 | Flat within noise: it rarely shoots standing still |
| trench-turret v1 | Moving accuracy (0.8) | 0.5 at 0.4, 46 at 0.6, 81 at 0.8 | Its whole case rests on this premise |

**Fragile ranking.** Four drum variants hand the lead to bump-hopper: 0.2 or 0.35 s per FUEL, and 0.6 or
0.75 accuracy. **Measure the drum's real cadence and accuracy first.**

**BUMP crossing** ([`results/bump-speed.json`](results/bump-speed.json), base candidates, speed factor on
every BUMP edge):

| Speed factor | trench-drum | bump-hopper | trench-turret v1 |
| --- | --- | --- | --- |
| 0.3 (slow loaded crossing) | 148 | 134.5 | 36 |
| 0.6 (scenario premise) | 158.5 | 136 | 81 |
| 1.0 (no penalty) | 209 | 154.5 | 73 |

- **The drum stays in the lead at every BUMP speed.** It has no break-even in 0.3–1.0, because it can take the TRENCH when the BUMPS are slow.
- **The hopper barely notices the BUMP**, losing only 1.5 points from 0.6 to 0.3. Its 60-FUEL loads mean few crossings.
- **What the BUMP sweep does not measure.** The real time and risk of crossing a 0.165 m BUMP loaded is untested, because the kinematic tier cannot drive over a BUMP (see the README).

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
- **Same role.** An alliance of three copies does best with the drum (+414). The hopper gains least (+364.5): three 60-FUEL robots compete for the same NEUTRAL ZONE FUEL.
- **Broken-down partners separate the candidates.**
  - The drum and hopper scored *below* the reference. With a stopped partner standing near the centre shooting spot, both spent most of the match trying to reach that pose and never switched to one of the other two (logged as a kernel limit).
  - The turret shoots on the move, so it kept scoring and beat the reference by 28.
  - This is partly a model limit: a real drive team would move to another spot. It is also a real hint: a fixed-pose shooter depends on a clear shooting lane.
- **The native `signalToNoiseRatio` (4.0–5.2) is driven by the same-role and broken-down sets.** Leave those two out and the between-set spread is within about two seed standard errors for the drum and hopper.

Superseded: [`results/partners-seeded-kit.json`](results/partners-seeded-kit.json) used the seeded kit workhorse as the "weak" partner. That bot cannot score 2026 FUEL, so the run is kept only as the source of the broken-down case.

## What to measure first

1. **Drum cadence and accuracy.** The ranking turns on whether a fixed drum sustains about 10 FUEL/s at 0.75–0.9 accuracy from 1–2 m.
2. **Hopper accuracy and real capacity.** Every 0.15 of accuracy is worth about 50 points, and capacity is the hopper's margin.
3. **Turret accuracy while moving.** Below about 0.6 the turret is not a contender.
4. **Loaded BUMP crossing.** Time and stability on a real BUMP, especially for the 28.5 in hopper.
5. **Climb value.** A LEVEL 1 climb pays 10; TRAVERSAL needs 50 TOWER points, which three LEVEL 1 climbs cannot reach.

## Open findings carried forward

- **Native limits.** `concept:check` passes perimeter and height for all three. Mass is a budget only; the inspection claims remain open (`limit.g302-b`, `g303-f`, `g303-i` and others, see each check file).
- **Model limits.** The rehearsal does not model shot drag or spin, accuracy that varies with range, or contact while crossing the BUMP. Its motion is optimistic.
- **Tier.** Every result comes from the kinematic tier. A whole-match 3D (`physics3d`) comparison was not run.
