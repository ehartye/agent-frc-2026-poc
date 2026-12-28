# Detailed Design Handoff — Outpost Banker 1.4

**Preliminary Release:** `1.4` (`Outpost Banker`, successor to superseded `1.3` stepped well pre-`launchPorts`, `1.2` unstepped turret well, `1.1` half-wall baseline, and `1.0` regression)  
**Promoted From:** [`kickoff/concept-selection.json`](../../../kickoff/concept-selection.json) (`outpost-banker`, selected from [`kickoff/results/ranking.json`](../../../kickoff/results/ranking.json) and [`kickoff/concepts/outpost-banker.json`](../../../kickoff/concepts/outpost-banker.json))  
**Controlled Failing Regression:** [`records/regression-1.2-launch-cone.json`](records/regression-1.2-launch-cone.json) (external scratch copy of untouched [`releases/1.2/design.json`](../1.2/design.json) + `cargo.launchPorts` returns `status: "blocked"`, `launchClearanceOk: false`, `-68.23 mm` against `Z = 492 mm` `turret_well_front` on `agent-frc` `v0.196.0` / kernel `ab7d92e`)  
**Superseded Baselines:** [`cad/preliminary-design/releases/1.3/design.json`](../1.3/design.json) (stepped `turret_well` prior to `cargo.launchPorts`), [`cad/preliminary-design/releases/1.2/design.json`](../1.2/design.json) (unstepped `Z = 492 mm` `turret_well_front`), [`cad/preliminary-design/releases/1.1/design.json`](../1.1/design.json) (half-wall containment baseline), and [`cad/preliminary-design/releases/1.0/design.json`](../1.0/design.json)  
**Season & Rules:** `2026` REBUILT (`kickoff/game-selection.json` @ kernel `ab7d92e31b8e162b8d999fc1d3d93aa4bbfcbf62`, `cad/preliminary-design/requirements.json`)  

## 1. Verified Architecture & North Star Scorecard

| Metric / Premise | North Star Target | Preliminary 1.4 Result | Status |
|---|---|---|---|
| Frame footprint (`cad/frame-profile.json`) | `<= 671 x 671 mm` (rear chamfers `67.1 mm`) | `671.0 x 671.0 mm` | Within |
| Stowed / max operating height (`TRENCH`) | `<= 500 mm` | `<= 495 mm` stowed & operating (`hopper_wall` `Z = 492 mm < 500 mm`) | Within |
| Max horizontal extension beyond frame | `<= 250 mm` | `<= 250 mm` | Within |
| FUEL storage capacity & discrete packing | `>= 24` pieces (`bayContainmentOk = true`) | `24` discrete `150.114 mm` spheres (`packedGridCount = 26 >= 24`, `0.1327 m^3` clear bay) | Pass |
| First-class launch-cone self-clearance (`cargo.launchPorts`) | `>= 0.0 mm` (`ignoreGroups` audited to `mechanism`) | `hub_turret_launcher` `12.61 mm` min clearance vs `turret_well_front` (`Z = 378 mm`, `yaw = 0.0 deg`, `elev = 55.0 deg`, `75` rays / `8,044` samples, `ignoreAuditOk = true`) | Pass |
| Full-load payload & drive mass accounting | `5.16 kg` (`24 x 0.215 kg`), stationary on `structure` | `5.16 kg` `fuel_payload` (`carriedBy: "structure"`), `swerve_drive.movingKg = 44.76 kg` (`39.60 kg` dry) | Pass |
| Total robot mass (`massKg` premise & `R103`/`R408`) | `<= 48.0 kg` (`R103 <= 52.16 kg`, `R408 <= 61.23 kg`) | `44.76 kg` (`[42.32, 47.20] kg`) | Within |
| Loaded bus floor (`minBusV = 9.0 V`) | `>= 9.0 V` | `>= 10.77 V` across all motions | Pass |
| Attachment & clearances (`1 mm` reserve) | `0` floating, `0` closer pairs | `0` floating, `0` pairs closer | Pass |

## 2. Physics Trials & Mechanical Adjustments

- **`floor_acquire` (planar, covered by `intake_roller_slot` `+/-4 mm` across all 17 parameter brackets, half-step agrees, unpowered control rejected):** Verified over-bumper acquisition (`105 deg` deploy around `[325, 0, 218] mm`) sweeping `150.114 mm` FUEL over the `190 mm` continuous front bumper into the `Z = 120 mm` hopper floor.
- **`intake_roller_slot` (`+/-4 mm` slotted bearing block):** Both ends (`-4 mm`, `+4 mm`) measured against the `1 mm` clearance reserve (`0` closer pairs across all poses and motions). Preserve this `+/-4 mm` bearing-block adjustment in Fusion detailed CAD.
- **`corral_bank_planar` (planar) & `corral_bank` (3D MuJoCo) (`17/17` inputs held, half-step agrees, low-speed control rejected):** Verified front low-release Corral banker (`9.5 deg` tilt around `[230, 0, 392] mm`, `44 mm` OD kicker roller at `4.0 m/s`) ejecting FUEL over the `190 mm` front bumper through the `812.8 x 177.8 mm` (`47.75-225.55 mm` above carpet) `OUTPOST` bottom opening into `CORRAL`.

## 3. Reserved Interfaces & Detailed CAD Carry-Overs

1. **Frame, Lowered Battery Pocket & Bumpers:** Keep `671 x 671 mm` rear-chamfered `6061-T6` frame perimeter (`63 mm` belly pan clearance, lowered `Z = 38..114 mm` battery pocket under `Z = 120 mm` hopper floor), four low-profile corner swerve modules (`4 x L2` Kraken X60), and six mitered `80 mm` deep x `127 mm` tall alliance-blue bumper segments.
2. **Full-Height Enclosed Hopper & Stepped `turret_well`:** Preserve `Z = 492 mm` perimeter containment walls (`hopper_wall_l/r`, `hopper_wall_rear`, `hopper_wall_front_l/r/top`) and stepped rear `turret_well` shroud (`turret_well_front` `Z = 378 mm`, `turret_well_l/r` `Z = 456 mm` forward of `X = -215 mm`, isolating the turret from all 24 stored FUEL spheres while preserving `>= 12.61 mm` launch clearance). Note: `launchSpeedMps: [5.0, 10.5]` checks `v_min = 5.0 m/s` gravity drop; verify overhead clearance at `v_max = 10.5 m/s` in Fusion detailed CAD too.
3. **Reserved Motion Envelopes:** Maintain the swept volumes for `intake` (`[325, 0, 218] mm`, `0..105 deg`), `corral_banker` (`[230, 0, 392] mm`, `0..9.5 deg`), `turret` (`[-230, 0, 326] mm`, `+/-35 deg`), and `hood` (`[-230, 0, 404] mm`, `-18..+5 deg`), plus vertical-forward withdrawal (`service_intake`) for pit roller swap.
4. **Bench Verification Carried Forward (`turret-hub-spinup-bench`):** Verify on the physical turret prototype that first-pass HUB entry ratio at `3.2 m` after `450 ms` recovery meets `>= 0.90` (fail `<= 0.70`).
