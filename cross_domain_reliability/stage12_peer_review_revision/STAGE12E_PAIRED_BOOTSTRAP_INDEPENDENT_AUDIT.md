# Stage 12E — independent audit of the paired no_boots resolution bootstrap

Date: 9 December 2026. Scope: count-level reproducibility, not detector inference or source-notebook reproduction. No new training, threshold selection, or checkpoint selection.

## Source artifacts
Retrieved from the university Drive Stage12_Failure_Diagnostics folder: no_boots_Y_to_Y_image_level.csv (90 rows), no_boots_Y_to_Y_paired_bootstrap.json, no_boots_resolution_per_seed.csv (24 rows), no_boots_resolution_summary.csv, no_boots_resolution_status.json. Private image identifiers and raw image-level records are not published here.

## Integrity and reconciliation
90 distinct image × seed × resolution keys; complete Cartesian design of 15 images × seeds 17/42/2026 × resolutions 640/960. Nonnegative integer GT/TP/FP/FN, GT > 0, TP+FN=GT, and constant GT within each image across conditions. All six Y/Y seed-resolution counts agree with the per-seed CSV. GT is 30 objects per seed/resolution, 90 repeated object-model opportunities when pooled, not 90 independent objects. The status JSON records CPU, Ultralytics 8.4.156, confidence .25, match IoU .50, NMS IoU .70, evaluator blob 6aca23dbd6a16e60ddce03f682e37c37c50636b9. These runtime fields are reported metadata, not independently rerun.

| Metric | 640 | 960 | Difference (960−640) | Original 95% CI (B=10000) | Independent percentile 95% CI (B=100000) |
|---|---:|---:|---:|---|---|
| Precision | .9166666667 | .7058823529 | -.2107843137 | [-.3756024753, -.0454505860] | [-.3743589744, -.0447154472] |
| Recall | .3666666667 | .2666666667 | -.1000000000 | [-.2962962963, .0888888889] | [-.2948717949, .0888888889] |
| F1 | .5238095238 | .3870967742 | -.1367127496 | [-.3351118769, .0838575394] | [-.3337586374, .0821971838] |

Independent computation: sort the 15 image identifiers lexicographically; pool TP/FP/FN over the three fixed seeds within image and resolution. For each of 100000 draws, sample 15 image indices with replacement, using identical indices across both resolutions. Sum counts separately, calculate pooled precision, recall, F1, then subtract 640 from 960. Pseudorandom generator: unsigned 32-bit LCG initialized at 20261209, state = (1664525 * state + 1013904223) mod 2^32, u = state / 2^32, index = floor(15*u). Linear interpolation of sorted finite differences at indices (B_valid-1)*.025 and (B_valid-1)*.975. No undefined precision differences occurred in these draws; undefined values would be omitted for that metric. No adjustment for multiple metrics. All point estimates reproduce to floating-point precision; the independent intervals are close to, not identical to, the original intervals. The original RNG and source cell have not been recovered; do not claim exact original notebook replay.

## Leave-one-image-out (additional exploratory sensitivity)
Remove each image and its six records once, then recompute pooled paired differences on the remaining 14 images.
| Metric | Minimum delta | Maximum delta |
|---|---:|---:|
| Precision | -.2714285714 | -.1400000000 |
| Recall | -.1666666667 | -.0357142857 |
| F1 | -.2163865546 | -.0676196959 |

All 15 omissions retain negative point differences for all three metrics. This is directional sensitivity, not a confidence interval or a new significance test.

## Transcription discrepancy in prior resolution intervention report
The recovered per-seed CSV and summary CSV agree that Y-trained/C-tested at 640 has pooled TP=0, FP=1, FN=45 (seed 2026 contributes the FP). The earlier markdown table lists FP=0. The 960 cell has TP=0, FP=1, FN=45. Use corrected 640 value in subsequent revision. All other pooled cells match. This discrepancy does not affect Y/Y bootstrap.

## Decision and limitations
Count-level independent statistical reproduction: PASS. Original executed cell and underlying prediction-to-GT matching not independently audited. Image clusters are assumed independent; scene/site dependence is not tested. Nominal metric-wise intervals conditional on 15 positive images and three fixed trained checkpoints, not a population of training seeds or full-test-set operational metrics. Only precision interval excludes zero. No causal mechanism isolated; R1.4/R2.5/R2.6 remain partial. R2.2/R2.8 training comparisons and R1.2/R2.3 semantic audit remain unresolved. Treat resolution analysis as exploratory unless prespecification can be established. No manuscript edits made in this audit.
