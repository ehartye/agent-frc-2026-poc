#!/usr/bin/env bash
# Regenerate 2026 project field, concept, and study inputs and run kernel-level validation checks.
# External study execution, 3D replay packing, and showcase HTML generation are invoked by the coding agent
# outside this repository (project files never invoke plugin scripts or reference plugin paths/variables).
set -euo pipefail
PY="${PYTHON:-python}"

"$PY" scripts/build_kickoff_2026.py
"$PY" scripts/write_concepts_2026.py
"$PY" scripts/write_studies_2026.py roles ranking break_even bump_speed partners solo_scoring tower_climb_levels human_routes scoring_windows_rp

"$PY" - <<'PY'
import json
from pathlib import Path
from frc_design_kernel.trials.corridor_compiler import validate_corridor_graph
from frc_design_kernel.trials.corridor_nav import BotEnvelope, load_corridor_graph

for name in ("kickoff/field/corridor-graph.json", "kickoff/seeded-cast/corridor-graph.json"):
    g = load_corridor_graph(json.loads(Path(name).read_text(encoding="utf-8")))
    for label, h in (("trench-0.50m", 0.50), ("tall-0.75m", 0.75)):
        rep = validate_corridor_graph(g, BotEnvelope(0.84, h, 0.063, 25.0, 4.5), margin_m=0.02)
        assert rep.valid, f"{name} ({label}) invalid: disconnected={rep.disconnected_nodes} blocked={rep.blocked_edges} ramp={rep.ramp_issues}"
print("corridor-graph validation passed for both 2026 field and seeded-cast")
PY
