"""Build the 2026 REBUILT rehearsal scenarios and corridor graph from the installed kernel field.

Uses the kernel's field-graph compiler (``compile_field_graph``, ``validate_corridor_graph``) and
3D spatial/ballistic oracle (``discover_scoring_targets_from_field``, ``sample_feasible_launch_poses``)
to produce obstacle-checked navigation and launch poses for both the 6-robot regional field
(``scenario.json``) and the 1-robot solo baseline (``solo-scenario.json``).

Run with the prepared game runtime's Python:

    <runtime python> scripts/build_kickoff_2026.py

Writes kickoff/field/scenario.json, kickoff/field/solo-scenario.json, and kickoff/field/corridor-graph.json
(OUT_DIR overrides the folder). Output is LF-only and deterministic.
"""
from __future__ import annotations

import json
import os
from pathlib import Path

from frc_design_kernel.trials.concept_endgame import discover_endgame_targets
from frc_design_kernel.trials.concept_field import extract_launch_zone_guards
from frc_design_kernel.trials.concept_geometry import extract_season_supplies
from frc_design_kernel.trials.concept_human_routes import extract_season_human_routes
from frc_design_kernel.trials.corridor_compiler import (
    _edge_clear,
    _point_clear,
    compile_field_graph,
    corridor_graph_to_dict,
    validate_corridor_graph,
)
from frc_design_kernel.trials.corridor_nav import BotEnvelope, CorridorGraph, NavEdge, NavNode
from frc_design_kernel.trials.spatial_oracle import (
    discover_scoring_targets_from_field,
    sample_feasible_launch_poses,
)
from game_model.geometry import season_geometry
from game_model.installed import load_installed

ROOT = Path(__file__).resolve().parent.parent
OUT = Path(os.environ["OUT_DIR"]) if os.environ.get("OUT_DIR") else ROOT / "kickoff" / "field"
SEASON = "2026"

# Project premises (not kernel facts). Each is named so a study can vary it.
BUMP_SPEED_FACTOR = 0.6       # study sweep base factor for BUMP edges (tagged "bump")
BUMP_MIN_CLEARANCE_M = 0.055  # minimum ground clearance to cross the 0.1654 m BUMP without snagging
USE_FIELD_OBSTACLES = os.environ.get("FIELD_OBSTACLES", "1") == "1"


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


