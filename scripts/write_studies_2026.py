"""Write the 2026 concept-study files with sha256 pins (paths relative to kickoff/studies)."""
import hashlib, json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STUDIES = ROOT / "kickoff" / "studies"
KERNEL = "eed23396f1d93265c2d84e1319250f79601b695d"
SECONDS = 166


def pin(rel):
    return {"file": rel, "sha256": hashlib.sha256((STUDIES / rel).resolve().read_bytes()).hexdigest()}


def role(rid, concept, behavior, basis):
    return {"id": rid, "basis": basis, "concept": pin(concept), "behavior": pin(behavior)}


def study(sid, basis, roles, contexts, seeds, **extra):
    doc = {"schema": "agent-frc/concept-study@2", "side": "blue", "mode": "kinematic", "kernelRevision": KERNEL,
           "seconds": SECONDS, "id": sid, "basis": basis, "seeds": seeds, "roles": roles, "contexts": contexts,
           "conceptSweeps": {"defaults": False, "axes": {}}}
    doc.update(extra)
    STUDIES.mkdir(parents=True, exist_ok=True)
    (STUDIES / f"{sid}.json").write_text(json.dumps(doc, indent=2) + "\n", encoding="utf-8", newline="\n")
    print("wrote", sid)


REGIONAL = {"id": "regional", "scenario": "../field/scenario.json", "slot": "B1",
            "basis": "Full 2026 field: B2-B3 and RED are seeded median cyclers with the seeded independent-cycler behavior."}
SOLO = {"id": "solo", "scenario": "../field/solo-scenario.json", "slot": "B1",
        "basis": "Solo B1 capability evaluation on the full 2026 field with no partners or opponents."}


def smoke():
    cyc = "../seeded-cast/behaviors/independent-cycler.json"
    study("smoke", "Timing check: seeded median vs strong cycler, one context, one seed.",
          [role("median-cycler", "../seeded-cast/bots/median-cycler.json", cyc, "seeded reference"),
           role("strong-cycler", "../seeded-cast/bots/strong-cycler.json", cyc, "seeded strong cycler")],
          [REGIONAL], [1], referenceCandidate="median-cycler")


def roles():
    bot = "../seeded-cast/bots/median-cycler.json"
    beh = {"independent-cycler": "../seeded-cast/behaviors/independent-cycler.json",
           "cycler-no-climb": "../behaviors/cycler-no-climb.json",
           "ferry-feeder": "../behaviors/ferry-feeder.json",
           "corridor-warden": "../seeded-cast/behaviors/corridor-warden.json",
           "pin-defender": "../seeded-cast/behaviors/pin-defender.json",
           "source-denier": "../seeded-cast/behaviors/source-denier.json"}
    study("roles", "Matched role comparison: B1 is the seeded median cycler; only its behavior changes.",
          [role(k, bot, v, f"median cycler running {k}") for k, v in beh.items()],
          [REGIONAL], [1, 2], referenceCandidate="independent-cycler", strictQc=True)


CANDIDATES = [
    ("trench-drum", "../concepts/trench-drum.json", "../behaviors/cycler-full.json",
     "Low 0.50 m TRENCH-capable drum scorer, 50 FUEL at ~12.5 FUEL/s, fixed hood, no turret, no climb."),
    ("trench-climber-l3", "../concepts/trench-climber-l3.json", "../behaviors/cycler-auto-l1-teleop-l3.json",
     "Low 0.50 m TRENCH-capable 35-FUEL scorer (0.60 m narrow frame) with R107 3-stage telescoping climber (AUTO L1 + TELEOP L3)."),
    ("bump-hopper-l2", "../concepts/bump-hopper-l2.json", "../behaviors/cycler-l2-climb.json",
     "Tall 0.70 m BUMP-only 70-FUEL hopper, 0.12 s/FUEL adjustable hood, R107 2-stage TELEOP L2 climb (20 pts)."),
    ("trench-turret", "../concepts/trench-turret.json", "../behaviors/cycler-full.json",
     "Low 0.50 m TRENCH-capable 35-FUEL full turret (+/-180 deg) firing while moving (<= 3.0 m/s), no climb."),
    ("outpost-banker", "../concepts/outpost-banker.json", "../behaviors/cycler-full.json",
     "Fast 4.9 m/s TRENCH-capable 45-FUEL cycler with trimmed turret (0.10 s/FUEL) and front CORRAL banking port."),
]
REFERENCE = ("median-reference", "../seeded-cast/bots/median-cycler.json",
             "../behaviors/cycler-full-climb.json",
             "Reference: seeded median cycler (17 FUEL, turret, L1 climb) with cycler-full-climb behavior (alliance-zone priority 2.5).")
STRONG = {"id": "strong-opponents", "scenario": "../field/scenario.json", "slot": "B1",
          "ecosystem": pin("../contexts/strong-red.json"),
          "basis": "Same field and partners; RED is three seeded strong cyclers with elite drivers."}


