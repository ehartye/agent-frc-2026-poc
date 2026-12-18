# 2026 REBUILT Conceptual Design: Candidate Pool & Evaluation

Season `2026` REBUILT conceptual design review for team and student inspection. **Team selection recorded: `outpost-banker`** ([`concept-selection.json`](concept-selection.json)), promoted to effective Preliminary Design **`Outpost Banker 1.1`** ([review](../docs/preliminary-design/index.html), [handoff](../cad/preliminary-design/releases/1.1/HANDOFF.md)); [`Outpost Banker 1.0`](../cad/preliminary-design/releases/1.0/design.json) is retained untouched as the controlled failing regression baseline.

---

## 1. Concept of Operations (ConOps)

- **Chosen role:** **independent high-volume HUB scorer** ([`strategy.md`](strategy.md)), optionally paired with multi-stage `TOWER` climbing (`AUTO LEVEL 1`, `TELEOP LEVEL 2`, or `TELEOP LEVEL 3`) or closed-window `CORRAL` banking (`route.robot-to-corral`).
- **Match & shift timing (`166 s` simulation / `160 s` active clock):**
  - `AUTO` (`0–20 s`): score preload (`8 FUEL`) plus neutral-zone/depot bursts (or optional `AUTO LEVEL 1` latch + TELEOP unlatch on `trench-climber-l3`) to compete for the `AUTO` leader advantage.
  - `TRANSITION SHIFT` (`20–30 s`): both `HUB`s active.
  - Alternating `25 s` shifts (`SHIFTS 1–4`): only one alliance's `HUB` pays per shift (`SHIFTS 2 & 4` for the `AUTO` leader; `SHIFTS 1 & 3` for the trailing alliance). Scoring into an inactive `HUB` earns `0` points and does not count toward `ENERGIZED RP` (`100` FUEL) or `SUPERCHARGED RP` (`360` FUEL).
  - `END GAME` (`130–160 s`): both `HUB`s active, with final `TOWER` dock/climb window (`start_remaining_s`: `13.0–17.5 s`).
- **Piece lifecycle:**
  1. **Floor acquisition (`front`, `0.00–0.25 m`):** fast full-width over-bumper intake (`0.16–0.25 s/FUEL`) without stopping (`requiresStop: false`).
  2. **Hopper buffer (`22–40 FUEL`, right-sized to envelope bounds):** [`behaviors/cycler-full.json`](behaviors/cycler-full.json) sets `fill_target: 200` and `min_batch: 200` (clamped by robot capacity) so robots collect through closed windows rather than dumping prematurely. Every concept capacity satisfies the volumetric envelope screen (`realisticMax = 27` for `0.671 x 0.671 x 0.50 m`, `24` for `0.671 x 0.600 x 0.50 m`, `40` for `0.671 x 0.671 x 0.70 m`).
  3. **Closed-window staging & fallbacks:** `score_target` uses `when_closed: "defer"` with `stage_lead_s: 2.5 s` to pre-stage before a `HUB` opens. While the `HUB` is closed (`min_next_window_s`), robots run opportunistic `ferry_stock`, optional `bank_stock` into `thing.corral` ([`behaviors/banker-corral.json`](behaviors/banker-corral.json)), or closed-window `defend_zone` shadow defense (`pin_margin_frac: 0.78`).
  4. **Active-window ranged HUB launch:** high-cadence unload (`0.08–0.12 s/FUEL` stationary, or `0.20 s/FUEL` moving turret up to `3.0 m/s`) aiming into `thing.hub-opening`.
  5. **Endgame TOWER dock/climb:** optional R107-compliant single- or multi-stage rung climb (`LEVEL 1` `10 pts`, `LEVEL 2` `20 pts`, `LEVEL 3` `30 pts`, or `AUTO L1 + TELEOP L3` `45 pts`) to push alliance `TOWER` totals toward `TRAVERSAL RP` (`>= 50` pts).

