# 2026 REBUILT strategy (provisional)

Agent FRC 0.186.2 (`c480c5d`), frc-design-kernel `435d515`, season pack 2026. Every study match is a 166 s
kinematic rehearsal on the project field ([`field/scenario.json`](field/scenario.json)), built by
`scripts/build_kickoff_2026.py` from the installed field geometry (with 3D MuJoCo `--strict-qc` verification
on the baseline and all ranked consequential replays):
- **Stock:** the native season stock, 408 FUEL (360 packed in `zone.neutral-zone-fuel-staging` + 24 per DEPOT),
  plus 8-FUEL preloads and staffed CHUTE feeds.
- **Field obstacles on:** robots cross the BUMPS with R405-compliant `0.063 m` bumper clearance (`<= 0.0635 m`
  BUMPER ZONE lower bound), `depot`/`outpost` nodes use `"region": "supply"` transit, and HUB/TOWER keep-out
  zones are active.
- **Cast:** six seeded median cyclers running the seeded `independent-cycler`.

Baseline match (seed 1): `241–245` kinematic (`0` QC failures) and `273–289` in 3D MuJoCo physics (`--strict-qc`
pass, `0` failures, `4` robots latched side-by-side on the 1.2 m rungs, `windowWaitS <= 2.4 s`).

## What the game pays

[`proposals/scorers-vs-climbers.json`](proposals/scorers-vs-climbers.json), checked with `proposal:check`
(result beside it in [`proposals/scorers-vs-climbers.result.json`](proposals/scorers-vs-climbers.result.json)):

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
| Cycler without its seeded climb | +10.5 |
| Independent cycler (seeded, climbs) | +7.5 |
| Source denier | −64.0 |
| Corridor warden | −76.5 |
| Pin defender | −79.5 |
| Ferry feeder | −88.5 |

**Role: an independent high-volume HUB scorer.** Dropping the climb is worth `+3.0` points (within 2-seed
noise); dedicated defense and ferrying lose `75–99` points relative to the top cycler (note that all cyclers
now actively collect, ferry, and shadow-defend during closed HUB windows instead of idling).
