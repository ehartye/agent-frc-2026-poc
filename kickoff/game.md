# Kickoff

**Selected game:** FIRST Robotics Competition 2026 REBUILT, TU22. The branch uses the kernel at [`8f61601`](https://github.com/ehartye/frc-design-kernel/tree/8f616019e5d189ba1d3036b6bf2dde248942622b). The [native snapshot](https://github.com/ehartye/frc-design-kernel/blob/8f616019e5d189ba1d3036b6bf2dde248942622b/seasons/2026/snapshot.json) identifies the read manual edition and the FE-2026 Rev B field drawing. [Browse the scoring rules](https://ehartye.github.io/frc-design-kernel/rules-browser.html?year=2026&section=scoring).

**Scope:** Regional or district event outside China, qualification match. The selected event IDs, level and kernel revision are in the [six-robot scenario](scenarios/open-depot.json). Both sides use the same native reading. The scenarios bind their own DEPOT copies, the HUB openings, floor and obstacles by kernel key. The trials model selected DEPOT stock and routes. The report takes the AUTO leader as a supplied field-system observation and compares TELEOP under that condition.

| Decision | Native source |
| --- | --- |
| Work in an active scoring period | Manual §6.4 and Table 6-2, with §6.5 for scoring. Use the kernel credit for each crossing. |
| Compare a shared DEPOT lane | Manual §6.3.4 for supply, plus the exact DEPOT and HUB opening copies in the kernel geometry. |
| Treat mass as a budget at Conceptual Design | R103 governs inspection mass and its exclusions. The candidate range is an assumption until weighed. |
| Reserve height below the rule limit | R107 sets a 30-inch total height limit. G413 applies it in the match. Check the complete moving envelope. |
| Keep legality evidence open | The simulation tracks the modeled footprints, pieces and observed events. It leaves any rule claim without a supporting witness open. |

Local health check passed with the released tools, Node 24.19.0 and Python 3.14.10. Review and rerun the study if the native revision, event selection, or modeled reading changes. The kernel supplies the rules and field geometry.