---

## 2. First-Principles Candidate Pool & Trade-Offs

Starting from the four 2026 scoring-opportunity foundations—corridor clearance & burst throughput (`solo-scoring`), staged rung height & `AUTO L1` (`tower-climb-levels`), OUTPOST/CORRAL delivery routes (`human-routes`), and `25 s` HUB shift timing & RP thresholds (`scoring-windows-rp`)—the team's active pool evaluates **five distinct robot architectures** against the seeded `median-reference`:

- **Included candidates:**
  1. **`outpost-banker`** ([`concepts/outpost-banker.json`](concepts/outpost-banker.json)): Fast `4.9 m/s` TRENCH-legal (`0.50 m`) chassis, `24-FUEL` hopper (`<= 27` envelope bound), `0.16 s/FUEL` intake, `0.10 s/FUEL` shooter with `±35°` trim, and a front low-release `CORRAL` banking port (`0.08–0.22 m`).
  2. **`trench-drum`** ([`concepts/trench-drum.json`](concepts/trench-drum.json), [`behaviors/cycler-full.json`](behaviors/cycler-full.json)): Low `0.50 m` TRENCH-legal frame, `4.8 m/s`, `27-FUEL` full-length hopper (`27` envelope bound), fixed `65°` hood drum shooter at `0.08 s/FUEL` (`~12.5 FUEL/s`), no turret, no climb. Pure throughput benchmark.
  3. **`trench-climber-l3`** ([`concepts/trench-climber-l3.json`](concepts/trench-climber-l3.json), [`behaviors/cycler-l3-climb.json`](behaviors/cycler-l3-climb.json)): Narrow `0.60 m` TRENCH-legal (`0.50 m` stowed) chassis, `22-FUEL` hopper (`<= 24` envelope bound), `0.10 s/FUEL` shooter with `±35°` trim, and an R107-compliant 3-stage telescoping climber (`maxHeight = 0.75 m <= 0.762 m`, `reachHeight = 0.74 m`, `4.5 s` climb) supporting `TELEOP L3` (`30 pts`).
  4. **`bump-hopper-l2`** ([`concepts/bump-hopper-l2.json`](concepts/bump-hopper-l2.json), [`behaviors/cycler-l2-climb.json`](behaviors/cycler-l2-climb.json)): Tall `0.70 m` BUMPS-only hopper (`38 FUEL <= 40` envelope bound, `0.12 s/FUEL` adjustable hood with `±25°` trim) paired with an R107-compliant 2-stage `TELEOP L2` climber (`20 pts`, `4.0 s`).
  5. **`trench-turret`** ([`concepts/trench-turret.json`](concepts/trench-turret.json), [`behaviors/cycler-full.json`](behaviors/cycler-full.json)): Low `0.50 m` TRENCH-legal `24-FUEL` chassis (`<= 27` envelope bound) with a full `±180°` turret firing while moving (`<= 3.0 m/s`, `0.20 s/FUEL`, `0.80` moving accuracy), trading peak cadence for aim-free mobility.
  6. **`median-reference`** (`seeded-cast/bots/median-cycler.json`, [`behaviors/cycler-full-climb.json`](behaviors/cycler-full-climb.json)): Seeded `17-FUEL` turret + `LEVEL 1` reference bot.
- **Pruned & consolidated variants:**
  - **`trench-drum-v1` removed:** consolidated into `27-FUEL` `trench-drum`.
  - **`bump-hopper` (`LEVEL 1`, `40 FUEL`):** retained in [`concepts/bump-hopper.json`](concepts/bump-hopper.json) as the `L1` climb reference (`40 <= 40` envelope bound).

All six concept files pass `concept:check` ([`concepts/checks/`](concepts/checks/), `6/6` `valid: true, feasible: true`). Every geometry, mass, cadence, accuracy, and climb parameter below is labelled `assumed` in the concept JSONs and should be verified on prototypes first.

