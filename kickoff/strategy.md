# 2026 REBUILT strategy brief (provisional)

**Status: provisional.** The agent wrote this brief to give conceptual design a role to work against. The team has not chosen a role. Reopen it when the team picks a role, or when the rules basis below changes.

## Rules basis

| Item | Value |
| --- | --- |
| Game | REBUILT 2026, from the native kernel game model |
| Kernel | `frc-design-kernel` `dbf91e7e05d74f64ea184ec51bedd8c72eb46eae` (model 33, answers 3), prepared by Agent FRC 0.165.0 |
| Event and level | `event.regional-district`, QUALIFICATION |
| Field and stock | Pinned copies in [`game/2026/`](game/2026/provenance.json). 360 FUEL in the NEUTRAL ZONE and 24 in each DEPOT. Robot PRELOADS (up to 8, G303-I), CHUTE and CORRAL FUEL are left out, the same for every robot |
| Match clock | AUTO 0–20 s, pause 20–23 s, TELEOP 23–163 s. A HUB scores only while active. The AUTO leader's HUB is inactive in SHIFTS 1 and 3 |
| Scoring | 1 point per FUEL in an active HUB. LEVEL 1 TOWER climb 15 points in AUTO and 10 in TELEOP; LEVEL 2 20; LEVEL 3 30 (private FRC wiki, `compendium-2026-rebuilt`) |
| Launch rule | **G407**: a ROBOT may launch FUEL into its HUB only with its BUMPERS partly or fully in its ALLIANCE ZONE. The rehearsal engine does not enforce it (see Open questions) |

## Role cards

Each role was played by the same mid-pack reference robot ([`cast/bots/regional-cycler.json`](cast/bots/regional-cycler.json)) in BLUE slot 1. The field, partners and opponents were the same each time, over 2 contexts × 6 field seeds. Margin is BLUE minus RED paid match points from the native referee. A 60 s behavior inspection confirmed each role does what its card says: the ferry releases FUEL at its ferry point, and the defender anchors on RED's corridors. Evidence: [`evidence/summary.json`](evidence/summary.json) (`roleCards`).

| Role | What it does for partners | Consumes or blocks | Mean margin (12) | vs independent scorer | Fallback |
| --- | --- | --- | --- | --- | --- |
| **Independent HUB scorer** | Adds its own FUEL in every active window | NEUTRAL ZONE FUEL, the shooting spot in front of its HUB | −17.3 | — | Feed partners when its HUB is inactive |
| Ferry feeder | Moves FUEL into the ALLIANCE ZONE for partners, mostly while its HUB is inactive | The same FUEL its partners would collect | −40.4 | −23.1 ± 14.0, independent scorer better in 10 of 12 | Score its own load |
| Corridor-warden defender | Holds the opponents' corridors | Its own scoring time | −39.9 | −22.6 ± 16.5, better in 11 of 12, **but see below** | Return to scoring |

The defender's own G403 MAJOR FOUL (crossing into the opponents' side in AUTO, 15 points to RED) fired in every one of its 12 matches. Without it the defender is about 8 points behind the scorer, which this sample cannot tell apart. The seeded defense behavior, not the role, caused the foul.

**Provisional role: independent HUB scorer**, a self-sufficient robot that carries its own load and empties it into an active HUB. The ferry lost about 23 margin points against the same peers. The defender comparison is inconclusive for the reason above. The private FRC wiki page `compendium-2026-rebuilt` records the same choice by 2910, 2046 and 1678 ("self-sufficiency first", "score 360 fuel without relying on partners"). What would overturn it: a ferry or a legal (AUTO-safe) defender that beats the independent scorer once FUEL scarcity is modelled. That includes the omitted PRELOADS and CHUTE FUEL, and opponents who starve the NEUTRAL ZONE.

**Not run:** `meta:discover` (the alliance meta matrix). Its seeded alliances use the broken seeded robots (5–6 kg, 5 FUEL) and behaviors whose area keys do not match the 2026 field, so its matrix would measure the seeder, not the game.

## Open questions carried into conceptual design

- **G407 is not enforced by the rehearsal.** A concept that fires while moving scored from the NEUTRAL ZONE behind its own HUB. The turret candidate's moving fire is therefore switched off. Firing while moving inside the ALLIANCE ZONE needs its own test.
- **Partner-help roles are only roughly modelled.** The ferry and defender cards use the seeded behaviors, corrected for 2026 area names. A team strategy session should test passing between shifts and stealing FUEL, which several 2026 teams credit (2056, 6800), before rejecting those roles.
- **The team has not decided.** The team needs to accept this role (or another) in writing: who chose, when, why, and what would reopen it.
