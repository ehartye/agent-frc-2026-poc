"""Build the 2026 REBUILT Kickoff rehearsal inputs from the installed frc-design-kernel.

Run with the prepared game runtime's interpreter, from the project root:

    <runtime python> scripts/build_kickoff_2026.py

Writes, under kickoff/:
  game/      pinned copies of the kernel's 2026 snapshot and field geometry, with provenance.json
  field/     corridor-graph.json (routes, trench ceilings, bumps) and stock.json
  scenario.json  six-robot regional qualification match for concept-rehearsal / meta:discover

Every number this script invents is a project premise; each carries its basis in the output.
The field frame is the kernel's: metres, BLUE scores in the HUB at +x, RED at -x, the field is
point-symmetric through the origin.
"""

from __future__ import annotations

import hashlib
import json
import shutil
from pathlib import Path

import game_model_seasons
from game_model.geometry import read_geometry

ROOT = Path(__file__).resolve().parent.parent
KICKOFF = ROOT / "kickoff"
KERNEL_REVISION = "dbf91e7e05d74f64ea184ec51bedd8c72eb46eae"
SEASON_DIR = Path(game_model_seasons.__file__).parent / "2026"

FUEL_RADIUS_M = 0.075057  # dim.fuel-diameter 5.91 in nominal (manual 5.1, 5.10.1)
FUEL_MASS_KG = 0.215  # ASSUMPTION, unverified: kernel answers give FUEL mass as not_stated; check the manual before relying on it


def write_lf(path: Path, text: str) -> None:
    """Write UTF-8 with LF line ends on every OS, so the sha256 pins match the committed bytes."""
    path.write_bytes(text.encode("utf-8"))


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def copy_game() -> dict:
    out = KICKOFF / "game" / "2026"
    if out.exists():
        shutil.rmtree(out)
    (out / "field").mkdir(parents=True)
    shutil.copy2(SEASON_DIR / "snapshot.json", out / "snapshot.json")
    for name in ("authored.json", "cad.json", "extracted.json"):
        shutil.copy2(SEASON_DIR / "field" / name, out / "field" / name)
    files = {p.relative_to(out).as_posix(): sha256(p) for p in sorted(out.rglob("*.json"))}
    prov = {
        "schema": "agent-frc-2026-poc/kernel-copy@1",
        "kernelRepository": "https://github.com/ehartye/frc-design-kernel.git",
        "kernelRevision": KERNEL_REVISION,
        "season": "2026",
        "basis": "Verbatim copies of game_model_seasons/2026 from the runtime prepared by Agent FRC 0.165.0; "
                 "concept-rehearsal scenarios name a snapshot path and field directory, not a season key.",
        "files": files,
    }
    write_lf(out / "provenance.json", json.dumps(prov, indent=2) + "\n")
    return prov


def check_geometry() -> None:
    """Fail loudly if the kernel geometry no longer matches the numbers this script hard-codes."""
    field = read_geometry(SEASON_DIR / "field")
    keys = {(i.of, getattr(i.alliance, "name", ""), i.copy) for i in field.items}
    for need in (("thing.hub-opening", "BLUE", 1), ("thing.hub-opening", "RED", 1),
                 ("thing.hub-sensor-array", "BLUE", 1), ("thing.rung-low", "BLUE", 1),
                 ("zone.under-trench-arm", "BLUE", 1), ("zone.neutral-zone-fuel-staging", "NOT_APPLICABLE", 1)):
        if need not in keys:
            raise SystemExit(f"kernel geometry is missing {need}; re-derive the scenario")
    hub = next(i for i in field.items if i.of == "thing.hub-opening" and getattr(i.alliance, "name", "") == "BLUE")
    xs = [p[0] for p in hub.outline]
    if abs((min(xs) + max(xs)) / 2 - 3.645) > 0.01 or abs(hub.outline[0][2] - 1.829) > 0.01:
        raise SystemExit("BLUE HUB opening moved; re-derive the scenario")
    arm = next(i for i in field.items if i.of == "zone.under-trench-arm" and getattr(i.alliance, "name", "") == "BLUE")
    if abs(arm.pieces[0].band[1] - 0.56515) > 0.002:
        raise SystemExit("under-trench clearance changed; re-derive the scenario")


def mirror(p):
    return [-p[0], -p[1]]