| Parameter | `outpost-banker` | `trench-drum` | `trench-climber-l3` | `bump-hopper-l2` | `trench-turret` | `median-reference` |
| --- | --- | --- | --- | --- | --- | --- |
| Frame (`L × W`, `m`) | `0.671 × 0.671` | `0.671 × 0.671` | `0.671 × 0.600` | `0.671 × 0.671` | `0.671 × 0.671` | `0.671 × 0.671` |
| Stowed / Max height (`m`) | `0.50 / 0.50` (TRENCH) | `0.50 / 0.50` (TRENCH) | `0.50 / 0.75` (TRENCH stowed) | `0.70 / 0.75` (BUMPS only) | `0.50 / 0.50` (TRENCH) | `0.50 / 0.75` (TRENCH stowed) |
| Ground clearance (`m`) | `0.063` (R405-legal) | `0.063` (R405-legal) | `0.063` (R405-legal) | `0.063` (R405-legal) | `0.063` (R405-legal) | `0.063` (R405-legal) |
| Mass range (`kg`, assumed) | `43–48` | `42–47` | `47–51` | `49–52` | `46–51` | `42.8–48.0` |
| Top speed / accel | `4.9 m/s`, `5.0 m/s²` | `4.8 m/s`, `4.5 m/s²` | `4.6 m/s`, `4.5 m/s²` | `4.4 m/s`, `4.5 m/s²` | `4.4 m/s`, `4.5 m/s²` | `4.4 m/s`, `4.5 m/s²` |
| FUEL capacity (assumed / `realisticMax`) | **`24`** / `27` | **`27`** / `27` | **`22`** / `24` | **`38`** / `40` | **`24`** / `27` | `17` / `27` |
| Intake (`width`, cadence) | `0.62 m`, `0.16 s/FUEL` | `0.62 m`, `0.20 s/FUEL` | `0.62 m`, `0.20 s/FUEL` | `0.55 m`, `0.25 s/FUEL` | `0.62 m`, `0.20 s/FUEL` | `0.55 m`, `0.30 s/FUEL` |
| Shooter (`s/FUEL`, stop?) | `0.10 s` (stop) | `0.08 s` (stop) | `0.10 s` (stop) | `0.12 s` (stop) | `0.20 s` (moving `<= 3.0 m/s`) | `0.25 s` (moving `<= 2.5 m/s`) |
| Accuracy (stat / move) | `0.88` / — | `0.88` / — | `0.90` / — | `0.90` / — | `0.88` / `0.80` | `0.85` / `0.78` |
| Turret & Hood (`deg`) | `±35°` / `55–72°` | `±5°` / fixed `65°` | `±35°` / `55–72°` | `±25°` / `50–75°` | `±180°` / `45–72°` | `±180°` / `45–72°` |
| Climb stages / reach | None | None | 3-stage (`AUTO L1` + `TELEOP L3`, `0.74 m`, `4.5 s`) | 2-stage (`TELEOP L2`, `0.74 m`, `4.0 s`) | None | 1-stage (`TELEOP L1`, `0.74 m`, `3.0 s`) |
| Delivery ports | Ranged `HUB` + `CORRAL` place (`0.12 s`, `0.08–0.22 m`) | Ranged `HUB` | Ranged `HUB` | Ranged `HUB` | Ranged `HUB` | Ranged `HUB` |

