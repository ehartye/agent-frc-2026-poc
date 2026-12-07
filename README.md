# REBUILT 2026 robot project

A design-first FRC project for the 2026 game REBUILT, built with Agent FRC 0.165.0 on the native rules kernel `frc-design-kernel` `dbf91e7`.

**Where it stands:** conceptual design. Three robot concepts are ready for the team's selection.

- [Strategy brief (provisional role)](kickoff/strategy.md)
- [Conceptual design: three candidates, their evidence and next tests](kickoff/conceptual-design.md)
- [Workflow index](docs/workflow.md)

## Rebuild the Kickoff inputs

With the game runtime that Agent FRC prepares (`setup:check -- --task game-model --prepare-game-runtime`), run from the project root:

```sh
<prepared runtime python> scripts/build_kickoff_2026.py
```

It copies the kernel's 2026 snapshot and field into `kickoff/game/2026/` and writes the corridor graph, the FUEL stock and both rehearsal scenarios.
