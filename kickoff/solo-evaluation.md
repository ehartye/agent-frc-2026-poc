# 2026 Solo Study Expected vs. Actual Audit

Result: **6/6** solo 3D MuJoCo (`physics3d --strict-qc`) runs in [`results/solo-scoring.json`](results/solo-scoring.json) pass `soloExpectation` (`allPassed: true`, `0` rule violations, `0` QC failures, `18/18` matches across 3 seeds passing Strict QC).

| Study | Run | Candidate | Expected (Range) | Actual (Δ) | Lane summary | Reversals (sharp / uncmd) | Min dot | Checks | Explanation |
| --- | --- | --- | ---: | ---: | --- | ---: | ---: | --- | --- |
| `solo-scoring` | `solo-bump-hopper-l2-s1` | `bump-hopper-l2` | 126.2 (88.3–164.1) | 140.0 (+13.8) | `ramp 100% (13/13)` | 0 / 0 | 0.647 | PASS | `PASS: actual 140.0 pts vs expected 126.2 [88.3, 164.1] (ramp 100% (13/13)).` |
| `solo-scoring` | `solo-trench-climber-l3-s3` | `trench-climber-l3` | 137.3 (96.1–178.5) | 136.0 (−1.3) | `under-trench-arm-blue-2 92% (11/12)` | 2 / 0 | 0.647 | PASS | `PASS: actual 136.0 pts vs expected 137.3 [96.1, 178.5] (under-trench-arm-blue-2 92% (11/12)).` |
| `solo-scoring` | `solo-trench-drum-s2` | `trench-drum` | 125.6 (87.9–163.3) | 115.0 (−10.6) | `under-trench-arm-blue-1 91% (10/11)` | 1 / 0 | 0.647 | PASS | `PASS: actual 115.0 pts vs expected 125.6 [87.9, 163.3] (under-trench-arm-blue-1 91% (10/11)).` |
| `solo-scoring` | `solo-trench-turret-s2` | `trench-turret` | 109.0 (76.3–141.7) | 113.0 (+4.0) | `under-trench-arm-blue-1 100% (12/12)` | 1 / 0 | 0.647 | PASS | `PASS: actual 113.0 pts vs expected 109.0 [76.3, 141.7] (under-trench-arm-blue-1 100% (12/12)).` |
| `solo-scoring` | `solo-outpost-banker-s2` | `outpost-banker` | 124.6 (87.2–162.0) | 104.0 (−20.6) | `under-trench-arm-blue-2 100% (11/11)` | 2 / 0 | 0.647 | PASS | `PASS: actual 104.0 pts vs expected 124.6 [87.2, 162.0] (under-trench-arm-blue-2 100% (11/11)).` |
| `solo-scoring` | `solo-median-reference-s1` | `median-reference` | 92.5 (64.7–120.3) | 89.0 (−3.5) | `under-trench-arm-blue-1 90% (9/10)` | 0 / 0 | 0.647 | PASS | `PASS: actual 89.0 pts vs expected 92.5 [64.7, 120.3] (under-trench-arm-blue-1 90% (9/10)).` |
