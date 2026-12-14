# 2026 REBUILT Conceptual Design: Candidate Pool & Evaluation

Season `2026` REBUILT conceptual design review for team and student inspection. **No concept is selected.** Review the candidates, study trade-offs, and 3D replays in the [showcase](../artifacts/showcase/index.html), then record the team's decision with `concept:select`.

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
  2. **Hopper buffer (`35–70 FUEL`):** [`behaviors/cycler-full.json`](behaviors/cycler-full.json) sets `fill_target: 200` and `min_batch: 200` (clamped by robot capacity) so robots collect through closed windows rather than dumping prematurely.
  3. **Closed-window staging & fallbacks:** `score_target` uses `when_closed: "defer"` with `stage_lead_s: 2.5 s` to pre-stage before a `HUB` opens. While the `HUB` is closed (`min_next_window_s`), robots run opportunistic `ferry_stock`, optional `bank_stock` into `thing.corral` ([`behaviors/banker-corral.json`](behaviors/banker-corral.json)), or closed-window `defend_zone` shadow defense (`pin_margin_frac: 0.78`).
  4. **Active-window ranged HUB launch:** high-cadence unload (`0.08–0.12 s/FUEL` stationary, or `0.20 s/FUEL` moving turret up to `3.0 m/s`) aiming into `thing.hub-opening`.
  5. **Endgame TOWER dock/climb:** optional R107-compliant single- or multi-stage rung climb (`LEVEL 1` `10 pts`, `LEVEL 2` `20 pts`, `LEVEL 3` `30 pts`, or `AUTO L1 + TELEOP L3` `45 pts`) to push alliance `TOWER` totals toward `TRAVERSAL RP` (`>= 50` pts).

---

## 2. First-Principles Candidate Pool & Trade-Offs

Starting from the four 2026 scoring-opportunity foundations—corridor clearance & burst throughput (`solo-scoring`), staged rung height & `AUTO L1` (`tower-climb-levels`), OUTPOST/CORRAL delivery routes (`human-routes`), and `25 s` HUB shift timing & RP thresholds (`scoring-windows-rp`)—the team's active pool evaluates **five distinct robot architectures** against the seeded `median-reference`:

- **Included candidates:**
  1. **`outpost-banker`** ([`concepts/outpost-banker.json`](concepts/outpost-banker.json)): Fast `4.9 m/s` TRENCH-legal (`0.50 m`) chassis, `45-FUEL` hopper, `0.16 s/FUEL` intake, `0.10 s/FUEL` shooter with `±35°` trim, and a front low-release `CORRAL` banking port (`0.08–0.22 m`). Evaluated in `ranking` with `behaviors/cycler-full.json` and in `human-routes`/`scoring-windows-rp` with `behaviors/banker-corral.json`.
  2. **`trench-drum`** ([`concepts/trench-drum.json`](concepts/trench-drum.json), [`behaviors/cycler-full.json`](behaviors/cycler-full.json)): Low `0.50 m` TRENCH-legal frame, `4.8 m/s`, `50-FUEL` full-length hopper, fixed `65°` hood drum shooter at `0.08 s/FUEL` (`~12.5 FUEL/s`, empties in `~4 s`), no turret, no climb. Pure throughput benchmark.
  3. **`trench-climber-l3`** ([`concepts/trench-climber-l3.json`](concepts/trench-climber-l3.json), [`behaviors/cycler-auto-l1-teleop-l3.json`](behaviors/cycler-auto-l1-teleop-l3.json)): Narrow `0.60 m` TRENCH-legal (`0.50 m` stowed) chassis, `35-FUEL` hopper, `0.10 s/FUEL` shooter with `±35°` trim, and an R107-compliant 3-stage telescoping climber (`maxHeight = 0.75 m <= 0.762 m`, `reachHeight = 0.74 m`, `4.5 s` climb) supporting `AUTO L1` (`15 pts`), TELEOP unlatch, and `TELEOP L3` (`30 pts`).
  4. **`bump-hopper-l2`** ([`concepts/bump-hopper-l2.json`](concepts/bump-hopper-l2.json), [`behaviors/cycler-l2-climb.json`](behaviors/cycler-l2-climb.json)): Tall `0.70 m` BUMPS-only hopper (`70 FUEL`, `0.12 s/FUEL` adjustable hood with `±25°` trim) paired with an R107-compliant 2-stage `TELEOP L2` climber (`20 pts`, `4.0 s`).
  5. **`trench-turret`** ([`concepts/trench-turret.json`](concepts/trench-turret.json), [`behaviors/cycler-full.json`](behaviors/cycler-full.json)): Low `0.50 m` TRENCH-legal `35-FUEL` chassis with a full `±180°` turret firing while moving (`<= 3.0 m/s`, `0.20 s/FUEL`, `0.80` moving accuracy), trading peak cadence for aim-free mobility.
  6. **`median-reference`** (`seeded-cast/bots/median-cycler.json`, [`behaviors/cycler-full-climb.json`](behaviors/cycler-full-climb.json)): Seeded `17-FUEL` turret + `LEVEL 1` reference bot.
