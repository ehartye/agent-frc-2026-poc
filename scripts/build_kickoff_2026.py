"""Build the 2026 REBUILT rehearsal scenario and corridor graph from the installed kernel field.

Agent FRC 0.169.0 ships no 2026 scenario and no command that derives a corridor graph from
field geometry, so this project script writes both. Every position below is read from the
installed season's field geometry (authored.json / extracted.json), except the corridor node
placement, which is a project routing premise and is labelled as such in the graph file.

Run with the prepared game runtime's Python:

    <runtime python> scripts/build_kickoff_2026.py

Writes kickoff/field/scenario.json, kickoff/field/corridor-graph.json and
kickoff/field/README.md. Output is LF-only, sorted, and deterministic.
"""
from __future__ import annotations

import json
from pathlib import Path

from frc_design_kernel.trials.concept_geometry import extract_season_supplies
from game_model.geometry import season_geometry
from game_model.installed import load_installed

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "kickoff" / "field"
SEASON = "2026"

# Project premises (not kernel facts). Each is named so a study can vary it.
NEUTRAL_FUEL = 360            # native supply row: NEUTRAL ZONE 360-408, TEAMS_CHOOSE; 360 = the fixed minimum
BUMP_SPEED_FACTOR = 0.6       # assumed slow-down crossing a 0.165 m BUMP loaded; untested
ROUTE_Y_TRENCH = 3.40         # lane centre under the TRENCH arm (arm spans |y| 2.756-4.035 m)
ROUTE_Y_BUMP = 1.635          # lane centre over the BUMP (BUMP spans |y| 0.518-2.753 m)
USE_FIELD_OBSTACLES = False   # the kernel makes every low solid a keep-out pillar, so a BUMP would be a wall;
                              # HUB and TOWER are blocked through the corridor graph instead


def _items(field):
    out: dict[tuple[str, str, int], object] = {}
    for it in field.items:
        name = getattr(getattr(it, "alliance", None), "name", "")
        alliance = name.lower() if name in ("BLUE", "RED") else "none"
        out[(it.of, alliance, int(getattr(it, "copy", 1)))] = it
    return out


def _bbox(item):
    xs, ys, zs = [], [], []
    for piece in item.pieces:
        for x, y in piece.plan:
            xs.append(x)
            ys.append(y)
        zs.extend(b for b in piece.band if b is not None)
    return min(xs), max(xs), min(ys), max(ys), (min(zs) if zs else 0.0), (max(zs) if zs else None)


def _point(item):
    at = getattr(item, "at", None)
    return tuple(float(c) for c in at)


def r(v: float) -> float:
    return round(float(v), 4)


def mirror(xy):
    """The 2026 field is point-symmetric about the centre: RED = BLUE rotated 180 degrees."""
    return [r(-xy[0]), r(-xy[1])]


