# G04 — final numerical results lock and evidence reconciliation
Date: 11 December 2026
Branch: revision/stage12
Status: **NUMERICAL EVIDENCE LOCK COMPLETE — manuscript insertion remains in G06**

## 1. Scope and lock rule
G04 consolidates existing, already executed analyses. No training, inference, checkpoint selection, threshold tuning, test-set membership change, label edit, or manuscript edit was performed. The primary Stage 6 estimand remains the original fixed operating point. Archived AP matching, source-mask count bounds, and the no_boots resolution intervention are retained as separate secondary estimands and must not be pooled with Stage 6 counts.

## 2. Source artifacts and verification scope
1. Stage 6 fixed metrics: evidence/stage12e_safety_metrics_reconciled.csv; 16 rows under protocol stage6_fixed (12 class rows + four ALL rows). A G04-only extract is preserved in evidence/G04_stage6_fixed_safety_metrics.csv.
2. Stage 11E2 mAP bootstrap: Drive folder 1wMcNirD8QFgEx3S7J2i0EerD6VjNuLdF; stage11e2_map_bootstrap_summary.csv (2,000 image-bootstrap replicates, seed 20261009) and stage11e2_archive_validation.csv (12 model/test cells). The validation file reports exact full-cohort mAP50:95 reconstruction for all 12 cells (maximum absolute difference 0).
3. Archived per-image prediction sensitivity: STAGE12E_ARCHIVED_PREDICTION_SENSITIVITY_2026-12-09.md and its restricted archive. Twelve NPZ archives, six fixed last.pt models, 1,944 model-image records, six outcome-independent masks. mAP50:95 and AP50 full-cohort reconstruction are exact; maximum AP75 discrepancy is 0.00000595149531321115 and is retained rather than rounded away.
4. Paired no_boots resolution comparison: STAGE12E_PAIRED_BOOTSTRAP_INDEPENDENT_AUDIT.md, STAGE12E_NO_BOOTS_PAIRED_IMAGE_BOOTSTRAP.md and corrected STAGE12E_NO_BOOTS_RESOLUTION_INTERVENTION.md. Recovered source tables contain 90 image×seed×resolution rows (15 images × 3 fixed seeds × 2 resolutions) and 24 per-seed intervention rows. The independent audit reproduces pooled point estimates and calculates 100,000 paired image-cluster draws; it does not replay the original notebook or detector matching.
5. Finite-cohort source-mask bounds: STAGE12E_SOURCE_CANDIDATE_FNR_BOUNDS_2026-12-09.md. This uses frozen Stage 6 counts and candidate membership masks; it is not actual subset rescoring or a confidence interval.

## 3. Primary results — Stage 6 fixed operating point
Protocol: last.pt; 640 px; confidence 0.25; NMS IoU 0.70; class-matched IoU 0.50. Micro metrics pool the three dataset-defined negative-state classes. FPPI = unmatched object predictions / (3 × number of test images); it is not an operational alert rate.

| Train → Test | TP | FP | FN | Micro recall | Micro FNR | Macro recall | Macro FNR | Precision | F1 | FPPI |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Y → Y | 126 | 41 | 270 | 0.318182 | 0.681818 | 0.326407 | 0.673593 | 0.754491 | 0.447602 | 0.073477 |
| C → C | 6 | 15 | 303 | 0.019417 | 0.980583 | 0.015545 | 0.984455 | 0.285714 | 0.036364 | 0.036232 |
| Y → C | 19 | 156 | 290 | 0.061489 | 0.938511 | 0.052111 | 0.947889 | 0.108571 | 0.078512 | 0.376812 |
| C → Y | 5 | 0 | 391 | 0.012626 | 0.987374 | 0.012987 | 0.987013 | 1.000000 | 0.024938 | 0.000000 |

C→Y precision of 1.0 is based on five true positives alongside 391 false negatives. It must not be interpreted as reliable or safe detection. FPPI counts unmatched object predictions against the annotation reference, not unique alarms, worker violations, or incidents.

### Class-specific Stage 6 safety metrics
| Train → Test | Class | TP | FP | FN | Recall | FNR | Precision | F1 | FPPI |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Y → Y | no_helmet | 13 | 5 | 29 | 0.309524 | 0.690476 | 0.722222 | 0.433333 | 0.008961 |
| Y → Y | no_gloves | 80 | 29 | 184 | 0.303030 | 0.696970 | 0.733945 | 0.428954 | 0.051971 |
| Y → Y | no_boots | 33 | 7 | 57 | 0.366667 | 0.633333 | 0.825000 | 0.507692 | 0.012545 |
| C → C | no_helmet | 3 | 10 | 108 | 0.027027 | 0.972973 | 0.230769 | 0.048387 | 0.024155 |
| C → C | no_gloves | 3 | 4 | 150 | 0.019608 | 0.980392 | 0.428571 | 0.037500 | 0.009662 |
| C → C | no_boots | 0 | 1 | 45 | 0.000000 | 1.000000 | 0.000000 | 0.000000 | 0.002415 |
| Y → C | no_helmet | 13 | 39 | 98 | 0.117117 | 0.882883 | 0.250000 | 0.159509 | 0.094203 |
| Y → C | no_gloves | 6 | 99 | 147 | 0.039216 | 0.960784 | 0.057143 | 0.046512 | 0.239130 |
| Y → C | no_boots | 0 | 18 | 45 | 0.000000 | 1.000000 | 0.000000 | 0.000000 | 0.043478 |
| C → Y | no_helmet | 1 | 0 | 41 | 0.023810 | 0.976190 | 1.000000 | 0.046512 | 0.000000 |
| C → Y | no_gloves | 4 | 0 | 260 | 0.015152 | 0.984848 | 1.000000 | 0.029851 | 0.000000 |
| C → Y | no_boots | 0 | 0 | 90 | 0.000000 | 1.000000 | undefined | 0.000000 | 0.000000 |