def corridor_graph(bump_speed: float = 0.6) -> dict:
    # BLUE-half nodes; RED half is the point mirror. Heights from zone.under-trench-arm (0.565 m),
    # thing.bump band (0.165 m), widths from zone.under-trench-arm plan (1.279 m).
    blue = {
        "az-c": (5.6, 0.0, "alliance-zone"),
        "az-n": (5.6, 1.6, "alliance-zone"),
        "az-s": (5.6, -1.6, "alliance-zone"),
        "az-tn": (5.0, 3.4, "alliance-zone"),
        "az-ts": (5.0, -3.4, "alliance-zone"),
        "depot": (7.2, -1.93, "alliance-zone"),
        "tower": (6.55, 0.29, "alliance-zone"),
        "outpost": (7.4, 3.37, "alliance-zone"),
        "tr-n-in": (4.5, 3.4, "trench"),
        "tr-n-out": (2.8, 3.4, "neutral-zone"),
        "tr-s-in": (4.5, -3.4, "trench"),
        "tr-s-out": (2.8, -3.4, "neutral-zone"),
        "bp-n-in": (4.5, 1.52, "bump"),
        "bp-n-out": (2.8, 1.52, "neutral-zone"),
        "bp-s-in": (4.5, -1.52, "bump"),
        "bp-s-out": (2.8, -1.52, "neutral-zone"),
        "nz-n": (1.5, 2.9, "neutral-zone"),
        "nz-c": (1.5, 0.0, "neutral-zone"),
        "nz-s": (1.5, -2.9, "neutral-zone"),
    }
    nodes = []
    for side, f in (("b", lambda p: p), ("r", lambda p: mirror(p))):
        for nid, (x, y, region) in blue.items():
            px, py = f((x, y))
            nodes.append({"id": f"{side}-{nid}", "x_m": round(px, 4), "y_m": round(py, 4), "region": region})
    nodes.append({"id": "mid", "x_m": 0.0, "y_m": 0.0, "region": "neutral-zone"})
    edge_rows = [
        ("az-c", "az-n", {}), ("az-c", "az-s", {}), ("az-n", "az-tn", {}), ("az-s", "az-ts", {}),
        ("az-s", "depot", {}), ("az-c", "tower", {}), ("az-n", "tower", {}), ("az-tn", "outpost", {}),
        ("az-n", "outpost", {}), ("az-s", "tower", {}), ("depot", "tower", {}),
        ("az-tn", "tr-n-in", {}), ("az-ts", "tr-s-in", {}),
        ("tr-n-in", "tr-n-out", {"max_height_m": 0.565, "max_width_m": 1.279, "tag": "trench"}),
        ("tr-s-in", "tr-s-out", {"max_height_m": 0.565, "max_width_m": 1.279, "tag": "trench"}),
        ("az-n", "bp-n-in", {}), ("az-s", "bp-s-in", {}),
        # PREMISE: bump traversal as a 15 deg grade at 60% speed; the kernel gives the 0.165 m band, not a ramp model.
        ("bp-n-in", "bp-n-out", {"grade_deg": 15.0, "speed_factor": bump_speed, "tag": "bump"}),
        ("bp-s-in", "bp-s-out", {"grade_deg": 15.0, "speed_factor": bump_speed, "tag": "bump"}),
        ("tr-n-out", "nz-n", {}), ("tr-s-out", "nz-s", {}), ("bp-n-out", "nz-n", {}), ("bp-s-out", "nz-s", {}),
        ("bp-n-out", "nz-c", {}), ("bp-s-out", "nz-c", {}), ("nz-n", "nz-c", {}), ("nz-s", "nz-c", {}),
    ]
    edges = []
    for side in ("b", "r"):
        for a, b, extra in edge_rows:
            edges.append({"from": f"{side}-{a}", "to": f"{side}-{b}", **extra})
        edges.append({"from": f"{side}-nz-c", "to": "mid"})
    # Neutral zone is shared: join the two halves along both sides of the staged FUEL.
    edges += [{"from": "b-nz-n", "to": "r-nz-s"}, {"from": "b-nz-s", "to": "r-nz-n"},
              {"from": "b-nz-n", "to": "r-nz-c"}, {"from": "b-nz-s", "to": "r-nz-c"}]
    zones = []
    for i, (x0, x1, y0, y1) in enumerate(((3.048, 4.2418, 2.7559, 4.03454), (3.048, 4.2418, -4.03454, -2.7559))):
        zones.append({"id": f"under-trench-arm-blue-{i + 1}", "x_min_m": x0, "x_max_m": x1, "y_min_m": y0, "y_max_m": y1,
                      "max_height_m": 0.56515, "max_width_m": 1.279})
        zones.append({"id": f"under-trench-arm-red-{i + 1}", "x_min_m": -x1, "x_max_m": -x0, "y_min_m": -y1, "y_max_m": -y0,
                      "max_height_m": 0.56515, "max_width_m": 1.279})
    return {
        "basis": "Hand-derived from kernel dbf91e7 2026 geometry: trench arms (zone.under-trench-arm, 0.565 m), "
                 "bumps (thing.bump, 0.165 m), HUB keep-out (thing.hub plan |y|<0.60 m at x 3.03-4.26), depot, tower base, outpost.",
        "nodes": nodes, "edges": edges, "ceiling_zones": zones,
    }