- **Pruned & consolidated variants:**
  - **`trench-drum-v1` (`25 FUEL`) removed:** capacity-starved across `25 s` closed shifts and strictly dominated by `50-FUEL` `trench-drum`.
  - **`bump-hopper` (`LEVEL 1`) consolidated:** replaced in the primary 6-entry tournament pool by `bump-hopper-l2` (`TELEOP L2`, `20 pts`), while [`concepts/bump-hopper.json`](concepts/bump-hopper.json) remains isolated in `tower-climb-levels` as the `L1` climb reference.

All six concept files pass `concept:check` ([`concepts/checks/`](concepts/checks/), `6/6` `valid: true`, `7/7` `designIntent` pass, `0` fail). Every geometry, mass, cadence, accuracy, and climb parameter below is labelled `assumed` in the concept JSONs and should be verified on prototypes first.

| Parameter | `outpost-banker` | `trench-drum` | `trench-climber-l3` | `bump-hopper-l2` | `trench-turret` | `median-reference` |
| --- | --- | --- | --- | --- | --- | --- |
| Frame (`L × W`, `m`) | `0.671 × 0.671` | `0.671 × 0.671` | `0.671 × 0.600` | `0.671 × 0.671` | `0.671 × 0.671` | `0.671 × 0.671` |
| Stowed / Max height (`m`) | `0.50 / 0.50` (TRENCH) | `0.50 / 0.50` (TRENCH) | `0.50 / 0.75` (TRENCH stowed) | `0.70 / 0.75` (BUMPS only) | `0.50 / 0.50` (TRENCH) | `0.50 / 0.75` (TRENCH stowed) |
| Ground clearance (`m`) | `0.063` (R405-legal) | `0.063` (R405-legal) | `0.063` (R405-legal) | `0.063` (R405-legal) | `0.063` (R405-legal) | `0.063` (R405-legal) |
| Mass range (`kg`, assumed) | `43–48` | `42–47` | `47–51` | `49–52` | `46–51` | `42.8–48.0` |
| Top speed / accel | `4.9 m/s`, `5.0 m/s²` | `4.8 m/s`, `4.5 m/s²` | `4.6 m/s`, `4.5 m/s²` | `4.4 m/s`, `4.5 m/s²` | `4.4 m/s`, `4.5 m/s²` | `4.4 m/s`, `4.5 m/s²` |
| FUEL capacity (assumed) | `45` | `50` | `35` | `70` | `35` | `17` |
| Intake (`width`, cadence) | `0.62 m`, `0.16 s/FUEL` | `0.62 m`, `0.20 s/FUEL` | `0.62 m`, `0.20 s/FUEL` | `0.55 m`, `0.25 s/FUEL` | `0.62 m`, `0.20 s/FUEL` | `0.55 m`, `0.30 s/FUEL` |
| Shooter (`s/FUEL`, stop?) | `0.10 s` (stop) | `0.08 s` (stop) | `0.10 s` (stop) | `0.12 s` (stop) | `0.20 s` (moving `<= 3.0 m/s`) | `0.25 s` (moving `<= 2.5 m/s`) |
| Accuracy (stat / move) | `0.88` / — | `0.88` / — | `0.90` / — | `0.90` / — | `0.88` / `0.80` | `0.85` / `0.78` |
| Turret & Hood (`deg`) | `±35°` / `55–72°` | `±5°` / fixed `65°` | `±35°` / `55–72°` | `±25°` / `50–75°` | `±180°` / `45–72°` | `±180°` / `45–72°` |
| Climb stages / reach | None | None | 3-stage (`AUTO L1` + `TELEOP L3`, `0.74 m`, `4.5 s`) | 2-stage (`TELEOP L2`, `0.74 m`, `4.0 s`) | None | 1-stage (`TELEOP L1`, `0.74 m`, `3.0 s`) |
| Delivery ports | Ranged `HUB` + `CORRAL` place (`0.12 s`, `0.08–0.22 m`) | Ranged `HUB` | Ranged `HUB` | Ranged `HUB` | Ranged `HUB` | Ranged `HUB` |

