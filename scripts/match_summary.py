"""Print a compact summary of concept-rehearsal match --json-out files."""
import json, sys
from collections import Counter

def summ(path):
    d = json.load(open(path, encoding="utf-8"))
    s = d.get("summary", d)
    out = {"file": path}
    for k in ("durationS", "score", "scores", "finalScore", "rp", "rankingPoints"):
        if k in s: out[k] = s[k]
    for k in ("credits", "creditCounts"):
        if k in s: out[k] = s[k]
    v = s.get("violations") or d.get("violations") or []
    out["violations"] = Counter(f'{x.get("rule") or x.get("id")}:{x.get("robot") or x.get("robotId")}' for x in v) if isinstance(v, list) else v
    return out, sorted(s.keys())

if __name__ == "__main__":
    for p in sys.argv[1:]:
        o, keys = summ(p)
        print(json.dumps(o, default=str)[:1500]); print("keys:", keys[:60])
