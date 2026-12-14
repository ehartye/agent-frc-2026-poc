# 2026 REBUILT strategy (provisional)

Season `2026` REBUILT role evaluation. Every study match is a `166 s` rehearsal on the project field ([`field/scenario.json`](field/scenario.json)), built by [`scripts/build_kickoff_2026.py`](../scripts/build_kickoff_2026.py) from the 2026 field geometry:

- **Stock:** the native season stock of `408` FUEL (`360` packed in the neutral zone + `24` per DEPOT), plus `8`-FUEL robot preloads and staffed CHUTE feeds.
- **Field obstacles active:** robots traverse the BUMPS with R405-compliant `0.063 m` bumper ground clearance (`<= 0.0635 m` / `2.5 in` BUMPER ZONE lower bound) and an assumed `0.6` BUMP edge speed factor; `depot` and `outpost` nodes use supply-zone transit; HUB and TOWER keep-out zones are enforced; `0.02 m` path clearance margin is active.
- **Cast for role screening:** six seeded median cyclers (`seeded-cast/bots/median-cycler.json`) running `independent-cycler`.

## What the game pays

[`proposals/scorers-vs-climbers.json`](proposals/scorers-vs-climbers.json), checked against the 2026 referee in [`proposals/scorers-vs-climbers.result.json`](proposals/scorers-vs-climbers.result.json):

| Alliance | FUEL scored | Match points | Ranking Points (RP) |
| --- | ---: | ---: | --- |
| BLUE: three scorers, AUTO leader | 360 | 240 | 4 (`Win` + `ENERGIZED RP`) |
| RED: three scorers that also climb LEVEL 1 | 300 | 230 | 1 (`ENERGIZED RP`) |

- **FUEL scored into an inactive HUB earns `0` points** and does not count toward `SUPERCHARGED RP` (`360` FUEL); the proposal check raises `uncredited-count` warnings on inactive shifts.
- **Three `LEVEL 1` TELEOP climbs pay `30` points**, short of `TRAVERSAL RP`'s `50`-point threshold (whereas staged `LEVEL 2` pays `20`, `AUTO LEVEL 1` pays `15`, and `TELEOP LEVEL 3` pays `30`).
- **Core implication:** robots should buffer FUEL through closed `25 s` shifts and unload rapidly when their HUB is active.

## Role comparison

[`results/roles.json`](results/roles.json) ([page](results/roles.html)) swaps only `B1`'s behavior across `12` kinematic matches in the regional context (seeds `1–2`, `12/12` QC pass, `0` rule violations, `fragile: false`):

| Rank | B1 behavior | Mean margin | 95% CI | Mean RP | Pareto |
| ---: | --- | ---: | --- | ---: | --- |
| 1 | `cycler-no-climb` (`behaviors/cycler-no-climb.json`) | −20.5 | −103.09 to +62.09 | 1.0 | yes |
| 2 | `independent-cycler` (seeded, L1 climb) | −28.0 | −142.35 to +86.35 | 1.0 | no |
| 3 | `source-denier` | −67.5 | −124.68 to −10.32 | 1.0 | no |
| 4 | `pin-defender` | −74.0 | −86.71 to −61.29 | 1.0 | no |
| 5 | `corridor-warden` | −83.5 | −153.38 to −13.62 | 1.0 | no |
| 6 | `ferry-feeder` (`behaviors/ferry-feeder.json`) | −93.0 | −220.06 to +34.06 | 1.0 | no |

## Alliance meta discovery

[`results/meta-discover.json`](results/meta-discover.json) ([summary](results/meta-discover.md)) evaluates five 3-robot alliance compositions in round-robin play:

| Rank | Alliance | W-L-T | Mean margin | Worst margin | Nash share | Class | Best counter |
| ---: | --- | --- | ---: | ---: | ---: | --- | --- |
| 1 | `split-lane-offense` | 4-0-0 | +62.4 | +15.5 | 100% | `meta-staple` | `baseline-cyclers` (+15.5) |
| 2 | `baseline-cyclers` | 3-1-0 | +47.4 | −15.5 | 0% | `dominated` | `split-lane-offense` (−15.5) |
| 3 | `choke-control` | 2-2-0 | −30.4 | −74.5 | 0% | `dominated` | `baseline-cyclers` (−74.5) |
| 4 | `pin-pressure` | 1-3-0 | −31.1 | −80.5 | 0% | `dominated` | `split-lane-offense` (−80.5) |
| 5 | `feeder-synergy` | 0-4-0 | −48.2 | −84.0 | 0% | `dominated` | `split-lane-offense` (−84.0) |

Dividing collection areas (`split-lane-offense`) eliminates double-commits (`0.0`) and leads every opposing archetype, while dedicated defender and ferry-feeder alliances trail by `78–111` points in mean margin.

**Provisional role:** an **independent high-volume HUB scorer** that buffers or banks FUEL during closed `25 s` shifts (using opportunistic ferrying and closed-window shadow defense rather than full-match defense), with optional staged `TOWER` climbing or closed-window `CORRAL` banking evaluated in [`conceptual-design.md`](conceptual-design.md).