**Assumed parameters to verify first on physical prototypes:**
1. **`trench-drum` (`0.08 s/FUEL`, `50 FUEL <= 0.50 m`):** verify multi-wheel drum recovery at `12.5 FUEL/s` and single-layer/two-layer hopper packaging without jamming below `0.50 m`.
2. **`outpost-banker` (`0.16 s/FUEL` intake, `0.10 s/FUEL` shooter, `0.98` corral place):** verify `CORRAL` low-release ejection through the `0.178 m` OUTPOST bottom opening and packaging of both front intake and corral placer.
3. **`trench-climber-l3` (`4.5 s` 3-stage climb, `0.60 m` frame, `47–51 kg`):** verify `R107` stage extension (`<= 0.762 m`), `AUTO L1` unlatch reliability, and swerve packaging inside `0.60 m` width.
4. **`bump-hopper-l2` (`70 FUEL`, `49–52 kg`, `0.6` BUMP speed):** verify actual BUMP crossing speed, pitch stability (`<= 19.4°` solo / `21.0°` alliance in 3D), and weight margin under `52.16 kg`.
5. **`trench-turret` (`0.80` moving accuracy at `<= 3.0 m/s`):** verify shoot-on-the-move hit rate and `35-FUEL` packaging below a `0.50 m` turret ring.

---

## 3. Solo 3D Foundation & Scoring-Opportunity Results (`physics3d --strict-qc`)

Every capability and opportunity study ran in 166 s 3D MuJoCo with `--strict-qc`, passing with **`0` QC failures and `0` rule violations** across all `58` planned 3D matches (`18` solo-scoring + `16` tower-climb-levels + `16` human-routes + `8` scoring-windows-rp):

- **Telemetry summary ([`artifacts/qc-telemetry-report.json`](../artifacts/qc-telemetry-report.json)):** `38` packed `physics3d` replays (`18` solo + `20` multi-bot), **`allQcPassed: true`**, **`allSoloIsoPassed: true`**, **`totalViolations: 0`**, **`totalRimOrWallCollisions: 0`**, **`maxPeakPitchDeg: 28.38°`**.

### 3.1 Solo 3D Foundation ([`results/solo-scoring.json`](results/solo-scoring.json), [page](results/solo-scoring.html))

`18` matches (`6` roles × `3` seeds), `18/18` QC PASS, `0` violations, `soloExpectation.allPassed: true` ([full 18/18 audit table](solo-evaluation.md)), `maxPeakPitchDeg: 19.42°`:

