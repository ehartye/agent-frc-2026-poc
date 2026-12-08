#!/usr/bin/env bash
# Rebuild the conceptual design showcase in docs/showcase/.
# Needs FRC_GAME_RUNTIME, PYTHONPATH=<repo>/scripts/kernel_shim and AGENT_FRC_PLUGIN set as in the README.
# The packed replays (about 23 MB each) are git-ignored; this regenerates them (about 4 minutes, in parallel).
# The stills in docs/showcase/media are overhead screenshots of each replay at 61.8 s (frame 618 of 1670).
set -euo pipefail
P="${AGENT_FRC_PLUGIN:?set AGENT_FRC_PLUGIN to the Agent FRC plugin root}"
CAV="Kinematic tier, Agent FRC 0.169.0, kernel 8bd82df plus the project credit-lead shim. Field obstacles off (BUMPS would be walls); HUB and TOWER blocked in the corridor graph; BUMP speed factor 0.6 assumed. Regional context, seed 1, 167 s so the TOWER is assessed. Concept numbers are premises, not measurements."
run() {
  node "$P/scripts/concept-rehearsal.mjs" match --scenario kickoff/field/scenario.json --mode kinematic \
    --swap-bot "B1=kickoff/concepts/$1.json" --swap-behavior B1=kickoff/behaviors/hopper-cycler-no-climb.json \
    --seed 1 --seconds 167 --season-label "REBUILT 2026 · $2 in B1" --caption "$2 in B1 (BLUE). $CAV" \
    --pack-viewer "docs/showcase/replays/$1" > /dev/null
}
run trench-drum "trench-drum v2" & run bump-hopper "bump-hopper (climb skipped)" & run trench-turret "trench-turret v2" & wait
node "$P/scripts/robot-highlights.mjs" highlights.json docs/showcase/concepts
echo "Serve with: python -m http.server 8026 --bind 0.0.0.0 --directory docs/showcase"
