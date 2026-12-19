"""Write the 2026 candidate concept bots and match behaviors.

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
    b["mass"] = rng(46.0, 51.0, "kg", "Turret, two flywheels and a 20-FUEL unobstructed hopper on a low swerve; 88-98 % of the 52.16 kg limit")
    b["storage"]["capacity"]["fuel"] = q(20.0, "pieces", "Unobstructed low hopper below the 0.446 m stepped 360-deg turret firing rim and outside the turret rotation pocket on the 0.671 m frame (20 FUEL packed inside unobstructed bay)")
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
    return b, 20


def bump_hopper():
    b = base()
    b.update(id="bump-hopper", name="Bump Hopper",
             basis="Tall robot with a very large hopper that crosses the BUMPS only. It banks FUEL through the inactive "
                   "SHIFTS and empties it when its HUB opens. Adjustable hood, no turret, LEVEL 1 climb.")
    b["body"]["stowedHeight"] = q(0.70, "m", "Tall BUMPS-only hopper with R107 margin below 0.762 m; cannot pass the 0.5652 m TRENCH")
    b["body"]["maxHeight"] = q(0.75, "m", "R107-compliant headroom below the 0.762 m vertical limit")
    b["mass"] = rng(48.0, 52.0, "kg", "Large hopper, hood shooter and a LEVEL 1 hook; 92-100 % of the 52.16 kg limit")
    b["storage"]["capacity"]["fuel"] = q(40.0, "pieces", "Full-height hopper over the 0.671 m frame (40 FUEL envelope bound)")
    b["inputs"][0]["secondsPerPiece"] = q(0.25, "s", "Front roller intake about 4 FUEL/s")
    o = b["outputs"][0]
    o["secondsPerPiece"] = q(0.12, "s", "Three-wheel hood shooter about 8 FUEL/s")
    o["requiresStop"] = True
    o["successFraction"] = q(0.9, "1", "Assumed stationary accuracy from a stop; a premise to measure")
    o["ranged"]["releaseHeight"] = q(0.68, "m", "Shooter exit at the top of the 0.70 m hopper")
    o["ranged"]["elevation"] = rng(50.0, 75.0, "deg", "Adjustable hood")
    o["ranged"]["turret"] = rng(-25.0, 25.0, "deg", "Limited +/-25 deg aim trim on the hood so 40-FUEL stationary bursts finish cleanly")
    o["ranged"].pop("firesWhileMoving", None)
    b["endgame"] = {"climbTime": q(3.0, "s", "Assumed LEVEL 1 hook-and-lift time"),
                    "reachHeight": q(0.74, "m", "Hook up to 0.74 m above carpet, above the 0.6858 m LOW RUNG with R107 headroom")}
    return b, 40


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
             basis="Low, light robot with a fixed-hood drum shooter and 26-FUEL unobstructed low hopper that empties in "
                   "~2.2 s whenever its HUB is active. TRENCH and BUMP access, no turret, no climb.")
    b["body"]["stowedHeight"] = q(0.50, "m", "Under the 0.5652 m TRENCH arm with margin")
    b["body"]["maxHeight"] = q(0.50, "m", "Nothing extends upward")
    b["mass"] = rng(42.0, 47.0, "kg", "No turret, no climber, full-length low hopper; 81-90 % of the 52.16 kg limit")
    b["drive"]["topSpeed"] = q(4.8, "m/s", "Lighter robot geared for speed")
    b["storage"]["capacity"]["fuel"] = q(26.0, "pieces", "Unobstructed low hopper over the 0.671 m frame below 0.50 m after stepping down the front firing-sector wall to clear the 65 deg drum launch cone (26 FUEL packed inside unobstructed bay)")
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
    return b, 26


def bump_hopper_l2():
    b, _ = bump_hopper()
    b.update(
        id="bump-hopper-l2",
        name="Bump Hopper L2",
        basis="Tall 38-FUEL bumper-crosser with an R107-compliant staged two-rung climber (<= 0.75 m per stage) "
              "that climbs RUNG LOW -> RUNG MID for LEVEL 2 (20 pts) in TELEOP.",
    )
    b["storage"]["capacity"]["fuel"] = q(38.0, "pieces", "Full-height hopper beside 2-stage climber over the 0.671 m frame (<= 40 FUEL envelope bound)")
    b["mass"] = rng(49.0, 52.0, "kg", "Large hopper, hood shooter, and 2-stage L2 climber; 94-100 % of the 52.16 kg limit")
    b["endgame"] = {
        "climbTime": q(4.0, "s", "Assumed staged two-rung L1->L2 climb time"),
        "reachHeight": q(0.74, "m", "R107-compliant 0.74 m vertical reach per rung stage with headroom below 0.762 m"),
        "targetKey": "thing.rung-mid blue 1",
        "periods": ["TELEOP"],
        "multiStage": True,
        "maxStages": 2,
    }
    return b, 38


def trench_climber_l3():
    b = base()
    b.update(
        id="trench-climber-l3",
        name="Trench Climber L3",
        basis="Low 17-FUEL TRENCH-capable scorer (stowed <= 0.50 m) with a compact R107-compliant 3-stage telescoping "
              "climber (<= 0.75 m per stage) capable of LEVEL 1 Auto (15 pts), unlatching at TELEOP, and LEVEL 3 Teleop (30 pts).",
    )
    b["body"]["frameWidth"] = q(0.60, "m", "Slightly narrower 0.60 m frame for side-by-side Tower climbing clearance")
    b["body"]["stowedHeight"] = q(0.50, "m", "Under the 0.5652 m TRENCH arm when stowed")
    b["body"]["maxHeight"] = q(0.75, "m", "R107-compliant telescoping climb reach <= 0.762 m vertical limit")
    b["mass"] = rng(47.0, 51.0, "kg", "Low 17-FUEL hopper, shooter, and 3-stage telescoping climber; 90-98 % of 52.16 kg limit")
    b["drive"]["topSpeed"] = q(4.6, "m/s", "Light low-CG swerve geared for TRENCH cycles")
    b["storage"]["capacity"]["fuel"] = q(17.0, "pieces", "Unobstructed low hopper on the narrower 0.60 m frame after reserving the 3-stage climber mast and stepped front turret firing-sector wall (17 FUEL packed inside unobstructed bay)")
    b["inputs"][0]["width"] = q(0.62, "m", "Full-width over-bumper roller intake")
    b["inputs"][0]["secondsPerPiece"] = q(0.2, "s", "Full-width intake indexing about 5 FUEL/s")
    o = b["outputs"][0]
    o["secondsPerPiece"] = q(0.10, "s", "Compact dual-roller shooter about 10 FUEL/s")
    o["requiresStop"] = True
    o["successFraction"] = q(0.90, "1", "Assumed stationary accuracy; a premise to measure")
    o["ranged"]["releaseHeight"] = q(0.46, "m", "Shooter exit below the 0.50 m stowed height")
    o["ranged"]["elevation"] = rng(55.0, 72.0, "deg", "Adjustable hood")
    o["ranged"]["turret"] = rng(-35.0, 35.0, "deg", "Compact limited-sweep aim trim so stationary shots finish cleanly")
    o["ranged"].pop("firesWhileMoving", None)
    b["endgame"] = {
        "climbTime": q(4.5, "s", "Assumed R107-compliant 3-stage rung-by-rung L1->L2->L3 climb time (~1.5 s per rung)"),
        "reachHeight": q(0.74, "m", "R107-compliant 0.74 m vertical reach per stage with headroom below 0.762 m"),
        "targetKey": "thing.rung-high blue 1",
        "periods": ["AUTO", "TELEOP"],
        "unlatchAfterAuto": True,
        "multiStage": True,
        "maxStages": 3,
    }
    return b, 17


def outpost_banker():
    b = base()
    b.update(
        id="outpost-banker",
        name="Outpost Banker",
        basis="Fast TRENCH-capable 24-FUEL collector/feeder with a front low-release corral banking mode and ranged HUB "
              "shooter. Banks FUEL into thing.corral via route.robot-to-corral when HUB is closed and scores when HUB opens.",
    )
    b["body"]["stowedHeight"] = q(0.50, "m", "Under the 0.5652 m TRENCH arm with margin")
    b["body"]["maxHeight"] = q(0.50, "m", "Nothing extends upward; TRENCH-legal all match")
    b["mass"] = rng(43.0, 48.0, "kg", "Low 24-FUEL hopper, fast intake, low corral release, and shooter; 82-92 % of 52.16 kg limit")
    b["drive"]["topSpeed"] = q(4.9, "m/s", "Fast TRENCH-capable swerve for OUTPOST cycling")
    b["drive"]["accel"] = q(5.0, "m/s2", "Crisp acceleration for short-turn banking runs")
    b["storage"]["capacity"]["fuel"] = q(24.0, "pieces", "Full-length low hopper below 0.50 m stowed height (<= 27 FUEL envelope bound)")
    b["inputs"][0]["width"] = q(0.62, "m", "Full-width intake")
    b["inputs"][0]["secondsPerPiece"] = q(0.16, "s", "Fast full-width roller intake (~6.25 FUEL/s)")
    o = b["outputs"][0]
    o["secondsPerPiece"] = q(0.10, "s", "Fast fixed/hooded HUB shooter (~10 FUEL/s)")
    o["requiresStop"] = True
    o["successFraction"] = q(0.88, "1", "Assumed stationary HUB shooting accuracy")
    o["ranged"]["releaseHeight"] = q(0.46, "m", "Shooter exit below the 0.50 m stowed height")
    o["ranged"]["elevation"] = rng(55.0, 72.0, "deg", "Adjustable hood")
    o["ranged"]["turret"] = rng(-35.0, 35.0, "deg", "Compact limited-sweep aim trim so stationary shots finish cleanly")
    o["ranged"].pop("firesWhileMoving", None)
    b["outputs"].append({
        "id": "bank",
        "face": "front",
        "kind": "place",
        "pieces": ["fuel"],
        "secondsPerPiece": q(0.12, "s", "Low-release corral banking ejection cadence (~8 FUEL/s)"),
        "requiresStop": False,
        "successFraction": q(0.98, "1", "Short-range roll through the 0.178 m-tall bottom opening into thing.corral"),
        "place": {
            "standOff": rng(0.25, 0.55, "m", "Approach standoff outside the OUTPOST bottom opening"),
            "headingTolerance": q(25.0, "deg", "Angular tolerance facing the bottom opening lanes"),
            "releaseHeight": rng(0.08, 0.22, "m", "Low floor release inside the [0.048, 0.226] m bottom opening band"),
            "liftRate": q(1.0, "m/s", "No vertical lift required for low corral ejection"),
        },
    })
    b.pop("endgame", None)
    return b, 20


def behavior(climb):
    """The seeded independent-cycler, set to fill to capacity before scoring.

    The kernel clamps min_batch and fill_target to the robot's capacity (role_ai.py), so 200 means "full".
    One behavior for every candidate keeps a capacity sweep meaningful: a capacity-scaled behavior would
    hold min_batch and fill_target fixed while the sweep changes the capacity.
    """
    beh = json.loads((SEED / "behaviors" / "independent-cycler.json").read_text(encoding="utf-8"))
    beh["label"] = "Cycler, fill to capacity" + (" + LEVEL 1 climb" if climb else "")
    seeded_climb = [m for m in beh["behaviors"] if m["module"] == "endgame_climb"]
    beh["behaviors"] = [m for m in beh["behaviors"] if m["module"] != "endgame_climb"]
    for m in beh["behaviors"]:
        if m["module"] == "score_target":
            m["params"]["min_batch"] = 200
        if m["module"] == "collect_stock":
            m["params"]["fill_target"] = 200
    areas = beh.get("stock_selector", {}).get("areas", {})
    for key in ("zone.alliance-zone blue 1", "zone.alliance-zone red 1"):
        if key in areas:
            areas[key]["priority"] = 2.5
    if climb:
        beh["behaviors"].insert(0, seeded_climb[0] if seeded_climb else {"module": "endgame_climb", "priority": 4.0,
                                    "params": {"start_remaining_s": 14.0, "expected_points": 10.0, "cycle_points": 8.0}})
    return beh


def behavior_l1_climb():
    beh = behavior(False)
    beh["label"] = "Cycler, fill to capacity + LEVEL 1 climb (13.0 s)"
    beh["behaviors"].insert(0, {
        "module": "endgame_climb",
        "priority": 4.0,
        "params": {
            "period": "TELEOP",
            "start_remaining_s": 13.0,
            "expected_points": 10.0,
            "cycle_points": 2.0,
        },
    })
    return beh


def behavior_l2_climb():
    beh = behavior(False)
    beh["label"] = "Cycler, fill to capacity + LEVEL 2 staged climb"
    beh["behaviors"].insert(0, {
        "module": "endgame_climb",
        "priority": 4.0,
        "params": {
            "period": "TELEOP",
            "start_remaining_s": 17.5,
            "expected_points": 20.0,
            "cycle_points": 2.0,
        },
    })
    return beh


def behavior_l3_climb():
    beh = behavior(False)
    beh["label"] = "Cycler, fill to capacity + LEVEL 3 staged climb"
    beh["behaviors"].insert(0, {
        "module": "endgame_climb",
        "priority": 4.0,
        "params": {
            "period": "TELEOP",
            "start_remaining_s": 17.5,
            "expected_points": 30.0,
            "cycle_points": 2.0,
        },
    })
    return beh


def behavior_auto_l1_teleop_l3(teleop_start_s=15.0, include_defend=True, commitment_s=None):
    beh = behavior(False)
    beh["label"] = "Cycler + AUTO LEVEL 1 climb (unlatch at TELEOP) + TELEOP LEVEL 3 staged climb"
    if not include_defend:
        beh["behaviors"] = [m for m in beh["behaviors"] if m["module"] != "defend_zone"]
    if commitment_s is not None:
        beh.setdefault("arbiter", {})["commitment_s"] = commitment_s
    beh["behaviors"].insert(0, {
        "module": "endgame_climb",
        "priority": 4.0,
        "params": {
            "period": "TELEOP",
            "start_remaining_s": teleop_start_s,
            "expected_points": 30.0,
            "cycle_points": 2.0,
        },
    })
    beh["behaviors"].insert(0, {
        "module": "endgame_climb",
        "priority": 4.5,
        "params": {
            "period": "AUTO",
            "start_remaining_s": 10.0,
            "expected_points": 15.0,
            "cycle_points": 2.0,
            "unlatch_after_auto": True,
        },
    })
    return beh


def behavior_banker_corral():
    beh = json.loads((SEED / "behaviors" / "independent-cycler.json").read_text(encoding="utf-8"))
    beh["label"] = "Outpost Banker: bank FUEL into CORRAL when HUB closed, cycle/score when HUB open"
    beh["behaviors"] = [m for m in beh["behaviors"] if m["module"] not in ("endgame_climb", "defend_zone")]
    for m in beh["behaviors"]:
        if m["module"] == "score_target":
            m["priority"] = 3.0
            m["params"]["min_batch"] = 12
            m["params"]["when_closed"] = "defer"
            m["params"]["stage_lead_s"] = 2.5
        elif m["module"] == "collect_stock":
            m["priority"] = 2.0
            m["params"]["fill_target"] = 200
        elif m["module"] == "ferry_stock":
            m["priority"] = 1.5
    beh["behaviors"].insert(1, {
        "module": "bank_stock",
        "priority": 2.5,
        "params": {
            "only_when_window_closed": True,
            "min_next_window_s": 5.0,
            "min_batch": 6,
        },
    })
    areas = beh.get("stock_selector", {}).get("areas", {})
    for key in ("zone.alliance-zone blue 1", "zone.alliance-zone red 1",
                "zone.outpost-area blue 1", "zone.outpost-area red 1",
                "zone.corral blue 1", "zone.corral red 1",
                "zone.chute blue 1", "zone.chute red 1"):
        if key in areas:
            areas[key]["priority"] = 2.6
    return beh


def behavior_human_route():
    """Alliance/human-route cycler: prioritize DEPOT, OUTPOST, and CHUTE feeds with batch=8 and closed-window patrol."""
    beh = behavior(False)
    beh["label"] = "Cycler, human-route alliance-zone priority + 8-FUEL batch"
    beh["behaviors"] = [m for m in beh["behaviors"] if m["module"] not in ("ferry_stock", "defend_zone")]
    for m in beh["behaviors"]:
        if m["module"] == "score_target":
            m["params"]["min_batch"] = 8
        elif m["module"] == "collect_stock":
            m["params"]["fill_target"] = 50
    areas = beh.get("stock_selector", {}).get("areas", {})
    for key in ("zone.alliance-zone blue 1", "zone.alliance-zone red 1",
                "zone.outpost-area blue 1", "zone.outpost-area red 1",
                "zone.corral blue 1", "zone.corral red 1",
                "zone.chute blue 1", "zone.chute red 1"):
        if key in areas:
            areas[key]["priority"] = 2.8
    if "zone.neutral-zone none 1" in areas:
        areas["zone.neutral-zone none 1"]["priority"] = 2.0
        areas["zone.neutral-zone none 1"]["max_route_m"] = 28.0
    return beh


def behavior_ferry_feeder():
    """Dedicated ferry feeder: collects neutral/field stock and ferries batches back to alliance zone without starving score_target."""
    beh = json.loads((SEED / "behaviors" / "ferry-feeder.json").read_text(encoding="utf-8"))
    beh["label"] = "Dedicated Ferry Feeder (project)"
    beh["behaviors"] = [
        {
            "module": "ferry_stock",
            "priority": 3.0,
            "params": {
                "min_batch": 8,
                "only_when_window_closed": False,
            },
        },
        {
            "module": "collect_stock",
            "priority": 2.0,
            "params": {
                "fill_target": 17,
            },
        },
    ]
    return beh


def behavior_kit_cycler():
    """Kit cycler with low-priority endgame defense fallback when final-seconds stock fails score_clock."""
    beh = json.loads((SEED / "behaviors" / "kit-cycler.json").read_text(encoding="utf-8"))
    beh["label"] = "Kit Cycler (No Climber, endgame defense fallback)"
    for m in beh.get("behaviors", []):
        if m["module"] == "defend_zone":
            m["priority"] = 0.8
            m["when"] = {"phases": ["DRIVER_OPERATED"]}
    return beh


def write(path, doc):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(doc, indent=2) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    for make in (trench_turret, bump_hopper, trench_drum, bump_hopper_l2, trench_climber_l3, outpost_banker):
        bot, cap = make()
        write(CONCEPTS / f"{bot['id']}.json", bot)
        print("wrote", bot["id"], cap)
    write(BEHAVIORS / "cycler-full.json", behavior(False))
    write(BEHAVIORS / "cycler-full-climb.json", behavior(True))
    write(BEHAVIORS / "cycler-l1-climb.json", behavior_l1_climb())
    write(BEHAVIORS / "cycler-l2-climb.json", behavior_l2_climb())
    write(BEHAVIORS / "cycler-l3-climb.json", behavior_l3_climb())
    write(BEHAVIORS / "cycler-auto-l1-teleop-l3.json", behavior_auto_l1_teleop_l3(15.0))
    write(BEHAVIORS / "partner-auto-l1-early-l3.json", behavior_auto_l1_teleop_l3(30.0, include_defend=False, commitment_s=0.75))
    write(BEHAVIORS / "banker-corral.json", behavior_banker_corral())
    write(BEHAVIORS / "cycler-human-route.json", behavior_human_route())
    write(BEHAVIORS / "ferry-feeder.json", behavior_ferry_feeder())
    write(BEHAVIORS / "kit-cycler.json", behavior_kit_cycler())
    plain = json.loads((SEED / "behaviors" / "independent-cycler.json").read_text(encoding="utf-8"))
    plain["label"] = "Independent Cycler without its seeded climb"
    plain["behaviors"] = [m for m in plain["behaviors"] if m["module"] != "endgame_climb"]
    write(BEHAVIORS / "cycler-no-climb.json", plain)  # role study: the seeded cycler with and without a climb