def stock() -> list[dict]:
    rows = []
    # Neutral zone: 360 FUEL (supply NEUTRAL ZONE least 360, regional event) as a 12 x 30 grid
    # filling zone.neutral-zone-fuel-staging (x +-0.913, y +-2.310).
    n = 0
    for i in range(12):
        for j in range(30):
            n += 1
            x = -0.913 + 0.0761 + i * 0.1522
            y = -2.310 + 0.0770 + j * 0.1540
            rows.append({"id": f"nz{n}", "kind": "piece.fuel", "at": [round(x, 4), round(y, 4), FUEL_RADIUS_M], "area": "zone.neutral-zone"})
    # Depots: 24 FUEL each (supply DEPOT, FIXED), 4 x 6 grid inside thing.depot (BLUE x 7.585-8.271, y -2.464 to -1.397).
    for side, f in (("blue", lambda p: p), ("red", mirror)):
        k = 0
        for i in range(4):
            for j in range(6):
                k += 1
                x = 7.585 + 0.0858 + i * 0.1715
                y = -2.464 + 0.0889 + j * 0.1778
                px, py = f((x, y))
                rows.append({"id": f"dep-{side}-{k}", "kind": "piece.fuel", "at": [round(px, 4), round(py, 4), FUEL_RADIUS_M],
                             "area": f"zone.alliance-zone {side} 1"})
    return rows


def scenario(robots: list[dict]) -> dict:
    return {
        "id": "rebuilt-2026-regional-qual",
        "title": "REBUILT 2026 regional qualification match (kernel dbf91e7)",
        "scope": "match",
        "basis": "Six-robot QUALIFICATION match on the full native field. Omitted, equal for every candidate: robot "
                 "PRELOADS (up to 8 FUEL each), CHUTE and CORRAL FUEL (24 per alliance) released by HUMAN PLAYERS, and "
                 "the extra 0-48 NEUTRAL ZONE FUEL teams may choose. Absolute scores are therefore low; compare margins.",
        "kernelRevision": KERNEL_REVISION,
        "seasonSnapshot": "game/2026/snapshot.json",
        "fieldGeometryDir": "game/2026/field",
        "corridorGraph": "field/corridor-graph.json",
        "nativeAreas": ["zone.neutral-zone", "zone.alliance-zone blue 1", "zone.alliance-zone red 1"],
        "matchLevel": "QUALIFICATION",
        "physicalEvents": ["event.regional-district"],
        "pieceRadiusM": FUEL_RADIUS_M,
        "pieceMassKg": FUEL_MASS_KG,
        "fieldSeed": 1,
        "robots": robots,
        "stock": stock(),
        "scoringTargets": {
            "BLUE": {"openingKey": "thing.hub-opening blue 1", "sensorKey": "thing.hub-sensor-array blue 1",
                     "centerXYZ": [3.645, 0.0, 1.829], "shootXY": [5.4, 0.0], "ferryXY": [5.2, 2.0], "returnXM": 2.2},
            "RED": {"openingKey": "thing.hub-opening red 1", "sensorKey": "thing.hub-sensor-array red 1",
                    "centerXYZ": [-3.645, 0.0, 1.829], "shootXY": [-5.4, 0.0], "ferryXY": [-5.2, -2.0], "returnXM": -2.2},
        },
        "endgameTargets": {
            "BLUE": {"key": "thing.rung-low blue 1", "approachXY": [6.55, 0.29], "targetXYZ": [7.208, 0.289, 0.686]},
            "RED": {"key": "thing.rung-low red 1", "approachXY": [-6.55, -0.29], "targetXYZ": [-7.208, -0.289, 0.686]},
        },
    }