def _normalize_graph_for_2026(compiled: CorridorGraph, field=None) -> CorridorGraph:
    """Apply project BUMP edge tags ("bump"), clearance floor, and alliance-side neutral-zone transit columns."""
    nodes = dict(compiled.points)
    edges: list[NavEdge] = []
    seen: set[tuple[str, str]] = set()
    for e in compiled.edges:
        pair = (e.from_id, e.to_id) if e.from_id < e.to_id else (e.to_id, e.from_id)
        seen.add(pair)
        is_ramp = e.grade_deg >= 5.0 or (e.tag or "").lower().startswith("ramp")
        if is_ramp:
            edges.append(NavEdge(
                e.from_id,
                e.to_id,
                max_height_m=e.max_height_m,
                min_clearance_m=max(e.min_clearance_m, BUMP_MIN_CLEARANCE_M),
                max_width_m=e.max_width_m,
                grade_deg=e.grade_deg,
                speed_factor=round(min(BUMP_SPEED_FACTOR, e.speed_factor), 3),
                bidirectional=e.bidirectional,
                tag="bump",
            ))
        else:
            edges.append(e)

    # Add symmetric alliance-side neutral-zone columns (x = +/-1.35 m) so robots returning from the
    # neutral zone snap to their own side of the center line and never detour across x = 0 in AUTO.
    ground_polys = tuple(p for p in compiled.solid_polygons if p.z0 <= 0.35)
    grid_polys = tuple(p for p in compiled.solid_polygons if p.z0 <= 1.15)
    ramp_boxes = []
    for e in edges:
        if e.tag == "bump":
            a, b = nodes[e.from_id], nodes[e.to_id]
            ramp_boxes.append((min(a.x_m, b.x_m), max(a.x_m, b.x_m), min(a.y_m, b.y_m), max(a.y_m, b.y_m)))
    boundary = tuple((float(p[0]), float(p[1])) for p in getattr(field, "boundary", ())) if field is not None else ()
    if len(boundary) < 3:
        boundary = ((-8.27, -4.035), (8.27, -4.035), (8.27, 4.035), (-8.27, 4.035))

    ys = (-3.415, -1.707, 0.0, 1.707, 3.415)
    for prefix, x_m, reg, center_prefix, outer_ids in (
        ("nz_blue", 1.35, "east", "g_3", ("pass_1_a", "ramp_1_a", "g_4_2", "ramp_0_a", "pass_0_a")),
        ("nz_red", -1.35, "west", "g_3", ("pass_3_b", "ramp_3_b", "g_2_2", "ramp_2_b", "pass_2_b")),
    ):
        col_ids = []
        for idx, y_m in enumerate(ys):
            nid = f"{prefix}_{idx}"
            pt = (x_m, y_m)
            if _point_clear(pt, grid_polys, boundary, 0.35, z_high=1.15):
                nodes[nid] = NavNode(nid, x_m, y_m, region=reg)
                col_ids.append((idx, nid))
        for k in range(len(col_ids) - 1):
            _, u = col_ids[k]
            _, v = col_ids[k + 1]
            if _edge_clear((nodes[u].x_m, nodes[u].y_m), (nodes[v].x_m, nodes[v].y_m), ground_polys, compiled.ceiling_zones, ramp_boxes, boundary, 0.30):
                pair = (u, v) if u < v else (v, u)
                if pair not in seen:
                    seen.add(pair)
                    edges.append(NavEdge(u, v))
        for idx, u in col_ids:
            for cand in (f"{center_prefix}_{idx}", outer_ids[idx]):
                if cand in nodes and _edge_clear((nodes[u].x_m, nodes[u].y_m), (nodes[cand].x_m, nodes[cand].y_m), ground_polys, compiled.ceiling_zones, ramp_boxes, boundary, 0.30):
                    pair = (u, cand) if u < cand else (cand, u)
                    if pair not in seen:
                        seen.add(pair)
                        edges.append(NavEdge(u, cand))

    # Connect supply nodes directly toward their inward alliance-zone transit nodes (g_5_3 / g_1_1)
    # so tall robots departing the corner chute never dogleg backward through g_6_4 / g_0_0.
    for u, v in (("supply_1", "g_5_3"), ("supply_2", "g_1_1")):
        if u in nodes and v in nodes and _edge_clear(
            (nodes[u].x_m, nodes[u].y_m), (nodes[v].x_m, nodes[v].y_m),
            ground_polys, compiled.ceiling_zones, ramp_boxes, boundary, 0.30,
        ):
            pair = (u, v) if u < v else (v, u)
            if pair not in seen:
                seen.add(pair)
                edges.append(NavEdge(u, v))

    return CorridorGraph(
        nodes,
        edges,
        ceiling_zones=compiled.ceiling_zones,
        solid_polygons=compiled.solid_polygons,
    )


