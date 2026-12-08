# Break-even points and partner versatility

**Status: evidence for the team's concept selection. Nothing is selected.** Follows [the conceptual design record](conceptual-design.md). That record found the three candidates tied inside the simulation's noise, so this note asks two different questions:

1. **Break-even:** how accurate or how fast must bump-hauler and turret-trench be to beat trench-drum, for the premises the simulation takes as inputs?
2. **Versatility:** how much does each candidate's margin depend on its alliance partners?

**Method.** Agent FRC 0.165.0, kernel `dbf91e7`, kinematic engine, native `game_model` referee, candidate in B1. The plugin already has the break-even analysis (`concept:study`'s `analyzeTournament`: competitive ranges, break-evens, "overtakes") and native partner casts (study contexts with an `ecosystem`). It withholds both on 2026, so [`../experiments/break-even/`](../experiments/break-even/README.md) runs the plugin's own evaluator and analysis unchanged, sharded across processes, and adds bootstrap intervals and the partner spread. All of that is logged as Agent FRC friction. Results: [`evidence/break-even/`](evidence/break-even/).

## 1. Break-even against trench-drum

162 matches: 3 contexts (regional peers, strong opponents with a defender, slow-BUMP routing) × 3 seeds, so each value has 9 paired matches. trench-drum is held at its base premises (0.88 success, about 22 FUEL/s, which plays as 10 FUEL/s). Values are mean margin minus trench-drum's in the same match, ± one standard error.

### bump-hauler

| Shot success | 0.80 | 0.84 | **0.88 (base)** | 0.92 | 0.96 |
| --- | --- | --- | --- | --- | --- |
| vs trench-drum | −8.1 ± 10.0 | +2.4 ± 9.8 | **+0.8 ± 13.5** | +7.0 ± 16.7 | +5.2 ± 7.3 |

| Shooter rate (FUEL/s as played) | **10 (base 25)** | 10 (0.1 s) | 5 (0.166 s) | 3.3 (0.25 s) |
| --- | --- | --- | --- | --- |
| vs trench-drum | **+0.8 ± 13.5** | +10.2 ± 14.6 | −22.4 ± 11.8 | −53.0 ± 12.9 |

- **Accuracy break-even: about 0.80–0.84.** Native analysis: bump-hauler stays competitive with trench-drum from 0.84 to 0.96 and falls behind at 0.80. In bootstrap resamples the low break-even falls at 0.80–0.84, with no break-even inside the sweep in 42% of them. So bump-hauler needs roughly the same accuracy as trench-drum (0.88) or better. Each 0.04 of accuracy is worth only a few points, inside the noise.
- **Rate break-even: between 10 and 5 FUEL/s as played.** It stays level with trench-drum down to 10 FUEL/s and loses 22 points at 5 FUEL/s (native high break-even at 0.166 s per FUEL; bootstrap 0.10–0.166). Its premise of about 25 FUEL/s cannot show an advantage, because the engine caps every shooter at 10 FUEL/s.

### turret-trench

| Shot success | **0.85 (base)** | 0.88 | 0.91 | 0.94 | 0.97 |
| --- | --- | --- | --- | --- | --- |
| vs trench-drum | **−15.9 ± 10.2** | −15.3 ± 7.7 | −7.2 ± 15.0 | −7.3 ± 9.7 | −21.6 ± 11.0 |

| Shooter rate (FUEL/s as played) | **10 (base 12)** | 10 (0.1 s) | 5 (0.125 s) | 5 (0.166 s) | 3.3 (0.25 s) |
| --- | --- | --- | --- | --- | --- |
| vs trench-drum | **−15.9 ± 10.2** | −17.1 ± 11.5 | −37.4 ± 10.4 | −37.4 ± 10.4 | −59.3 ± 10.7 |

- **No break-even in the swept range.** Even at 0.91–0.97 accuracy turret-trench stays 7–22 points behind (the 0.97 value is noise, not a real reversal). Native analysis: not competitive at any swept value.
- **Why:** its LEVEL 1 climb costs about 5–10 points of scoring time ([climb contrast](conceptual-design.md#climb-contrast-same-concept-climb-or-keep-scoring-v1-6-paired-matches)), and its distinguishing capability, firing while moving inside the ALLIANCE ZONE, is switched off because the engine does not enforce G407. With the same 0.88 accuracy and no climb it tied trench-drum (−1.2 ± 11.2, [`evidence/turret-check.json`](evidence/turret-check.json)). Break-even for the turret is therefore about the climb and moving fire, which this engine cannot price.
- **Rate:** dropping to 5 FUEL/s costs it about 20 more points.

### BUMP crossing

**No break-even can be measured.** The engine applies a BUMP's `speed_factor` to route choice only; every robot still drives the BUMP at full speed. bump-hauler, which crosses a BUMP every trip, scored 72.7, 72.0, 72.7 and 71.3 at 15, 30, 45 and 60% BUMP speed. (A first run also hit a route-distance limit that left TRENCH robots idle at 15%. That artifact is fixed in [`bump-study-route30-results.json`](evidence/break-even/bump-study-route30-results.json), and the earlier [`bump-study-results.json`](evidence/break-even/bump-study-results.json) is kept as evidence of it.) Whether fitting under the TRENCH pays has to be measured physically: drive a loaded chassis over a BUMP replica and time it.

### Fragility

The native analysis flags the base ranking as fragile: three single changes to bump-hauler (0.80 accuracy, 5 FUEL/s or 3.3 FUEL/s) each put trench-drum first. So the leader between those two rests on premises that have not been measured.

## 2. Partner versatility

72 matches: each candidate in B1 with 8 partner casts in B2/B3 ([`ecosystems/`](ecosystems/)) against the same mid-pack RED alliance, 3 seeds each. Results: [`partner-study-results.json`](evidence/break-even/partner-study-results.json).

**Mean margin by partner cast** (3 seeds each):

| Partners (B2, B3) | trench-drum | turret-trench | bump-hauler |
| --- | --- | --- | --- |
| Two kit-level, rookie drivers | −1.3 | −11.3 | −9.3 |
| Two mid-pack (the base) | 62.0 | 34.3 | 74.7 |
| One strong, one kit-level | 71.0 | 31.3 | 48.0 |
| Ferry feeder and mid scorer | 62.3 | 49.7 | 62.0 |
| Two championship-class, elite drivers | 163.0 | 168.7 | 183.7 |
| Two trench-drums (overlap for trench-drum) | **304.7** | 289.3 | 254.7 |
| Two turret-trenches (overlap for turret) | 257.3 | **268.0** | 299.7 |
| Two bump-haulers (overlap for hauler) | 278.7 | 206.3 | **279.7** |

**Relative standing.** Partners move every candidate's margin by about 300 points, almost identically, so raw margins mostly measure the partners. Standing relative to the other two candidates in the same cast and seed:

| | trench-drum | turret-trench | bump-hauler |
| --- | --- | --- | --- |
| Mean relative standing | +6.9 | −13.2 | +6.3 |
| Spread across the 8 casts (SD) | 15.0 | 16.9 | 17.6 |
| Worst cast | turret partners (−17.7) | bump-hauler partners (−48.6) | trench-drum partners (−28.2) |
| Best cast | bump-hauler partners (+23.8) | trench-drum partners (+6.4) | bump-hauler partners (+24.8) |

- **No candidate is detectably more partner-dependent.** Seed noise alone gives a cast mean an SD of about 16, the same size as every candidate's spread across casts.
- **Role overlap did not hurt.** Each candidate did as well or better beside two robots of its own archetype (trench-drum +21.8, bump-hauler +24.8, turret −7.0). The engine shares FUEL and the shooting spot but models no congestion beyond that, so treat this as an untested risk, not a result.
- **turret-trench is the most exposed.** Its worst cast, beside two bump-haulers (−48.6), is the largest single gap, consistent with its lower base standing.

## What this changes

- **bump-hauler vs trench-drum stays a tie.** In the model, bump-hauler needs at least about 0.84 accuracy and an effective 10 FUEL/s shooter to stay level. The premises that would separate the two (real throughput above 10 FUEL/s and a loaded BUMP crossing) cannot be tested here.
- **turret-trench needs more than accuracy.** Its case rests on moving fire and the climb, so its next test is physical.
- **Versatility does not separate the candidates either.** All three gain and lose with their partners almost one for one.

**Measure first:** stationary accuracy at 1.5–2.5 m; real shooter throughput; loaded BUMP crossing time; moving-shot accuracy inside the ALLIANCE ZONE.
