# G06 v04 — numerical QA of Tables 8–10 and cross-document metrics

**Date:** 14 December 2026  
**Scope:** Independent recomputation from the v04 DOCX table contents and supplementary denominators. This is a targeted numerical check, not a complete audit of all manuscript statistics.

## 1. Table 8 ↔ Supplementary Table S6: pooled count reconciliation

The class-specific TP/FP/FN rows in G06 Table 8 were summed within each train→test direction and compared with Supplementary Table S6.

| Direction | Table 8 summed TP/FP/FN | Supplement S6 TP/FP/FN | Result |
|---|---|---|---|
| Y → Y | 126 / 41 / 270 | 126 / 41 / 270 | Exact |
| C → C | 6 / 15 / 303 | 6 / 15 / 303 | Exact |
| Y → C | 19 / 156 / 290 | 19 / 156 / 290 | Exact |
| C → Y | 5 / 0 / 391 | 5 / 0 / 391 | Exact |

## 2. Independent recomputation of G06 Table 9

Using Supplementary Table S6:
- Micro recall = TP / (TP + FN)
- Micro FNR = FN / (TP + FN)
- Precision = TP / (TP + FP)
- F1 = 2TP / (2TP + FP + FN)
- FPPI = FP / seed-image opportunities

All displayed Table 9 values match the recomputed values to the reported five decimal places.

| Direction | Recomputed micro recall | Recomputed micro FNR | Recomputed precision | Recomputed F1 | Recomputed FPPI |
|---|---:|---:|---:|---:|---:|
| Y → Y | 0.31818 | 0.68182 | 0.75449 | 0.44760 | 0.07348 |
| C → C | 0.01942 | 0.98058 | 0.28571 | 0.03636 | 0.03623 |
| Y → C | 0.06149 | 0.93851 | 0.10857 | 0.07851 | 0.37681 |
| C → Y | 0.01263 | 0.98737 | 1.00000 | 0.02494 | 0.00000 |

The macro recall/FNR values were also checked against the arithmetic mean of the three class-specific recall/FNR values in Table 8 and match to the displayed precision.

## 3. Independent recomputation of Table 10 image-level exact interval envelopes

For each feasible complete-failure count q in the displayed q range, the two-sided 95% Clopper–Pearson interval was recalculated. The reported envelope uses the minimum lower bound and maximum upper bound across feasible q. The recalculated bounds match the Table 10 entries to three decimal places.

| Direction / class | m | Feasible q | Recomputed 95% envelope | Table 10 |
|---|---:|---:|---:|---:|
| Y → C / no_helmet | 23 | 17–22 | 0.516–0.999 | 0.516–0.999 |
| Y → C / no_gloves | 22 | 18–21 | 0.597–0.999 | 0.597–0.999 |
| Y → C / no_boots | 5 | 5 | 0.478–1.000 | 0.478–1.000 |
| C → Y / no_helmet | 12 | 11 | 0.615–0.998 | 0.615–0.998 |
| C → Y / no_gloves | 45 | 42–44 | 0.817–0.999 | 0.817–0.999 |
| C → Y / no_boots | 15 | 15 | 0.782–1.000 | 0.782–1.000 |

The no_boots 5/5 and 15/15 complete-image failures therefore have exact intervals extending below 1.000; the manuscript appropriately avoids interpreting the boundary point estimates as certainty about future images. These are image-level intervals conditional on the fixed models and the independent/exchangeable-image assumption; they are not object-level FNR intervals or site-level uncertainty intervals.

## 4. Disposition

**Targeted numerical QA: PASS.** Table 8 class totals reconcile exactly to Supplementary Table S6; Table 9 metrics recompute exactly at displayed precision; Table 10 Clopper–Pearson interval envelopes reproduce at displayed precision.

This check does not validate the original prediction archives, all other tables, mAP50:95 bootstrap outputs, raw-box matching, or all upstream source data. Those remain governed by their previously archived evidence records. No model training, inference, threshold tuning, checkpoint selection, label/split changes, or primary metric recomputation was performed.
