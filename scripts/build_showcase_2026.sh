#!/usr/bin/env bash
# Rebuild the git-ignored conceptual design showcase (artifacts/showcase) from the committed results.
# Needs FRC_GAME_RUNTIME (the private runtime) and AGENT_FRC_PLUGIN (the Agent FRC 0.174.0 plugin root).
# Replays: each candidate in B1 on its best regional seed from kickoff/results/ranking.json (about 66 MB).
# Serve: node "$AGENT_FRC_PLUGIN/scripts/showcase-serve.mjs" --dir artifacts/showcase --port 8026 --host 0.0.0.0
set -euo pipefail
: "${FRC_GAME_RUNTIME:?set FRC_GAME_RUNTIME}" "${AGENT_FRC_PLUGIN:?set AGENT_FRC_PLUGIN}"
P="$AGENT_FRC_PLUGIN"; R=artifacts/showcase-replays
rm -rf "$R" artifacts/showcase
pack() {
  node "$P/scripts/concept-rehearsal.mjs" match --scenario kickoff/field/scenario.json --mode kinematic --seed "$3" \
    --swap-bot "B1=kickoff/concepts/$1.json" --swap-behavior B1=kickoff/behaviors/cycler-full.json \
    --pack-viewer "$R" ${4:-} --run-id "$1-s$3" --run-title "$2 in B1 (regional, seed $3)" \
    --why "Best regional seed for $2 in the native ranking study" --season-label "REBUILT 2026 conceptual design" \
    --caption "B1 is the $2 concept; the other five robots are seeded median cyclers. Kinematic tier, Agent FRC 0.174.0, kernel bb374cc." >/dev/null
}
pack trench-drum "trench-drum v2" 3
pack bump-hopper "bump-hopper" 2 --append
pack trench-turret "trench-turret" 3 --append
args=()
for s in ranking break-even partners bump-speed; do args+=(--study "kickoff/results/$s.json" --study-page "kickoff/results/$s.html"); done
node "$P/scripts/concept-showcase.mjs" --replays "$R" --out artifacts/showcase "${args[@]}" \
  --study-page kickoff/results/roles.html --title "REBUILT 2026 conceptual design (Agent FRC 0.174.0)"