| Rank | Candidate | Solo 3D mean margin | 95% CI | Mean RP | Climb / route highlights |
| ---: | --- | ---: | --- | ---: | --- |
| 1 | `trench-drum` | **+163.33** | 121.07 to 205.59 | 4.0 | `100%` `ENERGIZED RP`, `pareto: true`, `12.33` chute feeds |
| 2 | `outpost-banker` | **+141.00** | 128.09 to 153.91 | 4.0 | `100%` `ENERGIZED RP`, `12.00` chute feeds |
| 3 | `trench-climber-l3` | **+136.67** | 110.10 to 163.23 | 4.0 | `100%` `TELEOP L3` (`30 pts`), `100%` `ENERGIZED RP` |
| 4 | `bump-hopper-l2` | **+135.33** | 129.08 to 141.59 | 4.0 | `66.7%` `L2` (`20 pts`) / `33.3%` `L1` (`10 pts`), `100%` `ENERGIZED RP` |
| 5 | `trench-turret` | **+112.00** | 101.17 to 122.83 | 4.0 | `100%` `ENERGIZED RP`, lowest pitch (`11.8°`) |
| 6 | `median-reference` | **+82.00** | 68.85 to 95.15 | 3.0 | `100%` `TELEOP L1` (`10 pts`) |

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
| 1 | **`outpost-banker`** | **+103.92** | **+83.83** | 86.56 to 121.27 | **+124.00** | **+83.83** | **4.167** | `100%` `ENERGIZED`, `16.7%` `SUPERCHARGED` | **yes** |
| 2 | **`trench-drum`** | **+99.25** | **+83.33** | 82.20 to 116.30 | +115.17 | +83.33 | 4.000 | `100%` `ENERGIZED` | **yes** |
| 3 | `trench-climber-l3` | +80.50 | +65.50 | 59.79 to 101.21 | +95.50 | +65.50 | 3.833 | `100%` `ENERGIZED` | no |
| 4 | `bump-hopper-l2` | +62.17 | +17.67 | 26.38 to 97.96 | +106.67 | +17.67 | 3.750 | `100%` `ENERGIZED` | no |
| 5 | `trench-turret` | +41.08 | +18.00 | 21.66 to 60.51 | +64.17 | +18.00 | 4.000 | `100%` `ENERGIZED` | no |
| 6 | `median-reference` | −10.08 | −36.17 | −28.90 to +8.74 | +16.00 | −36.17 | 2.500 | `100%` `ENERGIZED` | no |

**Key ranking insights:**
- **`outpost-banker` (`+103.92`) and `trench-drum` (`+99.25`) form the Pareto frontier** (`83.83` vs `83.33` against `strong-opponents`), separating cleanly from `trench-climber-l3` (`+80.50`), `bump-hopper-l2` (`+62.17`), and `trench-turret` (`+41.08`).
- **`bump-hopper-l2` is strong in `regional` (`+106.67`)** thanks to its `70-FUEL` buffer and `L2` climb, but **drops sharply against `strong-opponents` (`+17.67`)** because BUMP-only transit and `4.4 m/s` speed lose neutral-zone contested stock.
- **`trench-climber-l3` holds up solidly against `strong-opponents` (`+65.50`)** as `TRENCH` clearance plus `TELEOP L3` (`30 pts`) stabilizes scoring when neutral-zone FUEL is contested.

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

## 5. Consequential 3D Replays & Team Decision Next Step

All `12` consequential `ranking` matches (`2` contexts × `6` base roles) are packed as `physics3d --strict-qc` replays (`0` violations, `0` rim/wall collisions) in [`artifacts/showcase/index.html`](../artifacts/showcase/index.html) and [`artifacts/showcase/replays/manifest.json`](../artifacts/showcase/replays/manifest.json):

