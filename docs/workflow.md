# Project workflow

| Agent FRC skill | Project output | Supporting evidence |
| --- | --- | --- |
| frc-project-setup | [README](../README.md), `project-layout.json`, `AGENTS.md` | `project-layout.mjs check` |
| frc-season-meta | [`kickoff/strategy.md`](../kickoff/strategy.md) | `kickoff/proposals/`, `kickoff/results/roles.*`, `kickoff/results/meta-discover.*` |
| frc-conceptual-design | [`kickoff/conceptual-design.md`](../kickoff/conceptual-design.md) | `kickoff/concepts/` (and `checks/`), `kickoff/studies/`, `kickoff/results/` |

Preliminary design has not started: it waits for the team's `concept:select`.

The field, cast and studies are generated, so rerun the scripts in `scripts/` rather than editing their
output (see the README):

- `build_kickoff_2026.py` writes `kickoff/field/`.
- `write_concepts_2026.py` writes `kickoff/concepts/` and `kickoff/behaviors/cycler-full*.json`.
- `write_studies_2026.py` writes `kickoff/studies/`.
