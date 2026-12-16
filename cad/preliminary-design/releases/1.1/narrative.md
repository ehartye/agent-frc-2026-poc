# Outpost Banker 1.1 — Strategic Narrative & Architectural Scope

## Role & Concept of Operations

Promoted from right-sized conceptual candidate **`outpost-banker`** (`#3` overall in `kickoff/results/ranking.json` at `+40.08` mean margin, `+65.50` regional, `3.583` mean RP; `#5` in 3D solo scoring at `+107.33` in `kickoff/results/solo-scoring.json` with `18/18` Strict QC pass). Successor revision `1.1` resolves all three `Outpost Banker 1.0` packaging, internal clearance, and cargo-mass defects while preserving `cad/preliminary-design/releases/1.0/design.json` as the controlled failing regression baseline.

1. **TRENCH-legal all match (`<= 500 mm` height):** Rear-chamfered `671 x 671 mm` swerve chassis (`63 mm` R405 ground clearance) stays strictly at `494.99 mm <= 500 mm` in every stowed, intake-deployed, aimed, and banking pose, clearing both `TRENCH` portals (`565.15 mm`).
2. **Clear internal hopper & 24-FUEL volumetric capacity:** Raising `turret_bridge` (`z = 316-330 mm`) creates a `156.0 mm` vertical throat above `hopper_floor` (`z = 160 mm`, `+5.89 mm` clear above `150.114 mm` FUEL diameter), giving `0.0789 m^3` clear bay volume (`packedCapacityEstimate = 24` FUEL) with `+1.744 mm` minimum swept-sphere passage clearance and `5.16 kg` full-load `fuel_payload` mass (`44.76 kg` loaded `swerve_drive.movingKg` (`39.60 kg` dry)`).
3. **Fast floor FUEL acquisition (`0.16 s/FUEL`):** Full-width (`600 mm` active roller) over-bumper pivoting intake sweeps `150.1 mm` FUEL balls over the `190 mm` continuous front bumper (`floor_acquire` `17/17`).
4. **Closed-window CORRAL banking (`0.12 s/FUEL`, `0.25-0.55 m` standoff):** Front low-release banker ejects FUEL over the front bumper through the `812.8 x 177.8 mm` (`47.75-225.55 mm` above floor) `OUTPOST` bottom opening into `thing.corral` (`corral_bank_planar` and 3D MuJoCo `corral_bank` `17/17`).
5. **Active-window HUB scoring (`0.10 s/FUEL`):** Compact limited-sweep (`+/-35 deg`) turret with adjustable hood launches FUEL into `thing.hub-opening`.
6. **Endgame & climbing fallback:** Consistent with `outpost-banker` (`climb: none`), endgame climbing is out of scope.