**Assumed parameters to verify first on physical prototypes:**
1. **`trench-drum` (`0.08 s/FUEL`, `27 FUEL <= 0.50 m`):** verify multi-wheel drum recovery at `12.5 FUEL/s` and two-layer hopper packaging without jamming below `0.50 m`.
2. **`outpost-banker` (`0.16 s/FUEL` intake, `0.10 s/FUEL` shooter, `24 FUEL`, `0.98` corral place):** verify `CORRAL` low-release ejection through the `0.178 m` OUTPOST bottom opening and `>= 152 mm` hopper throat clearance.
3. **`trench-climber-l3` (`4.5 s` 3-stage climb, `0.60 m` frame, `47–51 kg`):** verify `R107` stage extension (`<= 0.762 m`) and swerve packaging inside `0.60 m` width with `22-FUEL` hopper.
4. **`bump-hopper-l2` (`38 FUEL`, `49–52 kg`, `0.6` BUMP speed):** verify actual BUMP crossing speed, pitch stability, and weight margin under `52.16 kg`.
5. **`trench-turret` (`0.80` moving accuracy at `<= 3.0 m/s`):** verify shoot-on-the-move hit rate and `24-FUEL` packaging below a `0.50 m` turret ring.

---

## 3. Solo 3D Foundation & Scoring-Opportunity Results (`physics3d --strict-qc`)

Every capability and opportunity study ran in 166 s 3D MuJoCo with `--strict-qc`, passing with **`0` QC failures and `0` rule violations** across all `58` planned 3D matches (`18` solo-scoring + `16` tower-climb-levels + `16` human-routes + `8` scoring-windows-rp):

- **Telemetry summary:** `38` packed `physics3d` replays (`18` solo + `20` multi-bot) across the showcase bundle, **`allQcPassed: true`**, **`allSoloIsoPassed: true`**, **`totalViolations: 0`**, **`totalRimOrWallCollisions: 0`**, **`maxPeakPitchDeg: 28.38°`**.

### 3.1 Solo 3D Foundation ([`results/solo-scoring.json`](results/solo-scoring.json), [page](results/solo-scoring.html))

`18` matches (`6` roles × `3` seeds), `18/18` QC PASS, `0` violations, `soloExpectation.allPassed: true` ([full audit table](solo-evaluation.md)):

| Rank | Candidate | Solo 3D mean margin | 95% CI | Mean RP | Climb / route highlights |
| ---: | --- | ---: | --- | ---: | --- |
| 1 | `bump-hopper-l2` | **+143.00** | 116.13 to 169.87 | 4.000 | `100%` `ENERGIZED RP`, `TELEOP L2` |
| 2 | `trench-climber-l3` | **+132.67** | 99.59 to 165.75 | 3.667 | `66.7%` `ENERGIZED RP`, `TELEOP L3` |
| 3 | `trench-turret` | **+113.67** | 106.08 to 121.26 | 4.000 | `100%` `ENERGIZED RP` |
| 4 | `trench-drum` | **+112.67** | 68.90 to 156.43 | 3.667 | `66.7%` `ENERGIZED RP` |
| 5 | `outpost-banker` | **+107.33** | 64.50 to 150.17 | 3.667 | `66.7%` `ENERGIZED RP` |
| 6 | `median-reference` | **+85.33** | 67.36 to 103.31 | 3.000 | `TELEOP L1` (`10 pts`) |

### 3.2 TOWER Climb Levels ([`results/tower-climb-levels.json`](results/tower-climb-levels.json), [page](results/tower-climb-levels.html))

`16` matches across `solo` and `alliance-traversal` (`2` seeds each), `16/16` QC PASS, `0` violations, `4/4` `soloExpectation` pass:

| Rank | Variant | Mean margin | Solo | Alliance traversal | 95% CI | Mean RP | Climbs achieved |
| ---: | --- | ---: | ---: | ---: | --- | ---: | --- |
| 1 | `trench-climber-l3-auto-and-l3` | **+169.50** | +151.5 | +187.5 | 133.72 to 205.28 | 3.75 | `100%` `AUTO L1` (`15 pts`), `50%` focal `TELEOP L3` (`100%` alliance `L3`, `30 pts`), `pareto: true` |
| 2 | `trench-climber-l3-teleop` | **+147.50** | +144.5 | +150.5 | 106.20 to 188.80 | 3.75 | `50%` focal `TELEOP L3` (`100%` alliance `L3`, `30 pts`) |
| 3 | `bump-hopper-climb` | **+146.25** | +145.5 | +147.0 | 113.56 to 178.94 | 4.00 | `50%` focal `TELEOP L1` (`10 pts`) |
| 4 | `bump-hopper-l2` | **+140.25** | +123.0 | +157.5 | 94.78 to 185.72 | 3.75 | `50%` focal `TELEOP L2` (`20 pts`) |

