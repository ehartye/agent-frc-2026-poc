# Preliminary Design Handoff: Outpost Banker

- **Handoff ID:** `ph-1-4-96143c13a7`
- **Mode:** `promoted`
- **Preliminary Release:** `1.4`
- **Issue:** `outpost-banker-1.4`
- **Gate Verdict:** `layout-checked`

## Envelope & Datums (mm)
- pose: stowed
- posesChecked: stowed,intake_deployed,aimed_hub,bank_corral
- stowedHeightMm: 492
- maxHeightMm: 494.214
- frameLengthMm: 671
- frameWidthMm: 671
- bumperLengthMm: 831
- bumperWidthMm: 831
- maxReachMm: 249.522
- stowedBoundsMm: -415.5,-415.5,0,487.3,415.5,492
- maxBoundsMm: -415.5,-415.5,0,585.022,415.5,494.214

## Motion Contract
- Motions (6): acquire, transfer, deliver_hub, bank_corral, park, service_intake
- Mission Cases: 2
- Displaced Control: bumper_front vs intake_arm_l during acquire

## Bench Tests
- **turret-hub-spinup-bench**: First-pass HUB entry ratio at 3.2 m range after 450 ms recovery (pass 0.9, fail 0.7 ratio)

## First Work Items
- **Plan and run bench test: turret-hub-spinup-bench**: First-pass HUB entry ratio at 3.2 m range after 450 ms recovery (pass 0.9, fail 0.7 ratio)
