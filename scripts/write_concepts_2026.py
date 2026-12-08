"""Write the 2026 concept bots (frc-design-kernel/concept@1) under kickoff/concepts/.

Each candidate is a different allocation for the same role: an independent high-volume HUB
scorer. Every number is a labelled premise with its basis. Run with any Python 3.14:

    python scripts/write_concepts_2026.py
"""
from __future__ import annotations

import json
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "kickoff" / "concepts"


def q(value, unit, basis, label="assumed"):
    return {"value": value, "unit": unit, "label": label, "basis": basis}


def rng(lo, hi, unit, basis, label="assumed"):
    return {"min": lo, "max": hi, "unit": unit, "label": label, "basis": basis}


FRAME = q(27.0, "in", "27 x 27 in frame: 108 in perimeter inside the 110 in R104 frame-perimeter limit with 2 in spare")
BUMPER = q(3.25, "in", "Typical 2.5 in pool noodle on 3/4 in backing; check against the BUMPER rules in preliminary design")
MASS = rng(43.0, 52.16, "kg", "About 82-100% of the 52.16 kg R103 robot mass limit (bumpers and battery excluded); concept:check screens the upper end")
TRENCH_STOWED = q(21.25, "in", "Fits under the TRENCH arm: 0.5398 m + the 0.02 m route margin <= 0.5652 m (kernel field, zone.under-trench-arm)", "required")
DRIVE_BASIS = "Default swerve bounds (docs/concept-bots.md): about 80% of free speed of purchased modules"


def drive(top_ms, accel, rot):
    return {"type": "swerve",
            "topSpeed": q(top_ms, "m/s", DRIVE_BASIS),
            "accel": q(accel, "m/s2", "Inside the 3.8-10.2 m/s2 default swerve band, current-limited"),
            "rotation": q(rot, "deg/s", "Inside the 180-540 deg/s planner caps")}


def intake(width_in, spp, basis):
    return {"id": "intake", "face": "front", "pieces": ["fuel"],
            "width": q(width_in, "in", basis),
            "extension": q(6.0, "in", "Over-bumper roller intake deployed 6 in beyond the bumper"),
            "headingTolerance": q(35.0, "deg", "Wide roller mouth; FUEL is a ball so orientation does not matter"),
            "secondsPerPiece": q(spp, "s", "Assumed full-width roller ingest rate; measure on a prototype first"),
            "requiresStop": False,
            "acquireHeight": rng(0.0, 0.2, "m", "Floor FUEL; 0.15 m ball rests below 0.2 m")}


def ranged(release_in, spp, acc, turret=None, moving=None, elevation=(55.0, 55.0), basis=""):
    r = {"releaseHeight": q(release_in, "in", "Shooter exit height on this body"),
         "launchSpeed": rng(5.0, 11.0, "m/s", "Flywheel exit-speed band to reach the 72 in HUB opening from the ALLIANCE ZONE"),
         "elevation": rng(elevation[0], elevation[1], "deg", f"Fixed hood at {elevation[0]:g} deg" if elevation[0] == elevation[1] else "Adjustable hood"),
         "aimTolerance": q(5.0, "deg", "Assumed aiming tolerance with vision alignment")}
    if elevation[0] != elevation[1]:
        r["elevationSlew"] = q(120.0, "deg/s", "Hood servo slew")
    if turret:
        r["turret"] = rng(turret[0], turret[1], "deg", "Turret sweep")
        r["turretSlew"] = q(400.0, "deg/s", "Turret slew with a geared brushless motor")
    if moving:
        r["firesWhileMoving"] = {"maxRobotSpeed": q(moving[0], "m/s", "Shoot-on-the-move speed cap"),
                                 "successFraction": q(moving[1], "1", "Assumed accuracy while moving")}
    return {"id": "shooter", "face": "front", "kind": "ranged", "pieces": ["fuel"],
            "secondsPerPiece": q(spp, "s", basis or "Assumed sustained feed-to-shot cadence"),
            "requiresStop": moving is None,
            "successFraction": q(acc, "1", "Assumed stationary accuracy into the HUB; the deciding premise to measure"),
            "ranged": r}


