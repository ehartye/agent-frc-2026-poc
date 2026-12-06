# Strategy decision

**Working decision, 2026-12-05.** Explore a **windowed DEPOT-to-HUB cycle with an assigned lane**. Codex selected this direction for the proof-of-concept branch. A student decision is still due before accepting a design for preliminary work.

Compare the same focal robot (B1) under three roles. The baseline cycles regularly. The windowed role aims to cross during active windows. The support role yields the near approach to B2. Within each context, the other five robot programs, starting poses, stock, referee basis and physical shot assumptions stay fixed.

The comparison uses the [CAD opening inventory](game.md#cad-opening-and-simulation-scope), including all 360 Neutral Zone floor pieces, both DEPOTs and both CHUTEs. Every role uses the same opening arrangement and timed CHUTE releases.

| Context | Steady DEPOT | Windowed DEPOT | Yield to partner |
| --- | ---: | ---: | ---: |
| Lane clear | 4–3 | 6–3 | 0–3 |
| Partner shares the approach | 1–3 | 1–3 | 5–3 |
| Partner joins later from a holding pose | 1–3 | 1–3 | 5–3 |

Scores are Blue–Red paid match points for the modeled match. The [nine-match comparison](role-comparison.json) contains each physical action, referee award and route wait. In the open lane both scoring schedules produced six physical crossings. Their credited values differed with timing. When the partner attempted the same approach, both cycling variants could get stuck. In the yield trials B2 owned the five credited passes. Moving B1 out of the route helped even when the partner entered from a delayed holding pose. Delaying only an acquisition action allows the robot to drive into the approach early, so traffic timing needs a physical waiting position.

## Capability to rehearse

Begin the run with a lane assignment. Drive from the alliance side to the DEPOT, confirm custody, retain the piece through the return and finish aiming in time for a credited crossing. Repeat only if the assigned lane and active window have room. If the partner has the lane, move to the outside holding pose and leave the approach clear. Approach congestion, a missing retained-piece witness, an unacceptable loss of scoring time or a different AUTO leader reopens the corresponding premise.

- [Native acquisition handoff](role-demand.json) records two distinct B1 custody events in the **33–58 s** window. Its 0.08 pieces/s describes that sample.
- [Native scoring handoff](scoring-role-demand.json) records the two associated credited passes. The focal scoring evidence remains open because of other undecided observations. Treat the paid result as an alliance outcome.
- The conceptual trial uses the observed acquisition handoff and tests the complete acquisition-to-release cycle. Use two distinct completed cycles in the same 25-second access window as a trial target. Set any competition-rate requirement separately from competitive match evidence.

Test the lane with another partner before extrapolating. Then measure pickup reliability, retention through turns and actual crossing in a fixed test rig. Loaded voltage, motor choice, shot accuracy and climb capability remain open.