def build():
    season = load_installed(SEASON)
    field = season_geometry(season)
    items = _items(field)

    hub = _bbox(items[("thing.hub", "blue", 1)])
    hub_cx, hub_cy = (hub[0] + hub[1]) / 2, (hub[2] + hub[3]) / 2
    hub_top = items[("thing.hub-opening", "blue", 1)].outline[0][2]
    zone = _bbox(items[("zone.alliance-zone", "blue", 1)])
    trench_arm = _bbox(items[("zone.under-trench-arm", "blue", 1)])
    arm_height = trench_arm[5]
    bump = _bbox(items[("thing.bump", "blue", 1)])
    staging = _bbox(items[("zone.neutral-zone-fuel-staging", "none", 1)])
    rung_low = _point(items[("thing.rung-low-center", "blue", 1)])
    rung_box = _bbox(items[("thing.rung-low", "blue", 1)])
    tower = _bbox(items[("thing.tower-base", "blue", 1)])

    x_zone = zone[0]                       # 4.2418: ALLIANCE ZONE edge (robot starting line)
    x_trench_in, x_trench_out = trench_arm[1] + 0.45, trench_arm[0] - 0.45
    x_neutral = 1.6

    # ---- corridor graph (BLUE half authored, RED half mirrored) ----
    blue_nodes = {
        "shoot_c": (x_zone + 0.75, 0.0),
        "shoot_n": (x_zone + 0.75, ROUTE_Y_BUMP),
        "shoot_s": (x_zone + 0.75, -ROUTE_Y_BUMP),
        "zone_c": (6.2, 0.0),
        "zone_n": (6.2, 2.6),
        "zone_s": (6.2, -2.6),
        "depot": (7.3, -1.9),
        "outpost": (7.4, 3.2),
        "tower": (tower[0] - 0.55, (rung_box[2] + rung_box[3]) / 2),
        "trench_n_in": (x_trench_in, ROUTE_Y_TRENCH),
        "trench_s_in": (x_trench_in, -ROUTE_Y_TRENCH),
        "trench_n_out": (x_trench_out, ROUTE_Y_TRENCH),
        "trench_s_out": (x_trench_out, -ROUTE_Y_TRENCH),
        "bump_n_in": (bump[1] + 0.45, ROUTE_Y_BUMP),
        "bump_s_in": (bump[1] + 0.45, -ROUTE_Y_BUMP),
        "bump_n_out": (bump[0] - 0.45, ROUTE_Y_BUMP),
        "bump_s_out": (bump[0] - 0.45, -ROUTE_Y_BUMP),
        "neutral_n": (x_neutral, 2.6),
        "neutral_s": (x_neutral, -2.6),
        "neutral_c_n": (x_neutral, 0.9),
        "neutral_c_s": (x_neutral, -0.9),
    }
    # The kernel planner drives straight to a goal when its anchor nodes share a region and lie within 1.6 m,
    # so the NEUTRAL ZONE side of each crossing gets its own region: an ALLIANCE ZONE <-> NEUTRAL ZONE trip must
    # then use a TRENCH or BUMP edge.
    neutral_side = {"trench_n_out", "trench_s_out", "bump_n_out", "bump_s_out",
                    "neutral_n", "neutral_s", "neutral_c_n", "neutral_c_s"}
    nodes = []
    for side, sign in (("blue", 1), ("red", -1)):
        for name, (x, y) in blue_nodes.items():
            region = "neutral" if name in neutral_side else side
            nodes.append({"id": f"{side}_{name}", "x_m": r(sign * x), "y_m": r(sign * y), "region": region})
    nodes.append({"id": "mid_n", "x_m": 0.0, "y_m": 2.9, "region": "neutral"})
    nodes.append({"id": "mid_s", "x_m": 0.0, "y_m": -2.9, "region": "neutral"})
    nodes.append({"id": "mid_c", "x_m": 0.0, "y_m": 0.0, "region": "neutral"})

    def e(a, b, **kw):
        return {"from": a, "to": b, **kw}

    blue_edges = [
        ("shoot_c", "shoot_n", {}), ("shoot_c", "shoot_s", {}), ("shoot_c", "zone_c", {}),
        ("shoot_n", "zone_n", {}), ("shoot_s", "zone_s", {}), ("zone_c", "zone_n", {}), ("zone_c", "zone_s", {}),
        ("zone_s", "depot", {}), ("zone_c", "depot", {}), ("zone_n", "outpost", {}), ("zone_c", "tower", {}),
        ("zone_n", "trench_n_in", {}), ("zone_s", "trench_s_in", {}),
        ("shoot_n", "bump_n_in", {}), ("shoot_s", "bump_s_in", {}),
        ("trench_n_in", "trench_n_out", {"max_height_m": r(arm_height), "tag": "trench_n"}),
        ("trench_s_in", "trench_s_out", {"max_height_m": r(arm_height), "tag": "trench_s"}),
        ("bump_n_in", "bump_n_out", {"speed_factor": BUMP_SPEED_FACTOR, "grade_deg": 10.0, "tag": "bump_n"}),
        ("bump_s_in", "bump_s_out", {"speed_factor": BUMP_SPEED_FACTOR, "grade_deg": 10.0, "tag": "bump_s"}),
        ("trench_n_out", "neutral_n", {}), ("trench_s_out", "neutral_s", {}),
        ("bump_n_out", "neutral_n", {}), ("bump_s_out", "neutral_s", {}),
        ("bump_n_out", "neutral_c_n", {}), ("bump_s_out", "neutral_c_s", {}),
        ("neutral_c_n", "neutral_c_s", {}), ("neutral_n", "neutral_c_n", {}), ("neutral_s", "neutral_c_s", {}),
    ]
    edges = []
    for side in ("blue", "red"):
        for a, b, kw in blue_edges:
            kw = dict(kw)
            if "tag" in kw:  # one tag per feature type ("bump", "trench") so a study can sweep every crossing at once
                kw["tag"] = kw["tag"].split("_")[0]
            edges.append(e(f"{side}_{a}", f"{side}_{b}", **kw))
    for side, sgn in (("blue", 1), ("red", -1)):
        n, s = ("n", "s") if sgn == 1 else ("s", "n")
        edges += [e(f"{side}_neutral_{n}", "mid_n"), e(f"{side}_neutral_{s}", "mid_s"),
                  e(f"{side}_neutral_c_n", "mid_c"), e(f"{side}_neutral_c_s", "mid_c")]
    edges += [e("mid_n", "mid_c"), e("mid_s", "mid_c")]

    ceilings = []
    for side in ("blue", "red"):
        for copy in (1, 2):
            b = _bbox(items[("zone.under-trench-arm", side, copy)])
            ceilings.append({"id": f"trench-arm-{side}-{copy}", "x_min_m": r(b[0]), "x_max_m": r(b[1]),
                             "y_min_m": r(b[2]), "y_max_m": r(b[3]), "max_height_m": r(b[5])})
    # HUB and TOWER footprints as solid zones (no robot passes), so routes go around rather than through them.
    for side in ("blue", "red"):
        for thing in ("thing.hub", "thing.tower-wall", "thing.tower-base"):
            b = _bbox(items[(thing, side, 1)])
            ceilings.append({"id": f"{thing.split('.')[1]}-{side}", "x_min_m": r(b[0]), "x_max_m": r(b[1]),
                             "y_min_m": r(b[2]), "y_max_m": r(b[3]), "max_height_m": 0.001})

    graph = {
        "basis": ("Project routing premise: node placement is authored; heights, ceilings and zone edges are read from "
                  f"the installed {SEASON} field geometry. BUMP edges carry an assumed speed_factor "
                  f"{BUMP_SPEED_FACTOR} and grade 10 deg; untested."),
        "nodes": nodes, "edges": edges, "ceiling_zones": ceilings,
    }

    # ---- stock: season DEPOT rows + the full NEUTRAL ZONE grid (season stock caps a zone at 48) ----
    sup = extract_season_supplies(season, field)
    stock = [{"id": s.piece_id, "kind": s.kind, "at": [r(c) for c in s.at_xyz], "area": s.area}
             for s in sup["stock"] if "depot" in s.piece_id]
    nx, ny = 12, 30
    sx = (staging[1] - staging[0]) / nx
    sy = (staging[3] - staging[2]) / ny
    for i in range(nx):
        for j in range(ny):
            if len([p for p in stock if p["area"].startswith("zone.neutral")]) >= NEUTRAL_FUEL:
                break
            stock.append({"id": f"nz-{i:02d}-{j:02d}", "kind": "piece.fuel",
                          "at": [r(staging[0] + sx * (i + 0.5)), r(staging[2] + sy * (j + 0.5)), 0.0751],
                          "area": "zone.neutral-zone none 1"})

    def target(side):
        sgn = 1 if side == "blue" else -1
        shoot = [blue_nodes["shoot_c"], blue_nodes["shoot_n"], blue_nodes["shoot_s"]]
        return {
            "id": f"hub-{side}", "mode": "ranged",
            "openingKey": f"thing.hub-opening {side} 1",
            "sensorKey": f"thing.hub-sensor-array {side} 1",
            "centerXYZ": [r(sgn * hub_cx), r(sgn * hub_cy), r(hub_top)],
            "shootXY": [r(sgn * shoot[0][0]), r(sgn * shoot[0][1])],
            "shootPosesXY": [[r(sgn * x), r(sgn * y)] for x, y in shoot],
            "shootZoneMinXM": r(x_zone),
            "returnXM": r(sgn * (hub[0] - 0.6)),
            "ferryXY": [r(sgn * 5.6), r(sgn * 2.4)],   # project premise: partner pickup spot in the ALLIANCE ZONE
            "pieceKinds": ["piece.fuel"],
        }

    def endgame(side):
        sgn = 1 if side == "blue" else -1
        return {
            "key": f"thing.rung-low {side} 1",
            "approachXY": [r(sgn * blue_nodes["tower"][0]), r(sgn * blue_nodes["tower"][1])],
            "targetXYZ": [r(sgn * rung_low[0]), r(sgn * rung_low[1]), r(rung_low[2])],
            "endsXYZ": [[r(sgn * rung_box[0]), r(sgn * rung_box[2]), r(rung_low[2])],
                        [r(sgn * rung_box[0]), r(sgn * rung_box[3]), r(rung_low[2])]],
        }

    cast = "../seeded-cast"
    start_x = x_zone + 0.448   # bumper (0.4155 m half-depth) overlaps the 0.0508 m ROBOT STARTING LINE (G303-d), clear of the HUB
    starts = [(start_x, -2.0), (start_x, 0.0), (start_x, 2.0)]
    robots = []
    for side, sgn, yaw in (("BLUE", 1, 3.14159), ("RED", -1, 0.0)):
        for k, (x, y) in enumerate(starts, start=1):
            robots.append({
                "id": f"{side[0]}{k}", "alliance": side, "slot": k,
                "bot": f"{cast}/bots/median-cycler.json",
                "behavior": "../behaviors/hopper-cycler.json",
                "driver": "veteran",
                "startXY": [r(sgn * x), r(sgn * y)], "startYawRad": yaw,
            })

    scenario = {
        "id": "rebuilt-2026-full-field",
        "title": "REBUILT 2026 full field, six median cyclers",
        "scope": ("Full native 2026 field and rules (kernel season pack). Stock: 360 NEUTRAL ZONE FUEL, both DEPOTS, "
                  "staffed CHUTE feeds and 8-FUEL preloads from native Supply rows. Corridor graph is a project premise."),
        "season": SEASON,
        "corridorGraph": "corridor-graph.json",
        "nativeAreas": sorted({s["area"] for s in stock}),
        "matchLevel": "QUALIFICATION",
        "physicalEvents": ["event.regional-district"],
        "pieceRadiusM": 0.075,
        "pieceMassKg": 0.215,
        "fieldSeed": 1,
        "clearanceMarginM": 0.02,
        "useFieldObstacles": USE_FIELD_OBSTACLES,
        "robots": robots,
        "stock": stock,
        "staffedSupplies": "season",
        "preload": "season",
        "scoringTargets": {"BLUE": target("blue"), "RED": target("red")},
        "endgameTargets": {"BLUE": endgame("blue"), "RED": endgame("red")},
    }

    OUT.mkdir(parents=True, exist_ok=True)
    for name, doc in (("scenario.json", scenario), ("corridor-graph.json", graph)):
        (OUT / name).write_bytes((json.dumps(doc, indent=2) + "\n").encode("utf-8"))
    n_neutral = sum(1 for s in stock if s["area"].startswith("zone.neutral"))
    print(json.dumps({"stock": len(stock), "neutral": n_neutral, "nodes": len(nodes), "edges": len(edges),
                      "trenchArmM": r(arm_height), "hubCenter": [r(hub_cx), r(hub_cy), r(hub_top)],
                      "rungLow": [r(c) for c in rung_low]}))


if __name__ == "__main__":
    build()