def _roles(extra=()):
    return [role(*c) for c in CANDIDATES] + [role(*e) for e in extra] + [role(*REFERENCE)]


def ranking():
    study("ranking", "Rank the five discovered 2026 candidates against the median reference in two matched contexts over six seeds. "
          "Every robot runs its verified solo-scoring configuration.",
          _roles(), [REGIONAL, STRONG], [1, 2, 3, 4, 5, 6], referenceCandidate="median-reference",
          soloFoundation=["../results/solo-scoring.json"], requireSoloFoundation=True, strictQc=True)


def break_even():
    acc = "/outputs/0/successFraction/value"
    cap = "/storage/capacity/fuel/value"
    rate = "/outputs/0/secondsPerPiece/value"
    study("break-even", "Break-even points: each sweep moves one premise of one candidate, others at base. "
          "Regional context, seeds 1-2.", _roles(), [REGIONAL], [1, 2], referenceCandidate="median-reference",
          strictQc=True,
          conceptSweeps={"defaults": False, "axes": {
              "trench-drum": [{"pointer": rate, "values": [0.08, 0.16, 0.25]},
                              {"pointer": cap, "values": [35, 50, 65]}],
              "trench-climber-l3": [{"pointer": acc, "values": [0.75, 0.85, 0.9]},
                                    {"pointer": cap, "values": [25, 35, 50]}],
              "bump-hopper-l2": [{"pointer": cap, "values": [40, 55, 70]},
                                 {"pointer": acc, "values": [0.75, 0.85, 0.9]}],
              "trench-turret": [{"pointer": acc, "values": [0.7, 0.8, 0.88]},
                                {"pointer": cap, "values": [25, 35, 50]}],
              "outpost-banker": [{"pointer": rate, "values": [0.1, 0.16, 0.24]},
                                 {"pointer": cap, "values": [30, 45, 60]}]}})


def bump_speed():
    study("bump-speed", "BUMP crossing premise: speed factor on every BUMP edge, base candidates only.",
          _roles(), [REGIONAL], [1, 2], referenceCandidate="median-reference", strictQc=True,
          scenarioSweeps=[{"id": "bump-speed", "kind": "corridorSpeedFactor", "target": "bump", "base": 0.6,
                           "values": [0.4, 0.6, 1.0],
                           "basis": "0.6 is the scenario premise, 0.4 a slow loaded crossing, 1.0 no penalty."}])


def partners():
    sets = []
    # "mid" (two median cyclers, veteran) is the base regional context itself, so it is not repeated.
    for pid, label in (("weak", "two kit workhorses, rookie drivers"),
                       ("strong", "two strong cyclers, elite")):
        sets.append({"id": pid, "basis": f"BLUE B2-B3: {label} (seeded partners/{pid}.json); RED unchanged.",
                     "ecosystem": pin(f"../seeded-cast/partners/{pid}.json")})
    sets.append({"id": "mixed", "basis": "BLUE B2-B3: one strong elite + one kit rookie (project kit-cycler.json with endgame defense fallback); RED unchanged.",
                 "ecosystem": pin("../contexts/partner-mixed.json")})
    sets.append({"id": "ferry", "basis": "BLUE B2-B3: one dedicated ferry feeder (project ferry-feeder.json) + one median cycler; RED unchanged.",
                 "ecosystem": pin("../contexts/partner-ferry.json")})
    study("partners", "Partner versatility: each candidate and the reference with four partner pairs plus the base (median) pair, "
          "seeds 1-2.", _roles(), [REGIONAL], [1, 2], referenceCandidate="median-reference", partnerSets=sets, strictQc=True)


def solo_scoring():
    study("solo-scoring", "3D MuJoCo solo-robot scoring capability study (B1 only, no partners or opponents, seeds 1-3). "
          "Isolates transit, acquisition, closed-window fallback, ballistic aiming, delivery, and climb.",
          _roles(), [SOLO], [1, 2, 3], referenceCandidate="median-reference", mode="physics3d", solo=True, strictQc=True)