### 3.3 OUTPOST / CORRAL Human Routes ([`results/human-routes.json`](results/human-routes.json), [page](results/human-routes.html))

`16` matches across `chute-feed`, `corral-floor-feed`, `wall-throw-field`, and `wall-throw-hub`, `16/16` QC PASS, `0` violations, `8/8` `soloExpectation` pass:

| Rank | Variant | Mean margin | Chute | Corral floor | Wall field | Wall HUB | 95% CI | Notes |
| ---: | --- | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 1 | `trench-drum-cycler` | **+98.50** | +83.5 | +80.0 | +108.5 | +122.0 | 81.27 to 115.73 | `pareto: true`, `4.75` chute feeds, `3.5` human shots/scored |
| 2 | `outpost-banker-corral` | **+86.13** | +104.5 | +71.5 | +83.0 | +85.5 | 75.23 to 97.02 | `13.25` banked into `thing.corral`, `5.0` chute feeds, `4.375` `G425-B` bottom-opening feeds, `3.5` human shots/scored |

### 3.4 HUB Shift Windows & RP Thresholds ([`results/scoring-windows-rp.json`](results/scoring-windows-rp.json), [page](results/scoring-windows-rp.html))

`8` matches across `auto-leader` and `not-auto-leader`, `8/8` QC PASS, `0` violations:

| Rank | Candidate | Mean margin | `auto-leader` | `not-auto-leader` | Mean RP | `ENERGIZED RP` |
| ---: | --- | ---: | ---: | ---: | ---: | ---: |
| 1 | `outpost-banker` (`banker-corral.json`) | **−27.50** | **+72.0** | −127.0 | 2.50 | **100%** |
| 2 | `trench-turret` (`cycler-full.json`) | **−38.75** | **+49.5** | −127.0 | 2.50 | **100%** |

---

## 4. Multi-Seed Comparative Ranking & Sensitivity

### 4.1 Comparative Ranking ([`results/ranking.json`](results/ranking.json), [page](results/ranking.html))

`72` kinematic matches (`6` roles × `2` contexts × `6` seeds), `soloFoundation.verified: true` (`missingCandidates: []`, `failedCandidates: []`), `72/72` QC PASS, `0` violations, `fragile: false`, `flips: []`:

| Rank | Candidate | Mean margin | Worst margin | 95% CI | Regional | Strong opponents | Mean RP | Bonus RPs | Pareto |
| ---: | --- | ---: | ---: | --- | ---: | ---: | ---: | --- | --- |
| 1 | `trench-drum` | **+59.00** | **+40.83** | 41.51 to 76.49 | **+77.17** | **+40.83** | **4.000** | `100%` `ENERGIZED` | **yes** |
| 2 | `trench-climber-l3` | +45.17 | +29.67 | 29.06 to 61.27 | +60.67 | +29.67 | 3.833 | `100%` `ENERGIZED` | no |
| 3 | **`outpost-banker`** *(selected)* | **+40.08** | +14.67 | 17.79 to 62.38 | +65.50 | +14.67 | 3.583 | `100%` `ENERGIZED` | no |
| 4 | `bump-hopper-l2` | +40.00 | +14.33 | 19.46 to 60.54 | +65.67 | +14.33 | 3.500 | `100%` `ENERGIZED` | no |
| 5 | `trench-turret` | +27.00 | +18.00 | 10.51 to 43.49 | +36.00 | +18.00 | 3.750 | `100%` `ENERGIZED` | no |
| 6 | `median-reference` | −13.33 | −20.50 | −27.49 to +0.83 | −6.17 | −20.50 | 1.750 | `100%` `ENERGIZED` | no |