def main() -> None:
    check_geometry()
    prov = copy_game()
    (KICKOFF / "field").mkdir(parents=True, exist_ok=True)
    write_lf(KICKOFF / "field" / "corridor-graph.json", json.dumps(corridor_graph(), indent=1) + "\n")
    cast = "cast"
    starts = {  # robot starting line x = 4.2418; probe.jsonl starts B1..B3 at x 4.25-5.15, y -2, 0, 2
        "B1": ([4.75, -2.0], "BLUE", 1), "B2": ([4.75, 0.0], "BLUE", 2), "B3": ([4.75, 2.0], "BLUE", 3),
        "R1": ([-4.75, 2.0], "RED", 1), "R2": ([-4.75, 0.0], "RED", 2), "R3": ([-4.75, -2.0], "RED", 3),
    }
    robots = []
    for rid, (xy, alliance, slot) in starts.items():
        robots.append({"id": rid, "alliance": alliance, "slot": slot,
                       "bot": f"{cast}/bots/regional-cycler.json", "behavior": f"{cast}/behaviors/hub-cycler.json",
                       "driver": "veteran", "startXY": xy})
    write_lf(KICKOFF / "scenario.json", json.dumps(scenario(robots), indent=1) + "\n")
    # Context 2: the same field and BLUE peers against a stronger, defending RED alliance.
    hard = scenario([dict(r) for r in robots])
    hard["id"] = "rebuilt-2026-strong-defended"
    hard["title"] = "REBUILT 2026: championship-class RED cyclers plus a corridor-warden defender (kernel dbf91e7)"
    for r in hard["robots"]:
        if r["id"] in ("R1", "R2"):
            r["bot"], r["driver"] = f"{cast}/bots/champ-cycler.json", "elite"
        if r["id"] == "R3":
            r["behavior"] = f"{cast}/behaviors/corridor-warden.json"
    write_lf(KICKOFF / "scenario-strong-defended.json", json.dumps(hard, indent=1) + "\n")
    # Context 3: regional peers, but a loaded BUMP crossing at 30% speed. PREMISE: the kernel gives the
    # 0.165 m bump band, not its traversal cost; 2910 went out under the TRENCH and back over the BUMP to
    # preserve odometry (frc wiki compendium). This context tests whether fitting under the TRENCH pays.
    graph_slow = corridor_graph(bump_speed=0.3)
    graph_slow["basis"] += " Variant: loaded BUMP crossing at 30% speed."
    write_lf(KICKOFF / "field" / "corridor-graph-slow-bumps.json", json.dumps(graph_slow, indent=1) + "\n")
    slow = scenario([dict(r) for r in robots])
    slow["id"] = "rebuilt-2026-regional-slow-bumps"
    slow["title"] = "REBUILT 2026 regional match with slow BUMP crossings (kernel dbf91e7)"
    slow["corridorGraph"] = "field/corridor-graph-slow-bumps.json"
    write_lf(KICKOFF / "scenario-slow-bumps.json", json.dumps(slow, indent=1) + "\n")
    # BUMP-cost sweep points for the break-even study (0.6 = scenario.json, 0.3 = scenario-slow-bumps.json).
    for factor in (0.15, 0.45):
        tag = f"{factor:.2f}".replace(".", "")
        graph = corridor_graph(bump_speed=factor)
        graph["basis"] += f" Variant: loaded BUMP crossing at {factor:.0%} speed."
        write_lf(KICKOFF / "field" / f"corridor-graph-bumps-{tag}.json", json.dumps(graph, indent=1) + "\n")
        var = scenario([dict(r) for r in robots])
        var["id"] = f"rebuilt-2026-regional-bumps-{tag}"
        var["title"] = f"REBUILT 2026 regional match, BUMP crossing at {factor:.0%} speed (kernel dbf91e7)"
        var["corridorGraph"] = f"field/corridor-graph-bumps-{tag}.json"
        write_lf(KICKOFF / f"scenario-bumps-{tag}.json", json.dumps(var, indent=1) + "\n")
    print(json.dumps({"wrote": ["kickoff/game/2026", "kickoff/field/corridor-graph.json", "kickoff/scenario.json",
                                "kickoff/scenario-strong-defended.json", "kickoff/scenario-slow-bumps.json"],
                      "kernelRevision": prov["kernelRevision"], "stock": len(stock())}, indent=1))


if __name__ == "__main__":
    main()
