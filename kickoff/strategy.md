# 2026 REBUILT strategy (provisional)

Agent FRC 0.174.0 (`256b127`), frc-design-kernel `bb374cc` (model 33, answers 3), season pack 2026.
Every match below is a 166 s kinematic rehearsal on the project field
([`field/scenario.json`](field/scenario.json), built by `scripts/build_kickoff_2026.py`), unless stated.

## The field the evidence uses

The seeded starter scenario (`seeded-cast/scenario.json`) does not play: four of its six robots sit idle
all match and the score is 16–15 (see the README). The project scenario is built from the installed field
geometry instead:

- **Stock:** the native season supplies, which are 360 NEUTRAL ZONE FUEL and both DEPOTS (408 FUEL), plus
  staffed CHUTE feeds and 8-FUEL preloads.
- **Field obstacles on:** robots cross the BUMPS, and the HUB and TOWER block them natively.
- **Corridor graph:** a project premise. Node placement is authored, and TRENCH heights come from the
  geometry. The BUMP edges carry an assumed 0.6 speed factor, which the BUMP study sweeps.
- **Cast:** every robot starts as a seeded median cycler running the seeded `independent-cycler`
  behavior, with veteran drivers.

Baseline match: 276–289, no violations, about 110–126 shots per robot. Every robot spends 32–39 s sitting
full, waiting for its HUB to activate.

## What the game pays

A whiteboard box score, [`proposals/scorers-vs-climbers.json`](proposals/scorers-vs-climbers.json), was
checked with `proposal:check`. Its result is in
[`proposals/scorers-vs-climbers.result.json`](proposals/scorers-vs-climbers.result.json).

| | FUEL scored | Paid | Match points | RP |
| --- | --- | --- | --- | --- |
| BLUE: three scorers, AUTO leader | 360 | 240 | 240 | 4 (win + ENERGIZED) |
| RED: three scorers that also climb LEVEL 1 | 300 | 200 | 230 | 1 (ENERGIZED) |

- **FUEL scored into an inactive HUB earns nothing.** Each alliance's HUB is active in only two of the four
  SHIFTS. BLUE's 360 FUEL paid 240 points and missed SUPERCHARGED, which counts paid FUEL only.
- **Three LEVEL 1 climbs pay 30 points.** That is short of the 50 TOWER points TRAVERSAL needs.
- **So the robot should hold FUEL through its inactive SHIFTS and empty it fast when the HUB opens.**
  Capacity (FUEL held) and cadence (FUEL per second when open) are the levers the candidates differ on.

The checker's automatic shift split does not run at this kernel, so the SHIFT FUEL is logged by hand as the
leader-split achievements (see the README).

## Which role

[`results/roles.json`](results/roles.json) ([page](results/roles.html)) is a native `concept:study`. B1 is
the seeded median cycler, and only its behavior changes. The context is regional, with seeds 1–2
(12 matches).

| B1 behavior | Mean margin |
| --- | --- |
| Cycler with a LEVEL 1 climb | +5.5 |
| Independent cycler (seeded) | −1.5 |
| Source denier | −57 |
| Corridor warden | −68.5 |
| Pin defender | −69.5 |
| Ferry feeder | −83.5 |

- **Role: independent high-volume HUB scorer.** Every defensive or support role loses 55–85 points to it.
- **A climb is a tie.** Adding a LEVEL 1 climb to the same cycler moved the margin by +7, inside the
  21–23-point seed spread.
- **Caveat:** with two seeds each, the 95 % intervals are very wide (about ±140). Only the 55-point and
  larger gaps are meaningful.

The seeded alliances' round robin ([`results/meta-discover.md`](results/meta-discover.md),
`meta:discover`, 25 matches, one seed) agrees.

| Alliance | Record | Mean margin | Nash weight |
| --- | --- | --- | --- |
| Three independent cyclers | 4–0 | +53.1 | 0.997 |
| Split-lane offense | 3–1 | +51.2 | 0.003 |
| Scorer + corridor warden | 2–2 | −25.6 | 0 |
| Pin pressure | 1–3 | −26.1 | 0 |
| Scorer + ferry feeder | 0–4 | −52.6 | 0 |

Not yet settled is whether a feeder or defender pays off with a different partner mix. The partner study
tests the candidates against four partner pairs, not other roles.
