# Preliminary Design Handoff: Trench Drum

- **Handoff ID:** `ph-2-0-7d30a4d807`
- **Mode:** `promoted`
- **Preliminary Release:** `2.0`
- **Issue:** `trench-drum-2.0`
- **Gate Verdict:** `layout-checked`
- **Upstream Concept Handoff:** `ch-trench-drum-78d8732112`

## Envelope & Datums (mm)
- pose: stowed
- posesChecked: stowed,intake_deployed
- stowedHeightMm: 494
- maxHeightMm: 494
- frameLengthMm: 671
- frameWidthMm: 671
- bumperLengthMm: 831
- bumperWidthMm: 831
- maxReachMm: 249.522
- stowedBoundsMm: -415.5,-415.5,0,487.3,415.5,494
- maxBoundsMm: -415.5,-415.5,0,585.022,415.5,494

## Motion Contract
- Motions (5): acquire, transfer, deliver_hub, park, service_intake
- Mission Cases: 2
- Displaced Control: bumper_front vs intake_arm_l during acquire

## Bench Tests
- **drum-volley-recovery-bench**: 26-FUEL continuous volley HUB entry ratio at 2.0 m standoff and 12.5 FUEL/s feed rate (pass 0.88, fail 0.7 ratio)

## First Work Items
- **Plan and run bench test: drum-volley-recovery-bench**: 26-FUEL continuous volley HUB entry ratio at 2.0 m standoff and 12.5 FUEL/s feed rate (pass 0.88, fail 0.7 ratio)
