"""Write the 2026 concept-study files with sha256 pins (paths relative to kickoff/studies)."""
import hashlib, json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STUDIES = ROOT / "kickoff" / "studies"
KERNEL = "bb374cc43f2bc6d25daae05d3ebeaee505c95b23"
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


if __name__ == "__main__":
    for name in sys.argv[1:] or ["smoke"]:
        globals()[name]()
