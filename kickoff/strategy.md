# REBUILT 2026 strategy brief (provisional role)

**Status:** provisional. The team has not chosen a role. This brief records the evidence and
the role the conceptual design assumes until the team decides.

**Rules basis:** kernel season 2026 (game manual TU22, field drawings FE-2026 rev B), frc-design-kernel
`8bd82df` (model 33, answers 3), event `event.regional-district`, QUALIFICATION, base reading.
Every rehearsal ran on Agent FRC 0.169.0 with a project shim for a kernel defect (see
[README](../README.md#how-the-evidence-was-produced)).

## What the game pays

| Source | Value | Notes |
| --- | --- | --- |
| FUEL in an active HUB | 1 point each | AUTO: both HUBs. TELEOP: the AUTO leader's HUB is active in SHIFTS 2 and 4, the other alliance's in SHIFTS 1 and 3, and both in TRANSITION and END GAME |
| TOWER LEVEL 1 | 15 (AUTO), 10 (TELEOP) | LEVEL 2 and 3 pay more in TELEOP; no concept here reaches them |
| ENERGIZED RP | 100 FUEL (regional) | 240 at district championships, 360 at the championship |
| SUPERCHARGED RP | 360 FUEL | 500 at the championship |
| TRAVERSAL RP | 50 TOWER points | Three TELEOP LEVEL 1 climbs make only 30 |

Supply: 504 FUEL. The NEUTRAL ZONE holds 360 (teams may add up to 48 more). Each DEPOT holds 24. Each CHUTE is fed 24 by the HUMAN PLAYER. Each robot preloads up to 8. Scored FUEL returns to the field from the HUB, so supply recycles.

## Whiteboard check (zero robots)

[`proposals/three-scorers-vs-supercharge.json`](proposals/three-scorers-vs-supercharge.json), checked
with `proposal:check` ([result](proposals/three-scorers-vs-supercharge.result.json)):

- **FUEL volume decides the game.** Three LEVEL 1 scorers with 196 FUEL make 226 points and 1 RP. An alliance that reaches 360 FUEL makes 360 points and 5 RP (WIN, ENERGIZED and SUPERCHARGED).
- **Climbs are a small, late add-on.** TRAVERSAL is out of reach with LEVEL 1 alone.
- **Caveat.** The check's clock model is optimistic: it calls 360 FUEL 19 % of the robot-seconds. The rehearsals below are the better guide to what robots can move.

## Role cards and the matched comparison

One robot (B1) changes role; its partners B2–B3 and all of RED are the seeded median cycler (18 FUEL,
4.4 m/s, 0.549 m tall) running the project's [hopper-cycler](behaviors/hopper-cycler.json) behavior.
Full native field, 360 NEUTRAL ZONE FUEL, seeds 1–3, kinematic tier.
Runner: [`scripts/run_matches.py`](../scripts/run_matches.py) with
[`experiments/role-comparison/jobs.json`](../experiments/role-comparison/jobs.json); rows in
[`strategy/role-comparison.json`](strategy/role-comparison.json).

| Role (B1) | What it does | Margins (seeds 1, 2, 3) | Paired change vs scorer | Verdict |
| --- | --- | --- | --- | --- |
| Independent HUB scorer | Fills to capacity, scores in the active HUB, stages while inactive, LEVEL 1 climb if worth it | −8, +21, −51 | 0 | Baseline |
| Shift banker | Scores while its HUB is active; while inactive, carries NEUTRAL ZONE FUEL home instead of waiting | +8, −5, −24 | +16, −26, +27 (mean +5.7) | Ties the scorer within seed noise; captures more FUEL (123–144 vs 100–116) |
| Ferry feeder | Never shoots; carries NEUTRAL ZONE FUEL to a drop point in its ALLIANCE ZONE | −58, −89, −68 | −50, −110, −17 (mean −59) | Loses on every seed: partners already have enough FUEL nearby |
| Corridor warden (seeded defender) | Holds a corridor | −41, −103, −48 | −33, −124, +3 (mean −51) | Lowered RED by about 25 points (229, 271 and 246 against 279, 242 and 300), but BLUE lost a scorer worth more. **Weak evidence:** one seeded defense behavior, untuned |

Seed noise is about ±35 points on one match, so only the feeder and defender results are clearly outside it. These matches ran to 163 s, before the TOWER assessment, so climbs paid nothing. The scorer and banker behaviors spend time climbing and the feeder and defender do not, so this bias runs against the scorer. The scorer's lead is therefore conservative.

- **Documented tournament not completed.** `meta:discover` over the four alliances in [`alliances/`](alliances/) is the documented path. It plays its matrix serially at about 3 minutes a 2026 match, with no progress output, and was stopped after 50 minutes without a result. The matched comparison above answers the same one-change question in about 8 minutes.

## Provisional role

**Independent high-volume HUB scorer.** It should bank NEUTRAL ZONE FUEL during its inactive shifts when that is cheaper than waiting, and add a LEVEL 1 climb only if it costs no scoring.

- **Why.** FUEL volume pays most, it recycles, and the RP thresholds are FUEL counts. Feeding partners and defending both lost to scoring in the matched comparison.
- **Fallback.** A climb-capable scorer that banks FUEL during inactive shifts.
- **What would reopen it.** A defense that denies an opponent more than the roughly 50–60 points one scorer adds; a field where NEUTRAL ZONE FUEL runs short, which would make ferrying valuable; or events where TRAVERSAL becomes reachable.
- **Who decides.** The team chooses the role. Nothing here is a selection.

## Open rule and model questions

- **G407.** A launch counts only with the robot's BUMPERS in its ALLIANCE ZONE. The kernel enforces this in 0.169.0 (`launchZoneRefusals`); every concept here shoots from inside the zone.
- **BUMP traversal.** The kinematic tier treats a BUMP as a wall, so every rehearsal ran with field obstacles off. The HUB and TOWER were blocked through the corridor graph instead, and the BUMP was given an assumed speed factor of 0.6. The real cost of crossing a BUMP loaded is untested.
- **The NEUTRAL ZONE count is a choice.** 360 is the native minimum; teams may add up to 48.
