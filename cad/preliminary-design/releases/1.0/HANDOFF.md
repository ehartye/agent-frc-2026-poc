# Detailed Design Handoff — Outpost Banker 1.0

**Preliminary Release:** `1.0` (`Outpost Banker`)  
**Promoted From:** `kickoff/concept-selection.json` (`#1 outpost-banker`)  
**Season & Rules:** `2026` REBUILT (`kickoff/game-selection.json`, `cad/preliminary-design/requirements.json`)  

## 1. Verified Architecture & North Star Scorecard

| Metric / Premise | North Star Target | Preliminary 1.0 Result | Status |
|---|---|---|---|
| Frame footprint (`cad/frame-profile.json`) | `<= 671 x 671 mm` (rear chamfers `67.1 mm`) | `671.0 x 671.0 mm` | Within |
| Stowed / max operating height (`TRENCH`) | `<= 500 mm` | `482.9 mm` stowed / `486.60 mm` max | Within |
| Max horizontal extension beyond frame | `<= 250 mm` | `249.52 mm` | Within |
| Total robot mass (excl. battery/bumpers/tag) | `<= 48.0 kg` (`limit.r103` / `limit.r408`) | `45.115 kg` (`[42.85, 47.53] kg`) | Within (`+13.96 kg` / `+19.93 kg`) |
| Loaded bus floor (`minBusV = 9.0 V`) | `>= 9.0 V` | `>= 10.59 V` across all motions | Pass |
| Attachment & clearances (`1 mm` reserve) | `0` floating, `0` closer pairs | `0` floating, `0` pairs closer | Pass |

## 2. Physics Trials & Mechanical Adjustments

- **`floor_acquire` (planar, `17/17` inputs held, half-step agrees, unpowered control rejected):** Verified over-bumper acquisition (`105 deg` deploy around `[325, 0, 218] mm`, `46 mm` OD outer compliance roller + `40 mm` OD upper transfer roller + 2-segment lead-in scoop) sweeping `150.114 mm` FUEL over the `190 mm` continuous front bumper.
- **`intake_roller_slot` (`+/-4 mm` slotted bearing block):** Both ends (`-4 mm`, `+4 mm`) measured against the `1 mm` clearance reserve (`0` closer pairs across all poses and motions). Preserve this `+/-4 mm` bearing-block adjustment in Fusion detailed CAD to tune compression against `18-30 kN/m` urethane roller compliance.
- **`corral_bank_planar` (planar) & `corral_bank` (3D MuJoCo) (`17/17` inputs held, half-step agrees, low-speed control rejected):** Verified front low-release Corral banker (`9.5 deg` tilt around `[230, 0, 392] mm`, `44 mm` OD kicker roller) ejecting FUEL over the `190 mm` front bumper through the `812.8 x 177.8 mm` (`47.75-225.55 mm` above carpet) `OUTPOST` bottom opening into `CORRAL`.

## 3. Reserved Interfaces & Detailed CAD Carry-Overs

1. **Frame & Bumpers:** Keep `671 x 671 mm` rear-chamfered `6061-T6` frame perimeter (`63 mm` belly pan clearance), four corner swerve modules (`4 x L2` Kraken X60), and six mitered `80 mm` deep x `127 mm` tall alliance-blue bumper segments.
2. **Reserved Motion Envelopes:** Maintain the swept volumes for `intake` (`[325, 0, 218] mm`, `0..105 deg`), `corral_banker` (`[230, 0, 392] mm`, `0..9.5 deg`), `turret` (`[-85, 0, 295] mm`, `+/-35 deg`), and `hood` (`[-85, 0, 385] mm`, `-18..+5 deg`), plus vertical-forward withdrawal (`service_intake`) for pit roller swap.
3. **Bench Verification Carried Forward (`turret-hub-spinup-bench`):** Verify on the physical turret prototype that first-pass HUB entry ratio at `3.2 m` after `450 ms` recovery meets `>= 0.90` (fail `<= 0.70`).
