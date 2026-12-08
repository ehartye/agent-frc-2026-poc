"""Write the 2026 candidate concept bots (and drum v1) and the fill-to-capacity cycler behaviors.

Each concept starts from the seeded median cycler (kickoff/seeded-cast/bots/median-cycler.json) and
changes only the premises named below; every changed value is labelled "assumed" with its basis.
Run with any Python >= 3.14:  python scripts/write_concepts_2026.py
"""
from __future__ import annotations

import copy
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SEED = ROOT / "kickoff" / "seeded-cast"
CONCEPTS = ROOT / "kickoff" / "concepts"
BEHAVIORS = ROOT / "kickoff" / "behaviors"


def q(value, unit, basis):
    return {"value": value, "unit": unit, "label": "assumed", "basis": basis}


def rng(lo, hi, unit, basis):
    return {"min": lo, "max": hi, "unit": unit, "label": "assumed", "basis": basis}


def base():
    return json.loads((SEED / "bots" / "median-cycler.json").read_text(encoding="utf-8"))


def trench_turret():
    b = base()
    b.update(id="trench-turret", name="Trench Turret",
             basis="Low robot that drives under the TRENCH arm (0.5652 m) and fires while moving from a full turret. "
                   "Mid capacity, fastest cycle through the shortest lane.")
    b["body"]["stowedHeight"] = q(0.50, "m", "Under the 0.5652 m TRENCH arm with the 0.02 m scenario margin and 0.045 m spare")
    b["body"]["maxHeight"] = q(0.50, "m", "Nothing extends upward; the robot must stay TRENCH-legal all match")
    b["mass"] = rng(46.0, 51.0, "kg", "Turret, two flywheels and a 35-FUEL hopper on a low swerve; 88-98 % of the 52.16 kg limit")
    b["storage"]["capacity"]["fuel"] = q(35.0, "pieces", "Low wide hopper over the full 0.671 m frame below 0.50 m")
    b["inputs"][0]["width"] = q(0.62, "m", "Full-width over-bumper roller intake")
    b["inputs"][0]["secondsPerPiece"] = q(0.2, "s", "Full-width intake indexing about 5 FUEL/s")
    o = b["outputs"][0]
    o["secondsPerPiece"] = q(0.2, "s", "Dual-flywheel turret feeding about 5 FUEL/s")
    o["successFraction"] = q(0.88, "1", "Assumed stationary accuracy; a premise to measure")
    o["ranged"]["releaseHeight"] = q(0.48, "m", "Turret exit just under the stowed height")
    o["ranged"]["turret"] = rng(-180.0, 180.0, "deg", "Full turret so it can fire on the move in any heading")
    o["ranged"]["firesWhileMoving"]["maxRobotSpeed"] = q(3.0, "m/s", "Shoot-on-the-move speed limit")
    o["ranged"]["firesWhileMoving"]["successFraction"] = q(0.8, "1", "Assumed moving accuracy; a premise to measure")
    b.pop("endgame", None)
    return b, 35


def bump_hopper():
    b = base()
    b.update(id="bump-hopper", name="Bump Hopper",
             basis="Tall robot with a very large hopper that crosses the BUMPS only. It banks FUEL through the inactive "
                   "SHIFTS and empties it when its HUB opens. Adjustable hood, no turret, LEVEL 1 climb.")
    b["body"]["stowedHeight"] = q(0.75, "m", "Tall hopper up to the 0.762 m starting-height limit; cannot pass the TRENCH")
    b["body"]["maxHeight"] = q(0.75, "m", "No extension above the hopper")
    b["mass"] = rng(48.0, 52.0, "kg", "Large hopper, hood shooter and a LEVEL 1 hook; 92-100 % of the 52.16 kg limit")
    b["storage"]["capacity"]["fuel"] = q(70.0, "pieces", "Full-height hopper over the 0.671 m frame")
    b["inputs"][0]["secondsPerPiece"] = q(0.25, "s", "Front roller intake about 4 FUEL/s")
    o = b["outputs"][0]
    o["secondsPerPiece"] = q(0.12, "s", "Three-wheel hood shooter about 8 FUEL/s")
    o["requiresStop"] = True
    o["successFraction"] = q(0.9, "1", "Assumed stationary accuracy from a stop; a premise to measure")
    o["ranged"]["releaseHeight"] = q(0.70, "m", "Shooter exit at the top of the hopper")
    o["ranged"]["elevation"] = rng(50.0, 75.0, "deg", "Adjustable hood")
    o["ranged"]["turret"] = rng(-5.0, 5.0, "deg", "No turret: the drivetrain aims; small tolerance band only")
    o["ranged"].pop("firesWhileMoving", None)
    b["endgame"] = {"climbTime": q(3.0, "s", "Assumed LEVEL 1 hook-and-lift time"),
                    "reachHeight": q(0.75, "m", "Hook at the top of the hopper, above the 0.6858 m LOW RUNG")}
    return b, 70


