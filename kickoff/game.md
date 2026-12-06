# Kickoff

**Selected game:** FIRST Robotics Competition 2026 REBUILT, TU22. The branch uses the kernel at [`8f61601`](https://github.com/ehartye/frc-design-kernel/tree/8f616019e5d189ba1d3036b6bf2dde248942622b). The [native snapshot](https://github.com/ehartye/frc-design-kernel/blob/8f616019e5d189ba1d3036b6bf2dde248942622b/seasons/2026/snapshot.json) identifies the read manual edition and the FE-2026 Rev B field drawing. [Browse the scoring rules](https://ehartye.github.io/frc-design-kernel/rules-browser.html?year=2026&section=scoring).

**Scope:** Regional or district event outside China, qualification match. The selected event IDs, level and kernel revision are in the [six-robot scenario](scenarios/open-depot.json). Both sides use the same native reading. The scenarios bind both DEPOTs, the NEUTRAL ZONE, the HUB openings and 32 fixed obstacles by kernel key. The report takes the AUTO leader as a supplied field-system observation and compares TELEOP under that condition.

### CAD opening and simulation scope

The kernel map pins FIRST’s welded 2026 STEP at SHA-256 `2ad90e42f2c2db0fab5b22bb65aa0851089e414d568d4ebd127624fa230c7671`. The kernel STEP reader resolved all 456 GE-26900 FUEL occurrences. The scenario uses the measured XY centres of the 360 Neutral Zone pieces and 24 pieces in each DEPOT. The simulator places them on the floor at the native piece radius. The simulator stages the other 48 at their measured CHUTE positions and follows the same piece IDs through each native opening and onto the floor. [Kernel field CAD map](https://github.com/ehartye/frc-design-kernel/blob/8f616019e5d189ba1d3036b6bf2dde248942622b/seasons/2026/field/cad.json)

This is the CAD opening. Event crews follow TU22 §6.3.4 and §6.3.4.1, where the Neutral Zone count depends on preloads and the arrangement varies. The native route permits both AUTO and TELEOP. This replay assumes both human players open their gates at 1.00 s, with four FUEL per side released every 0.30 s over six groups. The velocity assumption is 1.15 m/s inward and 0.28 m/s downward at the launch point. Field Lab checks the native opening and simulates flight and rolling from there. The trial models the opening chute stock. It leaves mid-match replenishment, autonomous robot routes and climbs outside the prescribed programs. [2026 game manual and field setup](https://firstfrc.blob.core.windows.net/frc2026/Manual/2026GameManual.pdf#page=43)

| Decision | Native source |
| --- | --- |
| Work in an active scoring period | Manual §6.4 and Table 6-2, with §6.5 for scoring. Use the kernel credit for each crossing. |
| Compare a shared DEPOT lane | Manual §6.3.4 for supply, plus the exact DEPOT and HUB opening copies in the kernel geometry. |
| Treat mass as a budget at Conceptual Design | R103 governs inspection mass and its exclusions. The candidate range is an assumption until weighed. |
| Reserve height below the rule limit | R107 sets a 30-inch total height limit. G413 applies it in the match. Check the complete moving envelope. |
| Keep legality evidence open | The simulation tracks the modeled footprints, pieces and observed events. It leaves any rule claim without a supporting witness open. |

Local health check passed with the released tools, Node 24.19.0 and Python 3.14.10. Review and rerun the study if the native revision, event selection, or modeled reading changes. The kernel supplies the rules and field geometry.
