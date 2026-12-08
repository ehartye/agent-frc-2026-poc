"""Agent-side evidence runner: plays concept candidates through concept-rehearsal.mjs and keeps compact summaries.

usage: python run_matrix.py PROJECT_ROOT PLUGIN_ROOT OUT_JSON [--sweeps] [--workers N]
"""
import concurrent.futures as cf
import hashlib
import json
import os
import subprocess
import sys
import time
from pathlib import Path

root, plugin, out = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
sweeps = "--sweeps" in sys.argv
workers = int(sys.argv[sys.argv.index("--workers") + 1]) if "--workers" in sys.argv else 6
art = root / "artifacts" / "matrix"
art.mkdir(parents=True, exist_ok=True)

ROLES = {
    "reference-cycler": ("kickoff/cast/bots/regional-cycler.json", "kickoff/cast/behaviors/hub-cycler.json"),
    "trench-drum": ("kickoff/concepts/trench-drum.json", "kickoff/concepts/behaviors/cycler-no-climb.json"),
    "turret-trench": ("kickoff/concepts/turret-trench.json", "kickoff/concepts/behaviors/cycler-climb.json"),
    "bump-hauler": ("kickoff/concepts/bump-hauler.json", "kickoff/concepts/behaviors/cycler-no-climb.json"),
}
CONTEXTS = {"regional-peers": "kickoff/scenario.json", "strong-defended": "kickoff/scenario-strong-defended.json", "slow-bumps": "kickoff/scenario-slow-bumps.json"}

jobs = []
final = "--final" in sys.argv
if "--v3" in sys.argv:
    for role in ("trench-drum", "turret-trench"):
        for ctx in CONTEXTS:
            for seed in range(1, 7):
                jobs.append({"role": role, "context": ctx, "seed": seed, "set": None})
    for seed in range(1, 7):
        jobs.append({"role": "bump-hauler", "context": "slow-bumps", "seed": seed, "set": None})
    final = False
if "--turret-check" in sys.argv:
    ROLES["turret-trench/0.88-no-climb"] = ("kickoff/concepts/turret-trench.json", "kickoff/concepts/behaviors/cycler-no-climb.json")
    for ctx in CONTEXTS:
        for seed in range(1, 7):
            jobs.append({"role": "turret-trench/0.88-no-climb", "context": ctx, "seed": seed, "set": "outputs.0.successFraction.value=0.88"})
    final = False
climb = "--climb-contrast" in sys.argv
if final:
    ROLES["role-ferry"] = ("kickoff/cast/bots/regional-cycler.json", "kickoff/cast/behaviors/ferry-feeder.json")
    ROLES["role-defender"] = ("kickoff/cast/bots/regional-cycler.json", "kickoff/cast/behaviors/corridor-warden.json")
    plan = {"bump-hauler": range(1, 7), "role-ferry": range(1, 7), "role-defender": range(1, 7),
            "trench-drum": range(4, 7), "turret-trench": range(4, 7), "reference-cycler": range(4, 7)}
    for role, seeds in plan.items():
        for ctx in CONTEXTS:
            for seed in seeds:
                jobs.append({"role": role, "context": ctx, "seed": seed, "set": None})
elif climb and not jobs:
    ROLES["turret-trench/no-climb"] = ("kickoff/concepts/turret-trench.json", "kickoff/concepts/behaviors/cycler-no-climb.json")
    ROLES["bump-hauler/no-climb"] = ("kickoff/concepts/bump-hauler.json", "kickoff/concepts/behaviors/cycler-no-climb.json")
    for role in ("turret-trench/no-climb", "bump-hauler/no-climb"):
        for ctx in CONTEXTS:
            for seed in (1, 2, 3):
                jobs.append({"role": role, "context": ctx, "seed": seed, "set": None})
elif not sweeps and not jobs:
    for role in ROLES:
        for ctx in CONTEXTS:
            for seed in (1, 2, 3):
                jobs.append({"role": role, "context": ctx, "seed": seed, "set": None})