**Key ranking insights:**
- **`trench-drum` (`+59.00`, `27 FUEL`) leads on pure HUB throughput** once every robot's hopper is bounded inside its stowed envelope (`realisticMax = 24–40 FUEL`).
- **`outpost-banker` (`+40.08`, `+65.50` regional, `24 FUEL`)** is selected for its unique dual-delivery architecture combining `TRENCH` clearance, `0.16 s/FUEL` intake, and closed-window `CORRAL` banking (`route.robot-to-corral`).

### 4.2 Break-Even Sensitivity ([`results/break-even.json`](results/break-even.json), [page](results/break-even.html))

`52` kinematic matches (regional, seeds `1–2`), `52/52` QC PASS, `0` violations, `fragile: false`. On the 2-seed regional subset, `bump-hopper-l2` leads at `+118.0` ahead of `trench-drum` (`+110.0`), `outpost-banker` (`+105.0`), `trench-climber-l3` (`+96.5`), and `trench-turret` (`+72.0`):

- **`bump-hopper-l2` stays competitive at the top only if:**
  - FUEL capacity stays **`>= 56.7` pieces** (interpolated break-even; `55 FUEL` drops to `+109.0` vs `70 FUEL` `+118.0`).
  - Stationary shot accuracy stays **`>= 0.887`** (interpolated break-even; `0.85` drops to `+87.0` vs `0.90` `+118.0`).
- **Overtakes on single-parameter upgrades:**
  - `trench-drum` overtakes at `65 FUEL` (`+135.5` vs `+118.0`).
  - `outpost-banker` overtakes at `60 FUEL` (`+126.0`) or `0.16 s/FUEL` (`+123.5` in the 2-seed sweep).

### 4.3 BUMP Crossing Speed Sensitivity ([`results/bump-speed.json`](results/bump-speed.json), [page](results/bump-speed.html))

`36` kinematic matches (regional, seeds `1–2`), `36/36` QC PASS, `0` violations, `fragile: false`:

| Candidate | `0.4` slow BUMP | `0.6` base BUMP | `1.0` no penalty | Takeaway |
| --- | ---: | ---: | ---: | --- |
| `bump-hopper-l2` | **+52.5** | **+118.0** | **+103.0** | Highly sensitive to slow BUMP crossings (`−65.5` at `0.4`); competitive only near `0.6` |
| `trench-drum` | **+113.0** | +110.0 | **+128.5** | Leads at both `0.4` and `1.0` because TRENCH lanes bypass the BUMP |
| `outpost-banker` | +87.0 | +105.0 | +119.5 | Scales cleanly with field pace via TRENCH clearance |
| `trench-climber-l3` | +96.5 | +96.5 | +86.5 | Stable under slow BUMP crossings (`+96.5` at `0.4` & `0.6`) |
| `trench-turret` | +36.0 | +72.0 | +48.5 | Trails across all BUMP speeds |

### 4.4 Partner Versatility ([`results/partners.json`](results/partners.json), [page](results/partners.html))

`48` kinematic matches across four BLUE partner pairings (`weak`, `strong`, `mixed`, `ferry`), seeds `1–2`, `48/48` QC PASS, `0` violations, `fragile: false`:

