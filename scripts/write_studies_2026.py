"""Write the 2026 concept studies (agent-frc/concept-study@2) with fresh sha256 pins.

Rerun after any concept, behavior, scenario or ecosystem edit: the pins must match the bytes
on disk or concept:study refuses the study.

    python scripts/write_studies_2026.py
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STUDIES = ROOT / "kickoff" / "studies"
KERNEL = "8bd82dfef428e8c203dbe37a765f139448c4a141"


def pin(rel_from_studies: str) -> dict:
    data = (STUDIES / rel_from_studies).resolve().read_bytes()
    return {"file": rel_from_studies, "sha256": hashlib.sha256(data).hexdigest()}


BEHAVIOR = "../behaviors/hopper-cycler.json"
NO_CLIMB = {"trench-drum", "trench-turret"}  # no climber: the kernel rejects a behavior with endgame_climb for it
ROLES = {
    "trench-drum": ("../concepts/trench-drum.json", "Low fixed-drum scorer (v2, 68 deg hood): TRENCH access, 40 FUEL, about 10 FUEL/s, no climb."),
    "bump-hopper": ("../concepts/bump-hopper.json", "Tall 60-FUEL hopper: BUMPS only, adjustable hood, LEVEL 1 climb."),
    "trench-turret": ("../concepts/trench-turret.json", "Low turret (v2): TRENCH access, 40 FUEL, fires while moving, no climb."),
    "median-reference": ("../seeded-cast/bots/median-cycler.json",
                         "Reference: the seeded median regional cycler (18 FUEL, 0.549 m, no TRENCH) with the same behavior."),
}


def roles(ids):
    return [{"id": i, "basis": ROLES[i][1], "concept": pin(ROLES[i][0]),
             "behavior": pin("../behaviors/hopper-cycler-no-climb.json" if i in NO_CLIMB else BEHAVIOR)} for i in ids]


REGIONAL = {"id": "regional", "scenario": "../field/scenario.json", "slot": "B1",
            "basis": "Full 2026 field: B2-B3 and RED are median cyclers running the hopper-cycler behavior (veteran drivers)."}


def write(name: str, doc: dict) -> None:
    STUDIES.mkdir(parents=True, exist_ok=True)
    (STUDIES / name).write_bytes((json.dumps(doc, indent=2) + "\n").encode("utf-8"))
    print(name)


def main() -> None:
    strong_red = {"schema": "agent-frc/concept-ecosystem@1", "id": "strong-red",
                  "name": "Strong opponents", "basis": "RED is three strong cyclers (18 FUEL, 5.1 m/s, elite drivers) with the hopper-cycler behavior; BLUE partners unchanged.",
                  "slots": {f"R{k}": {"bot": "../seeded-cast/bots/strong-cycler.json", "behavior": "../behaviors/hopper-cycler.json", "driver": "elite"} for k in (1, 2, 3)}}
    (ROOT / "kickoff" / "contexts").mkdir(parents=True, exist_ok=True)
    (ROOT / "kickoff" / "contexts" / "strong-red.json").write_bytes((json.dumps(strong_red, indent=2) + "\n").encode("utf-8"))

    # 167 s: on Agent FRC 0.169.0 the trace otherwise stops at the 163 s match end, before the 166 s TOWER
    # assessment deadline, so every LEVEL 1 climb stays undecided and pays nothing.
    common = {"schema": "agent-frc/concept-study@2", "side": "blue", "mode": "kinematic", "kernelRevision": KERNEL, "seconds": 167}

    write("ranking.json", {**common, "id": "rebuilt-2026-ranking",
        "basis": "Rank the three candidates and the reference in two matched contexts over three seeds. No sweeps.",
        "seeds": [1, 2, 3], "roles": roles(list(ROLES)),
        "contexts": [REGIONAL, {"id": "strong-opponents", "scenario": "../field/scenario.json", "slot": "B1",
                                "ecosystem": pin("../contexts/strong-red.json"),
                                "basis": "Same field and partners; RED is three strong cyclers with elite drivers."}],
        "conceptSweeps": {"defaults": False, "axes": {}}})

    write("break-even.json", {**common, "id": "rebuilt-2026-break-even",
        "basis": "Find where each candidate stops being competitive on the premises it depends on most, plus the cost of a BUMP crossing.",
        "seeds": [1, 2], "roles": roles(["trench-drum", "bump-hopper", "trench-turret"]), "contexts": [REGIONAL],
        "conceptSweeps": {"defaults": False, "axes": {
            "trench-drum": [{"pointer": "/outputs/0/successFraction/value", "values": [0.6, 0.75, 0.9]},
                            {"pointer": "/outputs/0/secondsPerPiece/value", "values": [0.1, 0.2, 0.35]}],
            "bump-hopper": [{"pointer": "/outputs/0/successFraction/value", "values": [0.6, 0.75, 0.9]},
                            {"pointer": "/storage/capacity/fuel/value", "values": [30, 45, 60]}],
            "trench-turret": [{"pointer": "/outputs/0/successFraction/value", "values": [0.6, 0.75, 0.88]},
                              {"pointer": "/outputs/0/ranged/firesWhileMoving/successFraction/value", "values": [0.4, 0.6, 0.8]}]}},
    })

    write("bump-speed.json", {**common, "id": "rebuilt-2026-bump-speed",
        "basis": "How much a slow loaded BUMP crossing costs each candidate. Base candidates only, so the sweep does not multiply concept variants.",
        "seeds": [1, 2], "roles": roles(["trench-drum", "bump-hopper", "trench-turret"]), "contexts": [REGIONAL],
        "conceptSweeps": {"defaults": False, "axes": {}},
        "scenarioSweeps": [{"id": "bump-speed", "kind": "corridorSpeedFactor", "target": "bump", "base": 0.6,
                            "values": [0.3, 0.6, 1.0],
                            "basis": "Speed factor on every BUMP edge: 0.6 is the scenario premise, 0.3 a slow loaded crossing, 1.0 no penalty."}]})

    partner_sets = [{"id": sid, "basis": f"BLUE partners: {sid} (kickoff/partners/{sid}.json); RED fixed.",
                     **({"sameAsFocal": True} if sid == "same-role" else {"ecosystem": pin(f"../partners/{sid}.json")})}
                    for sid in ("weak", "mid", "strong", "mixed", "same-role", "dead")]
    write("partners.json", {**common, "id": "rebuilt-2026-partners",
        "basis": "How each candidate's margin depends on its partners, relative to the median reference, with opponents held fixed.",
        "seeds": [1, 2], "roles": roles(list(ROLES)), "contexts": [REGIONAL],
        "conceptSweeps": {"defaults": False, "axes": {}},
        "partnerSets": partner_sets, "referenceCandidate": "median-reference"})


if __name__ == "__main__":
    main()
