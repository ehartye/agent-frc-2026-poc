# 2026 REBUILT strategy (provisional)

Agent FRC 0.176.0 (`9e695060`), frc-design-kernel `bd608d1`, season pack 2026. Every match is a 166 s kinematic
rehearsal on the project field ([`field/scenario.json`](field/scenario.json)), built by
`scripts/build_kickoff_2026.py` from the installed field geometry:
- **Stock:** the native season stock, 408 FUEL.
- **Field obstacles on:** robots cross the BUMPS, and the HUB and TOWER block them.
- **Cast:** six seeded median cyclers running the seeded `independent-cycler`.

Baseline match: 269–269, with every robot shooting 89–119 FUEL and four LEVEL 1 climbs.

## What the game pays

[`proposals/scorers-vs-climbers.json`](proposals/scorers-vs-climbers.json), checked with `proposal:check`
(result beside it):

| | FUEL scored | Match points | RP |
| --- | --- | --- | --- |
| BLUE: three scorers, AUTO leader | 360 | 240 | 4 (win + ENERGIZED) |
| RED: three scorers that also climb LEVEL 1 | 300 | 230 | 1 (ENERGIZED) |

- **FUEL scored into an inactive HUB earns nothing,** and it does not count toward SUPERCHARGED. The checker
  warns on each such row.
- **Three LEVEL 1 climbs are worth 30 points,** short of TRAVERSAL's 50.
- **So the robot should hold FUEL through its closed SHIFTS and empty it fast when its HUB opens.**

## Which role

[`results/roles.json`](results/roles.json) ([page](results/roles.html)) is a native `concept:study`. B1 is
the seeded median cycler and only its behavior changes. The context is regional, with seeds 1–2 (12 matches).

| B1 behavior | Mean margin |
| --- | --- |
| Cycler without its seeded climb | +7.5 |
| Independent cycler (seeded, climbs) | +1 |
| Source denier | −53.5 |
| Ferry feeder | −69.5 |
| Corridor warden | −72 |
| Pin defender | −72.5 |

The seeded alliances' round robin ([`results/meta-discover.md`](results/meta-discover.md), 25 matches)
agrees: the two all-scorer alliances lead (split-lane offense 4–0, baseline cyclers 3–1), and the ferry
alliance loses every match.

**Role: an independent high-volume HUB scorer.** A climb is a tie. Defence and ferrying lose 54–73 points.
With two seeds, only gaps of about 50 points or more are meaningful.