For C→Y no_boots, precision is undefined (no predicted positives); it is not zero. The reconciled source CSV stores it blank. No pooled independent-object inference is made.

## 4. Stage 11E2 image-cluster bootstrap for mAP50:95
The 2,000-replicate image bootstrap is conditional on the six fixed trained checkpoints and the observed test-image sampling. It pairs image draws across the three fixed seed models within each test domain and draws independently between domains.

| Training domain | In-domain mean mAP50:95 (95% CI) | Cross-domain mean mAP50:95 (95% CI) | Mean gap (95% CI) |
|---|---|---|---|
| Y | 0.290890 [0.265618, 0.335268] | 0.120919 [0.105814, 0.144672] | 0.169971 [0.135033, 0.212810] |
| C | 0.251668 [0.224537, 0.286430] | 0.081988 [0.069980, 0.099147] | 0.169680 [0.136881, 0.205328] |

These are image-sampling intervals conditional on fitted models, not site-level, source-population, or training-seed-population intervals.

## 5. Archived AP sensitivity across six masks
The 12 archived NPZs contain per-image confidence and TP flags at ten IoU thresholds, predicted classes and target classes, but not raw box coordinates. The corrected AP implementation matches the Ultralytics v8.4.156 endpoint convention. The full-cohort mAP50:95 and AP50 reproduce exactly; AP75 differs by at most 5.9515×10⁻⁶.

| Mask | Y→Y | Y→C | C→C | C→Y | Y-source gap | C-source gap |
|---|---:|---:|---:|---:|---:|---:|
| Full | 0.290890 | 0.120919 | 0.251668 | 0.081988 | 0.169971 | 0.169680 |
| Stage11 conservative | 0.288653 | 0.108051 | 0.223763 | 0.083799 | 0.180603 | 0.139964 |
| Direct cross-domain train/test | 0.285824 | 0.113040 | 0.232610 | 0.082703 | 0.172784 | 0.149907 |
| Direct within-domain train/test | 0.291312 | 0.101259 | 0.212393 | 0.083288 | 0.190053 | 0.129105 |
| Stage12E broad retrieval | 0.284425 | 0.096244 | 0.209713 | 0.084075 | 0.188181 | 0.125637 |
| Union | 0.281711 | 0.093315 | 0.204279 | 0.084802 | 0.188396 | 0.119477 |

All six masks retain positive mean AP gaps in both directions. From full to union, the Y-source gap increases by 0.018425 (1.8425 percentage points), while the C-source gap decreases by 0.050203 (5.0203 percentage points). The direction is preserved, but magnitude is mask-sensitive. These are post hoc fixed-cohort sensitivity scores, not causal estimates of leakage, certified source-independent test scores, or performance of retrained models.

### Archived AP-match negative-state metrics on the union mask
| Direction | TP | FP | FN | Recall | FNR |
|---|---:|---:|---:|---:|---:|
| Y → Y | 117 | 35 | 264 | 0.307087 | 0.692913 |
| Y → C | 21 | 103 | 279 | 0.070000 | 0.930000 |
| C → C | 3 | 18 | 297 | 0.010000 | 0.990000 |
| C → Y | 6 | 0 | 375 | 0.015748 | 0.984252 |

These archived AP-match counts are not Stage 6 geometric rematching. Ninety of 108 seed–class count triples differ in at least one count between protocols (23/36 for negative classes). No raw boxes were recovered from the NPZ files. Do not substitute this table for the primary Stage 6 table.

## 6. Finite-cohort bounds for candidate source-overlap masks
Stage11 conservative candidates and Stage12E broad retrieval candidates were reconciled: 23 images in their intersection and a 60-image union (40 C, 20 Y). The virtual retained test cohorts contain 98 C and 166 Y images. The retained negative-state ground-truth objects are 100/103 C and 127/132 Y.

At the frozen Stage 6 operating point, the class-specific false-negative allocation bounds imply:
- Y→C pooled micro FNR: [0.936667, 0.966667].
- C→Y pooled micro FNR: [0.986877, 0.997375].
- C→C: [0.980000, 1.000000].
- Y→Y: [0.669291, 0.708661].
The no_boots FNR remains exactly 1 in both cross-domain directions (45/45 and 84/84 retained seed-object opportunities). These are deterministic finite-cohort allocation bounds conditional on archived counts, not confidence intervals, measured subset scores, or proof of source independence. No physical images were excluded and no new inference was run.