elif sweeps:
    AXES = {
        "storage.capacity.fuel.value": (0.6, 1.4),
        "outputs.0.secondsPerPiece.value": (0.5, 2.0),
        "outputs.0.successFraction.value": (-0.15, 0.08),
        "drive.topSpeed.value": (0.8, 1.15),
        "inputs.0.secondsPerPiece.value": (0.5, 2.0),
    }
    for role in ("trench-drum", "turret-trench", "bump-hauler"):
        doc = json.loads((root / ROLES[role][0]).read_text(encoding="utf-8"))
        for path, (lo, hi) in AXES.items():
            node = doc
            for k in path.split("."):
                node = node[int(k)] if k.isdigit() else node[k]
            base = node
            if path.endswith("successFraction.value"):
                vals = [round(min(1.0, base + lo), 3), round(min(1.0, base + hi), 3)]
            elif "capacity" in path:
                vals = [min(50, max(1, round(base * lo))), min(50, max(1, round(base * hi)))]
            else:
                vals = [round(base * lo, 4), round(base * hi, 4)]
            for v in vals:
                if v != base:
                    jobs.append({"role": role, "context": "regional-peers", "seed": 1, "set": f"{path}={v}", "base": base})


def g407(frames, ai):
    pos = {round(f["t"], 1): f["robotPoses"]["B1"][:2] for f in frames}
    zones = {"alliance-zone": 0, "outside": 0}
    for a in ai:
        b = a["robots"].get("B1")
        if b and b["action"] == "deliver":
            x = pos.get(round(a["t"], 1), (None,))[0]
            if x is not None:
                zones["alliance-zone" if x >= 4.2418 else "outside"] += 1
    return zones


def run(job):
    bot, beh = ROLES[job["role"]]
    tag = f"{job['role'].replace('/', '-')}_{job['context']}_s{job['seed']}" + (("_" + job["set"].replace(".", "-").replace("=", "_")) if job["set"] else "")
    jout = art / f"{tag}.json"
    cmd = ["node", str(plugin / "scripts" / "concept-rehearsal.mjs"), "match", "--scenario", CONTEXTS[job["context"]],
           "--seed", str(job["seed"]), "--swap-bot", f"B1={bot}", "--swap-behavior", f"B1={beh}", "--json-out", str(jout)]
    if job["set"]:
        cmd += ["--set", f"B1:{job['set']}"]
    t0 = time.time()
    res = subprocess.run(cmd, cwd=root, capture_output=True, text=True)
    if res.returncode != 0 or not jout.exists():
        return {**job, "error": (res.stderr or res.stdout)[-600:]}
    r = json.loads(jout.read_text(encoding="utf-8"))
    s = r["summary"]
    rd = r["nativeOutcome"]["readings"][0]
    td = (s.get("timeDiagnostics") or {}).get("B1", {})
    row = {**job, "elapsedS": round(time.time() - t0, 1),
           "blue": s["blueMatchPoints"], "red": s["redMatchPoints"], "margin": s["blueMatchPoints"] - s["redMatchPoints"],
           "scoreComplete": rd["score"]["complete"], "undecided": len(rd.get("undecided") or []),
           "violations": s["violationCount"], "b1": {"captured": s["capturedCounts"]["B1"], "shots": s["shotCounts"]["B1"],
           "latchedAtS": s["latchedAtS"]["B1"], "deliverZones": g407(r["frames"], r["aiFrames"]),
           "time": {k: td.get(k) for k in ("travelEmptyS", "acquireS", "travelLoadedS", "windowWaitS", "deliverS", "endgameS", "avgSecPerDeliveredPiece", "bottleneckHint")}},
           "credits": s.get("creditCounts")}
    jout.unlink()  # frames are large; the summary row is the evidence kept
    return row


if "--only" in sys.argv:
    only = sys.argv[sys.argv.index("--only") + 1]
    jobs = [j for j in jobs if j["role"] == only]
env_ok = os.environ.get("PYTHON")
if not env_ok:
    sys.exit("set PYTHON to the prepared game runtime interpreter")
t0 = time.time()
with cf.ThreadPoolExecutor(max_workers=workers) as ex:
    rows = list(ex.map(run, jobs))
pins = {p: hashlib.sha256((root / p).read_bytes()).hexdigest() for pair in ROLES.values() for p in pair}
pins.update({p: hashlib.sha256((root / p).read_bytes()).hexdigest() for p in CONTEXTS.values()})
doc = {"schema": "agent-frc-2026-poc/concept-evidence@1", "kernelRevision": "dbf91e7e05d74f64ea184ec51bedd8c72eb46eae",
       "plugin": "agent-frc 0.165.0 concept-rehearsal.mjs match (kinematic)", "focal": "B1", "pins": pins,
       "wallClockS": round(time.time() - t0, 1), "rows": rows}
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(json.dumps(doc, indent=1) + "\n", encoding="utf-8")
print(json.dumps({"matches": len(rows), "errors": sum(1 for r in rows if "error" in r), "wallClockS": doc["wallClockS"]}))