| Rank | Candidate | `regional` 3D replay (B1 focal) | `regional` 3D score | `strong-opponents` 3D replay (B1 focal) | `strong-opponents` 3D score |
| ---: | --- | --- | ---: | --- | ---: |
| 1 | `outpost-banker` | [`outpost-banker-regional-s4`](../artifacts/showcase/replays/index.html?run=outpost-banker-regional-s4&bot=B1) | `328–228` (4–1 RP) | [`outpost-banker-strong-opponents-s6`](../artifacts/showcase/replays/index.html?run=outpost-banker-strong-opponents-s6&bot=B1) | `269–235` (4–1 RP) |
| 2 | `trench-drum` | [`trench-drum-regional-s6`](../artifacts/showcase/replays/index.html?run=trench-drum-regional-s6&bot=B1) | `289–226` (4–1 RP) | [`trench-drum-strong-opponents-s6`](../artifacts/showcase/replays/index.html?run=trench-drum-strong-opponents-s6&bot=B1) | `301–252` (4–1 RP) |
| 3 | `trench-climber-l3` | [`trench-climber-l3-regional-s1`](../artifacts/showcase/replays/index.html?run=trench-climber-l3-regional-s1&bot=B1) | `313–176` (4–1 RP) | [`trench-climber-l3-strong-opponents-s1`](../artifacts/showcase/replays/index.html?run=trench-climber-l3-strong-opponents-s1&bot=B1) | `252–239` (4–1 RP) |
| 4 | `bump-hopper-l2` | [`bump-hopper-l2-regional-s4`](../artifacts/showcase/replays/index.html?run=bump-hopper-l2-regional-s4&bot=B1) | `291–230` (4–1 RP) | [`bump-hopper-l2-strong-opponents-s1`](../artifacts/showcase/replays/index.html?run=bump-hopper-l2-strong-opponents-s1&bot=B1) | `272–229` (4–1 RP) |
| 5 | `trench-turret` | [`trench-turret-regional-s5`](../artifacts/showcase/replays/index.html?run=trench-turret-regional-s5&bot=B1) | `310–195` (4–1 RP) | [`trench-turret-strong-opponents-s1`](../artifacts/showcase/replays/index.html?run=trench-turret-strong-opponents-s1&bot=B1) | `269–261` (4–1 RP) |
| 6 | `median-reference` | [`median-reference-regional-s6`](../artifacts/showcase/replays/index.html?run=median-reference-regional-s6&bot=B1) | `233–218` (4–1 RP) | [`median-reference-strong-opponents-s2`](../artifacts/showcase/replays/index.html?run=median-reference-strong-opponents-s2&bot=B1) | `253–240` (4–1 RP) |

**Decision next step (no candidate pre-selected):**
1. Inspect the [Conceptual Design Showcase](../artifacts/showcase/index.html) and watch the consequential 3D replays for the top candidates (`outpost-banker`, `trench-drum`, `trench-climber-l3`, `bump-hopper-l2`, `trench-turret`).
2. Compare the mechanical trade-offs for our build capacity:
   - **`outpost-banker`**: `#1` in multi-seed ranking (`+103.92`, `4.167` RP) and `strong-opponents` (`+83.83`) with `0.16 s/FUEL` intake, `4.9 m/s` TRENCH chassis, and `CORRAL` banking option.
   - **`trench-drum`**: `#1` in solo 3D (`+163.33`) and partner versatility (`+69.88`), `#2` overall (`+99.25`), and mechanically simplest (fixed `65°` hood, no turret, no climber).
   - **`trench-climber-l3`**: `#3` overall (`+80.50`, `+65.50` vs `strong-opponents`), adding `AUTO L1` + `TELEOP L3` (`45` solo TOWER pts) inside a `0.60 m` TRENCH-stowed frame.
   - **`bump-hopper-l2`**: `#1` in `break-even` / `bump-speed` base regional (`+118.0`), but vulnerable to slow BUMP speeds (`+52.5` at `0.4`) and `strong-opponents` (`+17.67`).
3. Once the team agrees on the architecture and prototype verification targets, record the selection with `concept:select`.