| Rank | Candidate | Mean margin | Worst margin | 95% CI | `weak` | `strong` | `mixed` | `ferry` | Mean RP | Pareto |
| ---: | --- | ---: | ---: | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | **`trench-drum`** | **+69.88** | **+18.00** | 20.92 to 118.83 | +18.0 | **+145.5** | **+94.5** | +21.5 | **4.125** | **yes** |
| 2 | `outpost-banker` | +62.50 | +9.00 | 24.57 to 100.43 | +9.0 | +111.5 | +93.5 | **+36.0** | 4.000 | no |
| 3 | `trench-climber-l3` | +46.50 | +9.00 | 3.52 to 89.48 | +14.0 | +114.0 | +49.0 | +9.0 | 3.625 | no |
| 4 | `bump-hopper-l2` | +37.63 | −19.50 | −17.26 to 92.51 | **+23.0** | +117.5 | +29.5 | −19.5 | 3.250 | no |
| 5 | `trench-turret` | +14.13 | −40.00 | −33.79 to 62.04 | −40.0 | +88.0 | +33.5 | −25.0 | 2.500 | no |
| 6 | `median-reference` | −36.63 | −87.00 | −87.72 to 14.47 | −83.0 | +52.0 | −28.5 | −87.0 | 1.750 | no |

`trench-drum` (`+69.88` mean, `12.5%` `SUPERCHARGED RP`, positive in every partner pairing) and `outpost-banker` (`+62.50` mean, `#1` with a dedicated `ferry` partner at `+36.0`, positive in every pairing) lead partner versatility, whereas `bump-hopper-l2` drops to `−19.5` alongside a `ferry` partner and `trench-turret` drops to `−40.0` / `−25.0` with `weak` / `ferry` partners.

---

## 5. Consequential 3D Replays & Recorded Team Selection

All `12` consequential `ranking` matches (`2` contexts × `6` base roles) passed `physics3d --strict-qc` (`0` violations, `0` rim/wall collisions):

| Rank | Candidate | `regional` 3D run (B1 focal) | `regional` 3D score | `strong-opponents` 3D run (B1 focal) | `strong-opponents` 3D score |
| ---: | --- | --- | ---: | --- | ---: |
| 1 | **`outpost-banker`** *(selected)* | `outpost-banker-regional-s4` | `328–228` (4–1 RP) | `outpost-banker-strong-opponents-s6` | `269–235` (4–1 RP) |
| 2 | `trench-drum` | `trench-drum-regional-s6` | `289–226` (4–1 RP) | `trench-drum-strong-opponents-s6` | `301–252` (4–1 RP) |
| 3 | `trench-climber-l3` | `trench-climber-l3-regional-s1` | `313–176` (4–1 RP) | `trench-climber-l3-strong-opponents-s1` | `252–239` (4–1 RP) |
| 4 | `bump-hopper-l2` | `bump-hopper-l2-regional-s4` | `291–230` (4–1 RP) | `bump-hopper-l2-strong-opponents-s1` | `272–229` (4–1 RP) |
| 5 | `trench-turret` | `trench-turret-regional-s5` | `310–195` (4–1 RP) | `trench-turret-strong-opponents-s1` | `269–261` (4–1 RP) |
| 6 | `median-reference` | `median-reference-regional-s6` | `233–218` (4–1 RP) | `median-reference-strong-opponents-s2` | `253–240` (4–1 RP) |

**Selection & Preliminary Design Status:**
- **Selected concept (`concept:select` -> [`concept-selection.json`](concept-selection.json)):** **`outpost-banker`** (`24 FUEL`, `+40.08` mean margin in `ranking`, `+65.50` regional, `+107.33` solo 3D), with all 7 North Star premises (including `storage.capacity.fuel >= 24`) written in [`premises/`](premises/).
- **Effective Preliminary Design ([`docs/preliminary-design/index.html`](../docs/preliminary-design/index.html), [`cad/preliminary-design/releases/1.1/HANDOFF.md`](../cad/preliminary-design/releases/1.1/HANDOFF.md)):** `Outpost Banker 1.1` (`48` solids, `44.76 kg` loaded [`39.60 kg` dry + `5.16 kg` for `24` FUEL], `494.99 mm` max height, `249.52 mm` reach, `156.0 mm` bridge throat) passed `layout-checked` (including `cargo: pass`), all readiness criteria, planar `floor_acquire`, and planar + 3D MuJoCo `corral_bank`, and cleared the stage gate to **effective** status (`1.0` preserved untouched as controlled failing regression).
