"""Run a list of concept-rehearsal matches in parallel and keep one compact row per match.

Agent FRC 0.169.0 has no parallel runner for matched one-change comparisons outside
`concept:study` (meta:discover plays alliance pairs serially), so this project script calls
the plugin's own `concept-rehearsal.mjs match` once per job and reads its JSON.

    python scripts/run_matches.py --jobs <jobs.json> --out <results.json> [--workers 6]

jobs.json: {"plugin": "<plugin root>", "scenario": "kickoff/field/scenario.json",
            "jobs": [{"id": "...", "args": ["--swap-behavior", "B1=...", "--seed", "2"], "tags": {...}}]}

The plugin root comes from the jobs file or the AGENT_FRC_PLUGIN environment variable. The
runtime comes from FRC_GAME_RUNTIME, and the kernel shim from PYTHONPATH, as in the README.
Rows keep paid points, credit counts, per-robot captures, shots, climbs, violations and
time diagnostics. Frames are dropped. A finished job is not rerun unless --force is given.
"""
from __future__ import annotations

import argparse
import concurrent.futures as cf
import json
import os
import subprocess
import tempfile
import time
from pathlib import Path


def _row(job: dict, data: dict, seconds: float) -> dict:
    s = data["summary"]
    reading = data["nativeOutcome"]["readings"][0]
    score = reading["score"]
    al = score["alliances"]
    rp = {k: al[k]["ranking_points"]["si"] for k in al}
    lines = {k: {ln["row"]: ln["amount"]["si"] for ln in al[k]["lines"]} for k in al}
    diag = {r: {k: v for k, v in d.items() if k in (
        "travelEmptyPct", "travelLoadedPct", "acquirePct", "deliverPct", "windowWaitPct", "endgamePct",
        "trafficEscapes", "corridorBlocks", "launchZoneRefusals", "noSolutions", "bottleneckHint")}
        for r, d in s.get("timeDiagnostics", {}).items()}
    return {
        "id": job["id"], "tags": job.get("tags", {}), "args": job.get("args", []),
        "blue": s["blueMatchPoints"], "red": s["redMatchPoints"],
        "margin": s["blueMatchPoints"] - s["redMatchPoints"],
        "rankingPoints": rp, "lines": lines, "complete": score.get("complete"),
        "creditCounts": s.get("creditCounts"), "captured": s.get("capturedCounts"),
        "shots": s.get("shotCounts"), "latchedAtS": s.get("latchedAtS"),
        "violations": [{k: v.get(k) for k in ("rule", "robot", "t")} for v in data.get("liveViolations", [])],
        "timeDiagnostics": diag, "kernelRevisionNote": "kernel 8bd82df + credit-lead shim",
        "wallS": round(seconds, 1),
    }


def run_one(job: dict, plugin: str, scenario: str, keep_dir: Path | None) -> dict:
    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp) / "m.json"
        cmd = ["node", str(Path(plugin) / "scripts" / "concept-rehearsal.mjs"), "match", "--scenario", scenario,
               "--mode", "kinematic", "--json-out", str(out), *job.get("args", [])]
        t0 = time.time()
        res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
        dt = time.time() - t0
        if res.returncode != 0 or not out.exists():
            return {"id": job["id"], "tags": job.get("tags", {}), "error": (res.stderr or res.stdout)[-800:], "wallS": round(dt, 1)}
        data = json.loads(out.read_text(encoding="utf-8"))
        if keep_dir is not None:
            keep_dir.mkdir(parents=True, exist_ok=True)
            (keep_dir / f"{job['id']}.json").write_text(out.read_text(encoding="utf-8"), encoding="utf-8")
        return _row(job, data, dt)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--jobs", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--keep", help="directory for full match JSON (ignored, large)")
    ap.add_argument("--force", action="store_true")
    a = ap.parse_args()
    spec = json.loads(Path(a.jobs).read_text(encoding="utf-8"))
    plugin = spec.get("plugin") or os.environ.get("AGENT_FRC_PLUGIN")
    if not plugin:
        raise SystemExit("set AGENT_FRC_PLUGIN or 'plugin' in the jobs file")
    out_path = Path(a.out)
    done = {}
    if out_path.exists() and not a.force:
        done = {r["id"]: r for r in json.loads(out_path.read_text(encoding="utf-8")).get("rows", []) if "error" not in r}
    todo = [j for j in spec["jobs"] if j["id"] not in done]
    print(f"{len(done)} done, {len(todo)} to run with {a.workers} workers", flush=True)
    t0 = time.time()
    rows = dict(done)
    with cf.ThreadPoolExecutor(max_workers=a.workers) as ex:
        futs = {ex.submit(run_one, j, plugin, spec["scenario"], Path(a.keep) if a.keep else None): j for j in todo}
        for i, f in enumerate(cf.as_completed(futs), 1):
            r = f.result()
            rows[r["id"]] = r
            msg = r.get("error", "").splitlines()[-1:] if "error" in r else f"{r['blue']:.0f}-{r['red']:.0f}"
            print(f"[{i}/{len(todo)}] {r['id']}: {msg} ({r['wallS']} s)", flush=True)
            out_path.parent.mkdir(parents=True, exist_ok=True)
            ordered = [rows[j["id"]] for j in spec["jobs"] if j["id"] in rows]
            out_path.write_bytes((json.dumps({"jobs": a.jobs, "rows": ordered}, indent=1) + "\n").encode("utf-8"))
    print(f"wall {time.time() - t0:.0f} s", flush=True)
    return 0 if all("error" not in r for r in rows.values()) else 1


if __name__ == "__main__":
    raise SystemExit(main())
