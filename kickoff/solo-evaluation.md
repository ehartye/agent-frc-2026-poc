# 2026 Solo Study Expected vs. Actual Audit

Result: **18/18** solo 3D MuJoCo runs pass all 6 physical & pathing invariants.

| Run | Candidate | Expected (Range) | Actual (Δ) | Lane | Path QC | Checks | Explanation |
| --- | --- | ---: | ---: | --- | --- | --- | --- |
| `solo-bump-hopper-s3` | bump-hopper | 130 (99–162) | 143 (+13) | Bump 100% (20B/0T) | PASS (0 rev) | PASS (6/6) | In range (+13 pts); Bump 100% (20B/0T); humans BLUE · dot>=1.00 |
| `solo-bump-hopper-climb-s3` | bump-hopper-climb | 129 (100–158) | 133 (+4) | Bump 100% (20B/0T) | PASS (0 rev) | PASS (6/6) | In range (+4 pts); Bump 100% (20B/0T); humans BLUE · dot>=1.00; docked x=6.72m, z=0.17m |
| `solo-trench-turret-s3` | trench-turret | 117 (89–145) | 139 (+22) | Trench 100% (18T/0B) | PASS (0 rev) | PASS (6/6) | In range (+22 pts); Trench 100% (18T/0B); humans BLUE · dot>=1.00 |
| `solo-trench-drum-s1` | trench-drum | 147 (112–182) | 127 (-20) | Trench 95% (21T/1B) | PASS (1 rev) | PASS (6/6) | In range (-20 pts); Trench 95% (21T/1B); humans BLUE · dot>=1.00 |
| `solo-trench-drum-v1-s1` | trench-drum-v1 | 121 (92–150) | 127 (+6) | Trench 100% (24T/0B) | PASS (2 rev) | PASS (6/6) | In range (+6 pts); Trench 100% (24T/0B); humans BLUE · dot>=0.65 |
| `solo-median-reference-s1` | median-reference | 81 (64–98) | 68 (-13) | Trench 100% (22T/0B) | PASS (0 rev) | PASS (6/6) | In range (-13 pts); Trench 100% (22T/0B); humans BLUE · dot>=0.65; docked x=6.71m, z=0.17m |
| `climb-bump-hopper-l2-solo-s1` | bump-hopper-l2 | 138 (110–166) | 153 (+15) | Bump 100% (16B/0T) | PASS (0 rev) | PASS (6/6) | In range (+15 pts); Bump 100% (16B/0T); humans BLUE · dot>=1.00; docked x=6.75m, z=0.77m |
| `climb-trench-climber-l3-auto-and-l3-solo-s2` | trench-climber-l3-auto-and-l3 | 164 (135–192) | 164 (+0) | Trench 95% (21T/1B) | PASS (0 rev) | PASS (6/6) | In range (+0 pts); Trench 95% (21T/1B); humans BLUE · dot>=1.00; docked x=6.73m, z=1.23m |
| `climb-bump-hopper-climb-solo-s2` | bump-hopper-climb | 131 (102–160) | 150 (+19) | Bump 100% (14B/0T) | PASS (0 rev) | PASS (6/6) | In range (+19 pts); Bump 100% (14B/0T); humans BLUE · dot>=1.00; docked x=6.73m, z=0.17m |
| `climb-trench-climber-l3-teleop-solo-s2` | trench-climber-l3-teleop | 151 (122–180) | 152 (+1) | Trench 100% (18T/0B) | PASS (2 rev) | PASS (6/6) | In range (+1 pts); Trench 100% (18T/0B); humans BLUE · dot>=1.00; docked x=6.75m, z=1.23m |
| `route-trench-drum-cycler-chute-feed-s2` | trench-drum-cycler | 124 (94–153) | 116 (-8) | Trench 93% (13T/1B) | PASS (0 rev) | PASS (6/6) | In range (-8 pts); Trench 93% (13T/1B); humans BLUE · dot>=0.65 |
| `route-trench-drum-cycler-corral-floor-feed-s1` | trench-drum-cycler | 153 (116–190) | 141 (-12) | Trench 100% (18T/0B) | PASS (0 rev) | PASS (6/6) | In range (-12 pts); Trench 100% (18T/0B); humans BLUE · dot>=1.00 |
| `route-trench-drum-cycler-wall-throw-field-s1` | trench-drum-cycler | 124 (94–153) | 111 (-13) | Trench 100% (14T/0B) | PASS (0 rev) | PASS (6/6) | In range (-13 pts); Trench 100% (14T/0B); humans BLUE · dot>=1.00 |
| `route-trench-drum-cycler-wall-throw-hub-s2` | trench-drum-cycler | 139 (105–172) | 135 (-4) | Trench 100% (18T/0B) | PASS (3 rev) | PASS (6/6) | In range (-4 pts); Trench 100% (18T/0B); humans BLUE · dot>=1.00; 15 direct human HUB pts |
| `route-outpost-banker-corral-chute-feed-s2` | outpost-banker-corral | 104 (79–130) | 110 (+6) | Trench 100% (18T/0B) | PASS (0 rev) | PASS (6/6) | In range (+6 pts); Trench 100% (18T/0B); humans BLUE · dot>=0.65 |
| `route-outpost-banker-corral-corral-floor-feed-s2` | outpost-banker-corral | 68 (52–84) | 73 (+5) | Trench 100% (24T/0B) | PASS (0 rev) | PASS (6/6) | In range (+5 pts); Trench 100% (24T/0B); humans BLUE · dot>=0.65; banked 13 FUEL |
| `route-outpost-banker-corral-wall-throw-field-s2` | outpost-banker-corral | 69 (52–86) | 62 (-7) | Trench 100% (20T/0B) | PASS (0 rev) | PASS (6/6) | In range (-7 pts); Trench 100% (20T/0B); humans BLUE · dot>=1.00; banked 13 FUEL |
| `route-outpost-banker-corral-wall-throw-hub-s1` | outpost-banker-corral | 84 (64–104) | 72 (-12) | Trench 100% (20T/0B) | PASS (2 rev) | PASS (6/6) | In range (-12 pts); Trench 100% (20T/0B); humans BLUE · dot>=1.00; banked 12 FUEL; 13 direct human HUB pts |
