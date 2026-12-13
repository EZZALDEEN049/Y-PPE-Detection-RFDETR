# Independent audit of Reviewer 2, Comment 7 (R2.7)

Date: 14 December 2026  
Repository: EZZALDEEN049/Y-PPE-Detection-RFDETR  
Branch: revision/stage12  
Disposition: **ADDRESSED AT OBJECT-DETECTION EVALUATION LEVEL; OPERATIONAL VALIDATION NOT CLAIMED**

## 1. Original reviewer request

> The evaluation metrics for cross-domain reliability are still not comprehensive enough, and it's recommended to add performance analysis that meets actual safety monitoring needs.

## 2. Evidence inspected

- G06 §§2.4–2.5, 3.8, and 4.1; Tables 8 and 9.
- Supplementary Table S6.
- G07 response R2.7.
- `stage12e_safety_metrics_reconciled.csv` and `stage12e_safety_direction_metrics.csv`.

No new model inference, training, threshold selection, or prediction analysis was performed. The archived count-level metrics were checked arithmetically against the published definitions.

## 3. Metric coverage

The frozen operating point is confidence 0.25, class-matched IoU 0.50, and NMS IoU 0.70. G06 reports:

- class-specific TP, FP, FN, precision, recall, FNR, F1, and FPPI (Table 8);
- pooled negative-state micro and macro recall/FNR, precision, F1, and FPPI (Table 9);
- complete pooled seed-object and seed-image denominators and confusion counts (Supplementary Table S6);
- three-seed consensus missed fractions and separate confidence/geometry diagnostics, each with stated limitations.

## 4. Arithmetic and denominator audit

The reconciled CSV contains 16 primary fixed-point rows: 12 class-specific rows (three classes × four train/test cells) and four pooled rows. For each row, the following were recalculated from the archived integer counts:

- Recall = TP/(TP+FN);
- FNR = FN/(TP+FN);
- Precision = TP/(TP+FP), undefined when TP+FP = 0;
- F1 = 2TP/(2TP+FP+FN);
- FPPI = FP/(3 × N_test), represented by the recorded seed-image opportunities.

All 16 rows reproduce the reported values to within 1e-12. The seed-image denominators are 558 = 3 × 186 for Y-PPE test and 414 = 3 × 138 for Construction-PPE test. Supplementary Table S6 reports the pooled denominators and TP/FP/FN totals consistently.

## 5. Safety interpretation

The cross-domain pooled negative-state metrics are:

| Direction | Micro recall | Micro FNR | Precision | F1 | FPPI | Worst-class recall |
|---|---:|---:|---:|---:|---:|---:|
| Y-PPE → Construction-PPE | 0.0615 | 0.9385 | 0.1086 | 0.0785 | 0.3768 | 0.0000 |
| Construction-PPE → Y-PPE | 0.0126 | 0.9874 | 1.0000 | 0.0249 | 0.0000 | 0.0000 |

The C→Y precision of 1.000 is based on only five true positives and 391 false negatives. G06 explicitly cautions against interpreting this as reliable detection. This is an important safety-oriented interpretation: high precision in the presence of almost no detections does not imply adequate monitoring performance.

FPPI is correctly defined as annotation-relative unmatched object predictions per image per fixed model, implemented as FP/(3 × N_test). It is not a field alarm rate or event-level false-alarm burden.

## 6. Limits of the evidence

The object-level metric suite is materially more informative for safety-oriented detector evaluation than aggregate mAP alone. However, no worker-level compliance, temporal/event-level alarm rate, operational false-alarm burden, alert latency, incident reduction, or prospective site performance was measured. These outcomes are not inferred from FPPI or object-level precision/recall.

## 7. Audit decision

- R2.7: **Addressed at the object-detection evaluation level.**
- Metric definitions, confusion-count arithmetic, and seed-image denominators: verified against the archived reconciled CSV.
- Operational/field validation: not performed and not claimed.
- No new model inference, training, or threshold selection was performed.
- G07 response strengthened to state the safety-relevant interpretation and the operational boundary.
- Next reviewer comment in sequence: R2.8 (training configuration and augmentation/optimizer concerns).