def trench_drum_v1():
    b = base()
    b.update(id="trench-drum-v1", name="Trench Drum v1",
             basis="Low, light robot with a fixed-hood drum shooter: modest capacity but the fastest dump, so it "
                   "empties in a few seconds whenever its HUB is active. TRENCH and BUMP access, no turret, no climb.")
    b["body"]["stowedHeight"] = q(0.50, "m", "Under the 0.5652 m TRENCH arm with margin")
    b["body"]["maxHeight"] = q(0.50, "m", "Nothing extends upward")
    b["mass"] = rng(40.0, 45.0, "kg", "No turret, no climber; 77-86 % of the 52.16 kg limit")
    b["drive"]["topSpeed"] = q(4.8, "m/s", "Lighter robot geared for speed")
    b["storage"]["capacity"]["fuel"] = q(25.0, "pieces", "Low hopper ahead of the drum")
    b["inputs"][0]["width"] = q(0.62, "m", "Full-width intake")
    b["inputs"][0]["secondsPerPiece"] = q(0.2, "s", "Full-width intake about 5 FUEL/s")
    o = b["outputs"][0]
    o["secondsPerPiece"] = q(0.08, "s", "Multi-wheel drum about 12 FUEL/s")
    o["requiresStop"] = True
    o["successFraction"] = q(0.88, "1", "Assumed stationary accuracy with a fixed hood; a premise to measure")
    o["ranged"]["releaseHeight"] = q(0.45, "m", "Drum exit below the stowed height")
    o["ranged"]["elevation"] = rng(65.0, 65.0, "deg", "Fixed hood")
    o["ranged"]["turret"] = rng(-5.0, 5.0, "deg", "No turret: the drivetrain aims")
    o["ranged"].pop("elevationSlew", None)
    o["ranged"].pop("firesWhileMoving", None)
    b.pop("endgame", None)
    return b, 25


def trench_drum():
    b = base()
    b.update(id="trench-drum", name="Trench Drum",
             basis="Low, light robot with a fixed-hood drum shooter that empties in a few seconds whenever its HUB is "
                   "active. TRENCH and BUMP access, no turret, no climb. v2: 50 FUEL in a full-length low hopper; v1 "
                   "(25 FUEL) sat full for 42 s a match and ranked last of the three.")
    b["body"]["stowedHeight"] = q(0.50, "m", "Under the 0.5652 m TRENCH arm with margin")
    b["body"]["maxHeight"] = q(0.50, "m", "Nothing extends upward")
    b["mass"] = rng(42.0, 47.0, "kg", "No turret, no climber, larger hopper; 81-90 % of the 52.16 kg limit")
    b["drive"]["topSpeed"] = q(4.8, "m/s", "Lighter robot geared for speed")
    b["storage"]["capacity"]["fuel"] = q(50.0, "pieces", "Full-length low hopper over the 0.671 m frame below 0.50 m")
    b["inputs"][0]["width"] = q(0.62, "m", "Full-width intake")
    b["inputs"][0]["secondsPerPiece"] = q(0.2, "s", "Full-width intake about 5 FUEL/s")
    o = b["outputs"][0]
    o["secondsPerPiece"] = q(0.08, "s", "Multi-wheel drum about 12 FUEL/s")
    o["requiresStop"] = True
    o["successFraction"] = q(0.88, "1", "Assumed stationary accuracy with a fixed hood; a premise to measure")
    o["ranged"]["releaseHeight"] = q(0.45, "m", "Drum exit below the stowed height")
    o["ranged"]["elevation"] = rng(65.0, 65.0, "deg", "Fixed hood")
    o["ranged"]["turret"] = rng(-5.0, 5.0, "deg", "No turret: the drivetrain aims")
    o["ranged"].pop("elevationSlew", None)
    o["ranged"].pop("firesWhileMoving", None)
    b.pop("endgame", None)
    return b, 50


def behavior(climb):
    """The seeded independent-cycler, set to fill to capacity before scoring.

    The kernel clamps min_batch and fill_target to the robot's capacity (role_ai.py), so 200 means "full".
    One behavior for every candidate keeps a capacity sweep meaningful: a capacity-scaled behavior would
    hold min_batch and fill_target fixed while the sweep changes the capacity.
    """
    beh = json.loads((SEED / "behaviors" / "independent-cycler.json").read_text(encoding="utf-8"))
    beh["label"] = "Cycler, fill to capacity" + (" + LEVEL 1 climb" if climb else "")
    seeded_climb = [m for m in beh["behaviors"] if m["module"] == "endgame_climb"]
    beh["behaviors"] = [m for m in beh["behaviors"] if m["module"] != "endgame_climb"]  # 0.175.0 seeds a climb
    for m in beh["behaviors"]:
        if m["module"] == "score_target":
            m["params"]["min_batch"] = 200
        if m["module"] == "collect_stock":
            m["params"]["fill_target"] = 200
    if climb:
        beh["behaviors"].insert(0, seeded_climb[0] if seeded_climb else {"module": "endgame_climb", "priority": 4.0,
                                    "params": {"start_remaining_s": 14.0, "expected_points": 10.0, "cycle_points": 8.0}})
    return beh


def write(path, doc):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(doc, indent=2) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    for make in (trench_turret, bump_hopper, trench_drum, trench_drum_v1):
        bot, cap = make()
        write(CONCEPTS / f"{bot['id']}.json", bot)
        print("wrote", bot["id"], cap)
    write(BEHAVIORS / "cycler-full.json", behavior(False))
    write(BEHAVIORS / "cycler-full-climb.json", behavior(True))
    plain = json.loads((SEED / "behaviors" / "independent-cycler.json").read_text(encoding="utf-8"))
    plain["label"] = "Independent Cycler without its seeded climb"
    plain["behaviors"] = [m for m in plain["behaviors"] if m["module"] != "endgame_climb"]
    write(BEHAVIORS / "cycler-no-climb.json", plain)  # role study: the seeded cycler with and without a climb