def tower_climb_levels():
    climb_roles = [
        role("bump-hopper-climb", "../concepts/bump-hopper.json", "../behaviors/cycler-l1-climb.json",
             "Bump Hopper executing TELEOP LEVEL 1 climb (award.tower-level-1-teleop, 10 pts)."),
        role("bump-hopper-l2", "../concepts/bump-hopper-l2.json", "../behaviors/cycler-l2-climb.json",
             "Bump Hopper L2 executing R107-compliant staged 2-rung TELEOP LEVEL 2 climb (award.tower-level-2, 20 pts)."),
        role("trench-climber-l3-teleop", "../concepts/trench-climber-l3.json", "../behaviors/cycler-l3-climb.json",
             "Trench Climber L3 executing R107-compliant staged 3-rung TELEOP LEVEL 3 climb (award.tower-level-3, 30 pts)."),
        role("trench-climber-l3-auto-and-l3", "../concepts/trench-climber-l3.json", "../behaviors/cycler-auto-l1-teleop-l3.json",
             "Trench Climber L3 executing AUTO LEVEL 1 (15 pts), unlatching at TELEOP, and staged LEVEL 3 climb (30 pts) = 45 solo TOWER pts."),
    ]
    ctxs = [
        {"id": "solo", "scenario": "../field/scenario-tower-solo.json", "slot": "B1",
         "basis": "Solo B1 climb capability evaluation isolating AUTO L1, TELEOP L1/L2/L3 staged climbs."},
        {"id": "alliance-traversal", "scenario": "../field/scenario-traversal.json", "slot": "B1",
         "basis": "Full 6-bot alliance match with B2 (Auto L1 + Teleop L3) reaching >= 50 TOWER pts for award.traversal-rp."},
    ]
    study("tower-climb-levels",
          "3D MuJoCo study of all 2026 TOWER climb levels (L1 Auto, L1 Teleop, L2, L3) and TRAVERSAL RP (>= 50 TOWER pts).",
          climb_roles, ctxs, [1, 2], referenceCandidate="bump-hopper-climb",
          mode="physics3d", strictQc=True, packAllContexts=True)


def human_routes():
    route_roles = [
        role("outpost-banker-corral", "../concepts/outpost-banker.json", "../behaviors/banker-corral.json",
             "Fast TRENCH collector/banker pushing FUEL into thing.corral during closed HUB windows (route.robot-to-corral) and scoring when open."),
        role("trench-drum-cycler", "../concepts/trench-drum.json", "../behaviors/cycler-human-route.json",
             "Fast 50-FUEL TRENCH cycler receiving human-fed FUEL across CHUTE and over-wall routes (8-FUEL human-route batch)."),
    ]
    ctxs = [
        {"id": "chute-feed", "scenario": "../field/scenario-route-chute-feed.json", "slot": "B1",
         "basis": "G425-A elevated CHUTE feed (route.g425-a-chute -> thing.chute-opening)."},
        {"id": "corral-floor-feed", "scenario": "../field/scenario-route-corral-floor-feed.json", "slot": "B1",
         "basis": "Two-way CORRAL banking (route.robot-to-corral) feeding G425-B bottom-opening drops (route.g425-b-bottom-opening)."},
        {"id": "wall-throw-field", "scenario": "../field/scenario-route-wall-throw-field.json", "slot": "B1",
         "basis": "G425-C over-alliance-wall human throws to the field (route.g425-c-over-alliance-wall)."},
        {"id": "wall-throw-hub", "scenario": "../field/scenario-route-wall-throw-hub.json", "slot": "B1",
         "basis": "G425-C direct human throws over the alliance wall into thing.hub-opening."},
    ]
    study("human-routes",
          "3D MuJoCo study of all 2026 OUTPOST/CORRAL human delivery routes (G425-A, G425-B, G425-C field & HUB, robot-to-corral).",
          route_roles, ctxs, [1, 2], referenceCandidate="outpost-banker-corral",
          mode="physics3d", strictQc=True, packAllContexts=True)


def scoring_windows_rp():
    win_roles = [
        role("trench-turret", "../concepts/trench-turret.json", "../behaviors/cycler-full.json",
             "Low turret scorer (35 FUEL, fires while moving) cycling across all active HUB shift windows."),
        role("outpost-banker", "../concepts/outpost-banker.json", "../behaviors/banker-corral.json",
             "Fast TRENCH-capable 45-FUEL cycler/banker with trimmed turret banking in CORRAL when HUB closed and scoring when active."),
    ]
    ctxs = [
        {"id": "auto-leader", "scenario": "../field/scenario-auto-leader.json", "slot": "B1",
         "basis": "BLUE wins Auto -> active in SHIFTs 2 & 4 (award.fuel-teleop-auto-leader) and reaches >= 360 FUEL (award.supercharged-rp)."},
        {"id": "not-auto-leader", "scenario": "../field/scenario-not-auto-leader.json", "slot": "B1",
         "basis": "RED wins Auto -> BLUE active in SHIFTs 1 & 3 (award.fuel-teleop-not-auto-leader) and earns award.energized-rp."},
    ]
    study("scoring-windows-rp",
          "3D MuJoCo study of all 2026 FUEL shift awards (Auto, both-active, auto-leader, not-auto-leader) and ENERGIZED/SUPERCHARGED RP thresholds.",
          win_roles, ctxs, [1, 2], referenceCandidate="trench-turret",
          mode="physics3d", strictQc=True, packAllContexts=True)


if __name__ == "__main__":
    for name in sys.argv[1:] or ["smoke"]:
        globals()[name]()