def bot(cid, name, basis, body, drv, inp, cap, outp, endgame=None):
    doc = {"schema": "frc-design-kernel/concept@1", "id": cid, "name": name, "basis": basis,
           "body": body, "mass": MASS, "drive": drv, "inputs": [inp],
           "storage": {"capacity": {"fuel": q(cap, "pieces", "Assumed clear hopper volume for 5.91 in FUEL in this body")},
                       "transferTime": q(0.1, "s", "Indexer hand-off to the shooter")},
           "outputs": [outp], "concurrency": {"intakeWhileScoring": False}}
    if endgame:
        doc["endgame"] = endgame
    return doc


def body(stowed, max_h, basis_max=""):
    return {"frameLength": FRAME, "frameWidth": FRAME, "bumper": BUMPER, "stowedHeight": stowed,
            "maxHeight": max_h, "maxReach": q(6.0, "in", "Deployed intake only"),
            "groundClearance": q(0.5, "in", "Swerve module belly pan clearance")}


CLIMB = {"climbTime": q(3.0, "s", "Assumed LEVEL 1 hook-and-lift time"),
         "reachHeight": q(29.0, "in", "Hook reaches above the 27 in LOW RUNG centre (0.6858 m)")}

CONCEPTS = [
    bot("trench-drum", "Trench Drum",
        "Low robot that drives under the TRENCH; a fixed-hood multi-wheel drum shoots a 40-FUEL hopper fast. No climber: the low body has no room, and 10 points a climb is under one cycle of FUEL.",
        body(TRENCH_STOWED, q(21.25, "in", "Nothing deploys upward"), ""),
        drive(4.6, 6.5, 400.0),
        intake(24.0, 0.08, "Full-width front roller, 24 in"),
        40, ranged(18.0, 0.1, 0.9, elevation=(68.0, 68.0),
                   basis=("Multi-wheel drum feeding about 10 FUEL/s. v2: fixed hood steepened from 55 to 68 deg; at 55 deg it had no "
                          "ballistic solution closer than about 1.2 m from the HUB centre and deadlocked when pushed there"))),
    bot("bump-hopper", "Bump Hopper",
        "Tall wide robot with a 60-FUEL net hopper. Too tall for the TRENCH, so it crosses the BUMPS. Adjustable hood, LEVEL 1 climb.",
        body(q(28.5, "in", "Net hopper to 28.5 in, under the 30 in R107 starting height"),
             q(29.5, "in", "Climber hook at 29.5 in, under the 30 in height limit"), ""),
        drive(4.3, 5.5, 330.0),
        intake(26.0, 0.07, "Wide front roller, 26 in"),
        60, ranged(26.0, 0.125, 0.9, elevation=(45.0, 70.0), basis="Dual flywheel at about 8 FUEL/s"),
        endgame=CLIMB),
    bot("trench-turret", "Trench Turret",
        ("Low turret robot that drives under the TRENCH and shoots while moving. v2: the LEVEL 1 climber is dropped (worth 10 "
         "points; the v1 robot spent about 8% of the match on it) and its volume goes to a 40-FUEL hopper and a second feeder."),
        body(TRENCH_STOWED, q(21.25, "in", "Nothing deploys upward once the climber is gone")),
        drive(4.6, 6.5, 400.0),
        intake(24.0, 0.09, "Front roller, 24 in"),
        40, ranged(18.0, 0.12, 0.88, turret=(-170.0, 170.0), moving=(2.5, 0.8), elevation=(40.0, 70.0),
                   basis="v2: dual-feed flywheel turret at about 8.3 FUEL/s (v1: single feed, 0.15 s)")),
]


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    for doc in CONCEPTS:
        (OUT / f"{doc['id']}.json").write_bytes((json.dumps(doc, indent=2) + "\n").encode("utf-8"))
        print(doc["id"])


if __name__ == "__main__":
    main()