## 7. Archived confidence-threshold diagnostics — separate protocol
The archived Stage11E2 analysis filters saved post-NMS AP-match flags at confidence thresholds; it does not rematch boxes at each threshold. At confidence 0.25 versus 0.001:
- Y→C micro recall: 0.06796 → 0.11974; FPPI: 0.36473 → 1.27536.
- C→Y micro recall: 0.01515 → 0.03788; FPPI: 0.00000 → 0.08602.
At 0.25, 11/36 seed–class recall values differ from Stage 6. These diagnostics are descriptive and must remain separate; no test threshold was selected.

## 8. no_boots inference-resolution sensitivity
The six original last.pt checkpoints were evaluated at 640 and 960 on positive-image subsets (Y: 15 images, 30 GT objects; C: 5 images, 15 GT objects), with confidence 0.25, NMS IoU 0.70 and class-matching IoU 0.50. No training or checkpoint/threshold selection occurred.

For Y-trained models evaluated on Y-PPE, pooled counts were:
| Metric | 640 | 960 |
|---|---:|---:|
| TP | 33 | 24 |
| FP | 3 | 10 |
| FN | 57 | 66 |
| Precision | 0.916667 | 0.705882 |
| Recall | 0.366667 | 0.266667 |
| F1 | 0.523810 | 0.387097 |

For 960 minus 640, the independently recomputed paired 100,000-draw nominal 95% intervals were:
| Metric | Difference | 95% CI |
|---|---:|---|
| Precision | -0.210784 | [-0.374359, -0.044715] |
| Recall | -0.100000 | [-0.294872, 0.088889] |
| F1 | -0.136713 | [-0.333759, 0.082197] |

Only the precision interval excludes zero. All 15 leave-one-image-out point differences remained negative for all three metrics. These intervals are conditional on 15 image clusters and three fixed checkpoints; they are nominal metric-wise, have no multiplicity adjustment, and assume independent image clusters. The original notebook RNG/source cell and detector matching were not independently replayed. The resolution contrast is exploratory unless prespecification can be documented.

The recovered per-seed and summary CSVs correct a transcription error in the earlier intervention report: Y-trained/C-tested at 640 is TP=0, FP=1, FN=45 (not FP=0). The corrected source report now records FP=1. This correction does not affect the Y→Y paired bootstrap.

All other source/target combinations in the resolution intervention retained zero TP at both input sizes. The positive-image-only subsets do not provide whole-test precision, FPPI or operational false-alarm estimates.

## 9. Interpretation locked for manuscript integration
1. The primary fixed Stage 6 results show very low recall for the three dataset-defined negative-state classes, especially in cross-domain directions. The C→Y precision of 1.0 is based on only five TPs and 391 FNs.
2. The Stage11E2 image bootstrap supports positive aggregate mAP50:95 gaps under the fixed trained models, conditional on the observed image sampling.
3. All six archive masks retain positive mean AP gaps, but the gap magnitude is sensitive to the mask. This supports persistence of direction under the examined fixed-cohort masks, not source independence or leakage causality.
4. The finite-cohort FNR bounds show that removing candidate images alone cannot eliminate the observed fixed-checkpoint negative-state miss burden. They do not estimate performance after retraining on source-disjoint data.
5. The 640→960 no_boots intervention did not improve observed metrics in the 15 Y-PPE positive images. Only precision has a nominal paired interval excluding zero; the sample is small and the result is exploratory.
6. None of these results isolates class imbalance, annotation quality, visibility, architecture or training policy as a causal mechanism. No worker-level compliance, incident risk, operational alarm rate or latency was measured.

## 10. Reviewer mapping and remaining status
- R1.4: additional support/scale, checkpoint, geometry, source-mask and inference-resolution diagnostics; still partial because causal contributors are not isolated.
- R1.5/R2.4: image-level mAP bootstrap and boundary-aware endpoints documented; preserve conditional sampling scope.
- R2.5: inference-resolution sensitivity and fixed-cohort bounds are additional diagnostics, not the requested controlled training/data intervention; partial.
- R2.6: failure diagnostics strengthened, but no causal mechanism or absent-representation claim; partial.
- R2.7: object-level precision/recall/FNR/F1/FPPI are locked; operational alert/worker-safety endpoints remain unmeasured.
- R1.2/R2.3: semantic consistency remains partial; G03 limitations stand.
- R2.2/R2.8: additional architecture and standard-augmentation controls remain experimentally unfulfilled.

## 11. G04 disposition
G04 numerical reconciliation is complete. The primary Stage 6 metrics, Stage11E2 AP bootstrap, six-mask archived AP sensitivity, finite-cohort bounds, archived threshold diagnostics, and paired no_boots resolution analysis are locked as separate estimands. No training, inference, threshold tuning, checkpoint selection, dataset edits or manuscript edits were made. Actual manuscript insertion and revised line anchors remain for G06; point-by-point rebuttal remains for G05/G07.