def build():
    season = load_installed(SEASON)
    field = season_geometry(season)
    items = _items(field)
    sup = extract_season_supplies(season, field)

    raw_graph = compile_field_graph(
        field,
        clearance_m=0.04,
        include_ramps=True,
        include_ceilings=True,
        supplies=sup.get("staffed_supplies", ()),
    )
    graph = _normalize_graph_for_2026(raw_graph, field=field)

    for label, height_m in (("trench-0.50m", 0.50), ("tall-0.75m", 0.75)):
        rep = validate_corridor_graph(graph, BotEnvelope(0.84, height_m, 0.063, 25.0, 4.5), margin_m=0.02)
        if not rep.valid:
            raise RuntimeError(
                f"Compiled 2026 corridor graph failed validation for {label}: "
                f"disconnected={rep.disconnected_nodes} blocked={rep.blocked_edges} ramp={rep.ramp_issues}"
            )

    graph_doc = corridor_graph_to_dict(graph)
    graph_doc["basis"] = (
        f"Compiled from installed {SEASON} field geometry via frc_design_kernel.trials.corridor_compiler "
        f"(obstacle-cleared grid, TRENCH ceiling zones, BUMP ramp approach/crest/exit triples with "
        f"min_clearance_m={BUMP_MIN_CLEARANCE_M} and conservative speed_factor<=0.55)."
    )

    hub = _bbox(items[("thing.hub", "blue", 1)])
    zone = _bbox(items[("zone.alliance-zone", "blue", 1)])
    rung_low = _point(items[("thing.rung-low-center", "blue", 1)])
    rung_box = _bbox(items[("thing.rung-low", "blue", 1)])
    tower = _bbox(items[("thing.tower-base", "blue", 1)])
    x_zone = zone[0]

    # ---- stock: native season supplies (360 NEUTRAL ZONE FUEL + both DEPOTS) ----
    stock = [
        {"id": s.piece_id, "kind": s.kind, "at": [r(c) for c in s.at_xyz], "area": s.area}
        for s in sup["stock"]
    ]

    # ---- scoringTargets: kernel spatial oracle & feasible launch poses ----
    discovered = discover_scoring_targets_from_field(season, field, graph=graph)
    guards = extract_launch_zone_guards(season, field)
    by_alliance = {t.alliance: t for t in discovered}

    def target(side: str):
        al = side.upper()
        sgn = 1 if side == "blue" else -1
        t_spec = by_alliance[al]
        tid = t_spec.opening_key.split(" ", 1)[0] if t_spec.opening_key else "thing.hub-opening"
        allowed_zones = [zp for _, polys in guards.get((al, tid), ()) for zp in polys]
        from frc_design_kernel.trials.concept_spec import ConceptRobotSpec, IntakePortSpec, OutputPortSpec
        ref_bot = ConceptRobotSpec(
            "ref", "Ref", 0.68, 0.68, 0.08, 0.50, 0.75, 0.25, 45.0, 4.5, 4.5, 5.0, 35, 0.15,
            (IntakePortSpec("in", "front", 0.55, 0.16, 0.6, 0.2),),
            (OutputPortSpec("out", "front", "ranged", 0.15, release_height_m=0.45,
                            launch_speed_min_mps=5.0, launch_speed_max_mps=10.5,
                            elev_min_rad=0.87, elev_max_rad=1.28),),
        )
        sampled = sample_feasible_launch_poses(
            t_spec, ref_bot, field, graph, allowed_launch_zones=allowed_zones, max_poses=6,
        )
        poses = [[r(p[0]), r(p[1])] for p in sampled] if sampled else [[r(p[0]), r(p[1])] for p in t_spec.shoot_poses_xy]
        return {
            "id": f"hub-{side}",
            "mode": t_spec.mode,
            "openingKey": t_spec.opening_key,
            "sensorKey": f"thing.hub-sensor-array {side} 1",
            "centerXYZ": [r(c) for c in t_spec.center_xyz],
            "shootXY": poses[0],
            "shootPosesXY": poses,
            "returnXM": r(sgn * (hub[0] - 0.6)),
            "ferryXY": [r(sgn * 5.6), r(sgn * 2.4)],
            "pieceKinds": list(t_spec.piece_kinds) if t_spec.piece_kinds else ["piece.fuel"],
        }

    discovered_eg = discover_endgame_targets(season, field)

    def endgame(side: str):
        al = side.upper()
        specs = discovered_eg.get(al, ())
        if specs:
            out = []
            for eg in specs:
                item = {
                    "key": eg.key,
                    "approachXY": [r(eg.approach_xy[0]), r(eg.approach_xy[1])],
                    "targetXYZ": [r(c) for c in eg.target_xyz],
                    "awardIds": list(eg.award_ids),
                    "periods": list(eg.periods),
                    "pointsByPeriod": dict(eg.points_by_period),
                    "minReachHeightM": r(eg.min_reach_height_m),
                    "stepReachM": r(eg.step_reach_m),
                    "ladderKeys": list(eg.ladder_keys),
                    "requiredBumperBottomM": r(eg.required_bumper_bottom_m),
                    "liftBodyBottomM": r(eg.lift_body_bottom_m),
                    "levelRank": int(eg.level_rank),
                }
                if eg.ends_xyz is not None:
                    item["endsXYZ"] = [[r(c) for c in pt] for pt in eg.ends_xyz]
                out.append(item)
            return out
        sgn = 1 if side == "blue" else -1
        approach_x = tower[0] - 0.55
        approach_y = (rung_box[2] + rung_box[3]) / 2.0
        return [{
            "key": f"thing.rung-low {side} 1",
            "approachXY": [r(sgn * approach_x), r(sgn * approach_y)],
            "targetXYZ": [r(sgn * rung_low[0]), r(sgn * rung_low[1]), r(rung_low[2])],
            "endsXYZ": [
                [r(sgn * rung_box[0]), r(sgn * rung_box[2]), r(rung_low[2])],
                [r(sgn * rung_box[0]), r(sgn * rung_box[3]), r(rung_low[2])],
            ],
        }]

    cast = "../seeded-cast"
    start_x = x_zone + 0.448
    starts = [(start_x, -2.0), (start_x, 0.0), (start_x, 2.0)]
    robots = []
    for side, sgn, yaw in (("BLUE", 1, 3.14159), ("RED", -1, 0.0)):
        for k, (x, y) in enumerate(starts, start=1):
            robots.append({
                "id": f"{side[0]}{k}",
                "alliance": side,
                "slot": k,
                "bot": f"{cast}/bots/median-cycler.json",
                "behavior": f"{cast}/behaviors/independent-cycler.json",
                "driver": "veteran",
                "startXY": [r(sgn * x), r(sgn * y)],
                "startYawRad": yaw,
            })

    base_scenario = {
        "id": "rebuilt-2026-full-field",
        "title": "REBUILT 2026 full field, six median cyclers",
        "scope": (
            "Full native 2026 field and rules (kernel season pack). Stock: 360 NEUTRAL ZONE FUEL, both DEPOTS, "
            "staffed CHUTE feeds and 8-FUEL preloads from native Supply rows. Corridor graph and launch poses "
            "compiled from native field geometry."
        ),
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

    solo_scenario = {
        **base_scenario,
        "id": "rebuilt-2026-solo",
        "title": "REBUILT 2026 solo capability field (B1 only)",
        "scope": (
            "Solo B1 capability evaluation on the full native 2026 field and rules (kernel season pack). "
            "No partners or opponents; isolates single-robot transit, acquisition, window timing, aiming, and climb."
        ),
        "robots": [robots[0]],
    }

    # ---- Dedicated human/outpost/corral route scenarios ----
    blue_depot_stock = [s for s in stock if s["area"] == "zone.alliance-zone blue 1"]
    near_neutral = sorted(
        [s for s in stock if s["area"] == "zone.neutral-zone none 1"],
        key=lambda s: (-s["at"][0], abs(s["at"][1])),
    )[:36]
    all_route_sups, _ = extract_season_human_routes(season, field, route_modes="all")
    over_wall_blue = next(s for s in all_route_sups if s.alliance == "BLUE" and s.route_kind == "over_wall")

    def _serialize_route_sup(sp, *, route_kind=None, count=16, interval_s=2.5, throw_success=0.0, target_key=""):
        rk = route_kind or sp.route_kind
        doc = {
            "id": sp.supply_id,
            "alliance": sp.alliance,
            "kind": sp.kind,
            "count": count,
            "dropXYZ": [r(c) for c in sp.drop_xyz],
            "area": sp.area,
            "intervalS": interval_s,
            "maxUncollected": 4,
            "routeId": sp.route_id,
            "routeKind": rk,
            "openingKey": sp.opening_key,
            "openingThrough": [r(c) for c in sp.opening_through],
            "chuteDirXYZ": [r(c) for c in sp.chute_dir_xyz],
            "throwSuccess": throw_success,
        }
        if sp.release_xyz is not None:
            doc["releaseXYZ"] = [r(c) for c in sp.release_xyz]
        if sp.buffer_key:
            doc["bufferKey"] = sp.buffer_key
        if target_key:
            doc["targetKey"] = target_key
        return doc

    outpost_b1 = {
        **robots[0],
        "startXY": [4.6898, 2.8],
        "startYawRad": 0.0,
    }
    route_chute_feed = {
        **solo_scenario,
        "id": "rebuilt-2026-route-chute-feed",
        "title": "REBUILT 2026 route isolation: G425-A CHUTE feed",
        "scope": "Isolates human-assisted CHUTE feeding (route.g425-a-chute) with alliance DEPOT + CHUTE supply.",
        "robots": [outpost_b1],
        "stock": blue_depot_stock,
        "routeModes": ["chute"],
        "bankingTargets": {},
    }
    route_corral_floor_feed = {
        **solo_scenario,
        "id": "rebuilt-2026-route-corral-floor-feed",
        "title": "REBUILT 2026 route isolation: two-way CORRAL banking + G425-B floor feed",
        "scope": "Isolates robot-to-CORRAL banking (route.robot-to-corral) during closed HUB windows feeding G425-B bottom-opening drops.",
        "robots": [{
            **outpost_b1,
            "bot": "../concepts/outpost-banker.json",
            "behavior": "../behaviors/banker-corral.json",
        }],
        "stock": blue_depot_stock + near_neutral,
        "routeModes": ["floor_feed"],
        "bankingTargets": "season",
    }
    throw_b1 = {
        **robots[0],
        "startXY": [4.6898, 2.0],
        "startYawRad": 0.0,
    }
    route_wall_throw_field = {
        **solo_scenario,
        "id": "rebuilt-2026-route-wall-throw-field",
        "title": "REBUILT 2026 route isolation: G425-C over-alliance-wall field feed",
        "scope": "Isolates human over-alliance-wall throws to the field (route.g425-c-over-alliance-wall) with alliance DEPOT stock.",
        "robots": [throw_b1],
        "stock": blue_depot_stock,
        "bankingTargets": "season",
        "staffedSupplies": [_serialize_route_sup(over_wall_blue, route_kind="over_wall", count=20, interval_s=2.2, throw_success=0.0)],
    }
    route_wall_throw_hub = {
        **solo_scenario,
        "id": "rebuilt-2026-route-wall-throw-hub",
        "title": "REBUILT 2026 route isolation: G425-C over-alliance-wall direct HUB throw",
        "scope": "Isolates direct human throws over the alliance wall into thing.hub-opening (route.g425-c-over-alliance-wall) with alliance DEPOT stock.",
        "robots": [throw_b1],
        "stock": blue_depot_stock,
        "bankingTargets": "season",
        "staffedSupplies": [_serialize_route_sup(
            over_wall_blue, route_kind="over_wall_score", count=20, interval_s=2.2,
            throw_success=0.75, target_key="thing.hub-opening blue 1",
        )],
    }

    # ---- Tower traversal & scoring-window/RP alliance scenarios ----
    tower_solo_scenario = {
        **solo_scenario,
        "id": "rebuilt-2026-tower-solo",
        "title": "REBUILT 2026 solo TOWER climb field (B1 elite)",
        "scope": "Solo B1 capability evaluation with elite autonomous/teleop climb execution across L1 Auto, L1/L2/L3 Teleop.",
        "robots": [{**robots[0], "driver": "elite"}],
    }

    traversal_robots = [
        {**robots[0], "driver": "elite"},
        {**robots[1], "bot": "../concepts/trench-turret.json", "behavior": "../behaviors/cycler-full.json", "driver": "elite"},
        {**robots[2], "bot": "../concepts/trench-climber-l3.json", "behavior": "../behaviors/partner-auto-l1-early-l3.json", "driver": "elite"},
        robots[3],
        {**robots[4], "behavior": "../behaviors/cycler-no-climb.json"},
        {**robots[5], "behavior": "../behaviors/cycler-no-climb.json"},
    ]
    traversal_scenario = {
        **base_scenario,
        "id": "rebuilt-2026-alliance-traversal",
        "title": "REBUILT 2026 alliance TRAVERSAL RP field",
        "scope": "BLUE B3 executes Auto L1 + Teleop L3 (45 TOWER pts) from +y TRENCH lane + B2 pure turret scorer so B1 climbs side-by-side without crowding to earn TRAVERSAL RP (>= 50 pts).",
        "robots": traversal_robots,
    }

    auto_leader_robots = [
        robots[0],
        {**robots[1], "bot": f"{cast}/bots/strong-cycler.json", "behavior": f"{cast}/behaviors/independent-cycler.json", "driver": "elite"},
        {**robots[2], "bot": f"{cast}/bots/strong-cycler.json", "behavior": f"{cast}/behaviors/independent-cycler.json", "driver": "elite"},
        robots[3],
        {**robots[4], "behavior": "../behaviors/cycler-no-climb.json"},
        {**robots[5], "behavior": "../behaviors/cycler-no-climb.json"},
    ]
    auto_leader_scenario = {
        **base_scenario,
        "id": "rebuilt-2026-auto-leader",
        "title": "REBUILT 2026 AUTO-leader & SUPERCHARGED RP field",
        "scope": "Strong BLUE partners outscore RED in Auto (active SHIFTs 2 & 4) and push alliance FUEL >= 360 for SUPERCHARGED RP.",
        "robots": auto_leader_robots,
    }

    not_auto_leader_robots = [
        robots[0],
        {**robots[1], "bot": f"{cast}/bots/median-cycler.json", "behavior": f"{cast}/behaviors/corridor-warden.json", "driver": "veteran"},
        {**robots[2], "bot": f"{cast}/bots/median-cycler.json", "behavior": f"{cast}/behaviors/corridor-warden.json", "driver": "veteran"},
        {**robots[3], "bot": "../concepts/trench-turret.json", "behavior": "../behaviors/cycler-full.json", "driver": "elite"},
        {**robots[4], "bot": f"{cast}/bots/strong-cycler.json", "behavior": f"{cast}/behaviors/independent-cycler.json", "driver": "elite"},
        {**robots[5], "bot": f"{cast}/bots/strong-cycler.json", "behavior": f"{cast}/behaviors/independent-cycler.json", "driver": "elite"},
    ]
    not_auto_leader_scenario = {
        **base_scenario,
        "id": "rebuilt-2026-not-auto-leader",
        "title": "REBUILT 2026 trailing-AUTO (SHIFTs 1 & 3) field",
        "scope": "Strong RED opponents win Auto so BLUE activates in SHIFTs 1 & 3 (award.fuel-teleop-not-auto-leader) and earns ENERGIZED RP.",
        "robots": not_auto_leader_robots,
    }

    OUT.mkdir(parents=True, exist_ok=True)
    for name, doc in (
        ("scenario.json", base_scenario),
        ("solo-scenario.json", solo_scenario),
        ("scenario-route-chute-feed.json", route_chute_feed),
        ("scenario-route-corral-floor-feed.json", route_corral_floor_feed),
        ("scenario-route-wall-throw-field.json", route_wall_throw_field),
        ("scenario-route-wall-throw-hub.json", route_wall_throw_hub),
        ("scenario-tower-solo.json", tower_solo_scenario),
        ("scenario-traversal.json", traversal_scenario),
        ("scenario-auto-leader.json", auto_leader_scenario),
        ("scenario-not-auto-leader.json", not_auto_leader_scenario),
        ("corridor-graph.json", graph_doc),
    ):
        (OUT / name).write_bytes((json.dumps(doc, indent=2) + "\n").encode("utf-8"))

    n_neutral = sum(1 for s in stock if s["area"].startswith("zone.neutral"))
    print(json.dumps({
        "stock": len(stock),
        "neutral": n_neutral,
        "nodes": len(graph_doc["nodes"]),
        "edges": len(graph_doc["edges"]),
        "blueShootPoses": base_scenario["scoringTargets"]["BLUE"]["shootPosesXY"],
        "rungLow": [r(c) for c in rung_low],
    }))


if __name__ == "__main__":
    build()
