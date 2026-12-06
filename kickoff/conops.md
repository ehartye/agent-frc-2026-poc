# Concept of operations

**Working role:** B1 uses the assigned DEPOT lane and scores during its active window. The reference window is the one in the [acquisition handoff](role-demand.json). The [strategy brief](strategy.md) defines the partner-yield decision.

1. Start on the alliance side with an empty two-piece buffer. Establish lane ownership before entering the approach.
2. Approach the assigned DEPOT copy and capture one piece through the front input. Require a custody observation before treating the next operation as a cycle. Hold the piece through the return and heading change.
3. Stop at the shared release pose. Aim by turning the chassis and use the selected output face to send the piece across the native opening. Check the crossing separately from referee credit.
4. Return for the second pickup if the same lane is free and the active window can accommodate the full cycle. Wait outside the approach if a partner has the lane. Grounding and lane clearance come from the modeled scenario; sensor choice and drivetrain hardware stay open.

| Candidate | Function allocation | First deciding observation |
| --- | --- | --- |
| [Same face](concepts/same-face.json) | Ground intake and stationary release share the front face with a short internal path. | Measure the stop, turn, aim and reacquisition time with a held piece. |
| [Opposed faces](concepts/opposed-face.json) | Front ground intake feeds a rear release. The chassis aims with a smaller turn. | Measure custody through the longer transfer and check access to the path for jam recovery. |

Both candidates use the same chassis envelope and swerve assumptions, workload caps, game context and stock. Their port positions and internal transfer assumptions differ. The [paired native study](concept-study.json) varies acquisition dwell with the same three field contexts. The [result](concept-results.json) includes the official limit screen and any open findings.

The replay uses the [CAD opening and matched CHUTE releases](game.md#cad-opening-and-simulation-scope) in every context. Each of the twelve runs tracked all 48 staged FUEL through the openings onto the floor. The DEPOT programs never attempted a CHUTE pickup, and the paid score stayed the same in every matched case. A separate pickup check confirmed a robot could acquire a released piece. A role that collects from the CHUTE needs its own matched comparison.

| Context | Same face | Opposed faces |
| --- | ---: | ---: |
| Lane clear | 2–3 | 2–3 |
| Partner shares the approach | 6–3 | 6–3 |
| Partner joins later from a holding pose | 6–3 | 6–3 |

These are paid alliance scores, Blue–Red, with the nominal 0.5 s pickup dwell. Both candidates complete two focal cycles with the lane clear. In the shared-lane case, B1 earns one credited crossing and B2 resumes its cycles with either layout. At the 1.2 s pickup dwell, both layouts block B2 and finish the shared-lane case 3–3. The nominal results tie across all three contexts. The report orders the tie by candidate ID.

In a controlled check of the same-face shared-lane case, restoring the earlier generated DEPOT positions brought back the 3–3 result with the midfield stock and full obstacles still present. Restoring only the earlier obstacle set preserved the 6–3 result. This comparison is sensitive to the initial DEPOT arrangement and pickup timing.

Keep both candidates open. The deciding test is two robots approaching the DEPOT together, including a late pickup that forces the focal robot to leave the route without a second shot. Check exactly when the partner can move again and whether cargo stays controlled through a fast turn or a longer transfer.

The 86.25–109.25 lb budget uses the R103 inspection accounting scope. The rerun uses a 28.7-inch stowed body and a 29.5-inch maximum envelope after the native referee rejected the first draft under G413 and R107. Dimensions, timing, release velocity and reliability inputs are assumptions. The planar model serializes actions and computes drag-free flight. Measure power, retention and shot reliability in physical tests. Preliminary Design starts after the student selects a concept.
