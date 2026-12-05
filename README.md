# 2026 REBUILT proof of concept

This branch starts a fresh project and carries it through the first conceptual design comparison. The working role is to cycle FUEL from the DEPOT into the HUB during a credited window when the alliance gives this robot the lane. If a partner has that assignment, clear its approach.

- [Kickoff and the selected rules](kickoff/game.md)
- [Strategy decision and matched cases](kickoff/strategy.md)
- [Concept of operations and candidate comparison](kickoff/conops.md)
- [Project workflow and evidence](docs/workflow.md)

Use Node 22 or later and Python 3.14 or later. Prepare the game runtime at the revision in the [team scenario](kickoff/scenarios/open-depot.json), then pass that scenario to the installed Kickoff Field Lab. The project records trial conditions, physical assumptions and evidence. The kernel owns the game snapshot and field geometry.
