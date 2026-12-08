"""Write the 2026 concept-study files with sha256 pins (paths relative to kickoff/studies)."""
import hashlib, json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STUDIES = ROOT / "kickoff" / "studies"
KERNEL = "bd608d1046a208a0a5c50d6d10b6d6a8c8f57f1e"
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
           "ferry-feeder": "../seeded-cast/behaviors/ferry-feeder.json",
           "corridor-warden": "../seeded-cast/behaviors/corridor-warden.json",
           "pin-defender": "../seeded-cast/behaviors/pin-defender.json",
           "source-denier": "../seeded-cast/behaviors/source-denier.json"}
    study("roles", "Matched role comparison: B1 is the seeded median cycler; only its behavior changes.",
          [role(k, bot, v, f"median cycler running {k}") for k, v in beh.items()],
          [REGIONAL], [1, 2], referenceCandidate="independent-cycler")


CANDIDATES = [
    ("trench-turret", "../concepts/trench-turret.json", "../behaviors/cycler-full.json",
     "Low turret, 35 FUEL, TRENCH and BUMP, fires while moving, no climb."),
    ("bump-hopper", "../concepts/bump-hopper.json", "../behaviors/cycler-full.json",
     "Tall 70-FUEL hopper, BUMPS only, adjustable hood; carries a LEVEL 1 climber but does not climb by default."),
    ("trench-drum", "../concepts/trench-drum.json", "../behaviors/cycler-full.json",
     "Low drum v2, 50 FUEL at about 12 FUEL/s, fixed hood, no turret, no climb."),
]
REFERENCE = ("median-reference", "../seeded-cast/bots/median-cycler.json",
             "../seeded-cast/behaviors/independent-cycler.json",
             "Reference: seeded median cycler (17 FUEL, turret) with the seeded independent-cycler behavior.")
STRONG = {"id": "strong-opponents", "scenario": "../field/scenario.json", "slot": "B1",
          "ecosystem": pin("../contexts/strong-red.json"),
          "basis": "Same field and partners; RED is three seeded strong cyclers with elite drivers."}


def _roles(extra=()):
    return [role(*c) for c in CANDIDATES] + [role(*e) for e in extra] + [role(*REFERENCE)]


def ranking():
    extra = [("bump-hopper-climb", "../concepts/bump-hopper.json", "../behaviors/cycler-full-climb.json",
              "The bump-hopper attempting its LEVEL 1 climb from 14 s out: measures what the climb is worth."),
             ("trench-drum-v1", "../concepts/trench-drum-v1.json", "../behaviors/cycler-full.json",
              "The first drum (25 FUEL), kept to show what v2's larger hopper bought.")]
    study("ranking", "Rank the three candidates against the reference in two matched contexts over three seeds. "
          "Every robot fills to capacity before scoring. The climbing hopper and drum v1 are iteration evidence.",
          _roles(extra), [REGIONAL, STRONG], [1, 2, 3], referenceCandidate="median-reference")


def break_even():
    acc = "/outputs/0/successFraction/value"
    cap = "/storage/capacity/fuel/value"
    study("break-even", "Break-even points: each sweep moves one premise of one candidate, others at base. "
          "Every robot fills to capacity before scoring, so a capacity sweep changes how much it carries. "
          "Regional context, seeds 1-2.", _roles(), [REGIONAL], [1, 2], referenceCandidate="median-reference",
          conceptSweeps={"defaults": False, "axes": {
              "trench-turret": [{"pointer": acc, "values": [0.7, 0.8, 0.88]},
                                {"pointer": cap, "values": [25, 35, 50]}],
              "bump-hopper": [{"pointer": cap, "values": [40, 55, 70]},
                              {"pointer": acc, "values": [0.75, 0.9]}],
              "trench-drum": [{"pointer": "/outputs/0/secondsPerPiece/value", "values": [0.08, 0.15, 0.25]},
                              {"pointer": cap, "values": [35, 50, 65]}]}})


def bump_speed():
    study("bump-speed", "BUMP crossing premise: speed factor on every BUMP edge, base candidates only.",
          _roles(), [REGIONAL], [1, 2], referenceCandidate="median-reference",
          scenarioSweeps=[{"id": "bump-speed", "kind": "corridorSpeedFactor", "target": "bump", "base": 0.6,
                           "values": [0.3, 0.6, 1.0],
                           "basis": "0.6 is the scenario premise, 0.3 a slow loaded crossing, 1.0 no penalty."}])


def partners():
    sets = []
    # "mid" (two median cyclers, veteran) is the base regional context itself, so it is not repeated.
    for pid, label in (("weak", "two kit workhorses, rookie drivers"),
                       ("mixed", "one strong elite + one kit rookie"), ("strong", "two strong cyclers, elite"),
                       ("ferry", "a median ferry feeder + a median cycler")):
        sets.append({"id": pid, "basis": f"BLUE B2-B3: {label} (seeded partners/{pid}.json); RED unchanged.",
                     "ecosystem": pin(f"../seeded-cast/partners/{pid}.json")})
    study("partners", "Partner versatility: each candidate and the reference with four seeded partner pairs plus the base (median) pair, "
          "seeds 1-2.", _roles(), [REGIONAL], [1, 2], referenceCandidate="median-reference", partnerSets=sets)


if __name__ == "__main__":
    for name in sys.argv[1:] or ["smoke"]:
        globals()[name]()
