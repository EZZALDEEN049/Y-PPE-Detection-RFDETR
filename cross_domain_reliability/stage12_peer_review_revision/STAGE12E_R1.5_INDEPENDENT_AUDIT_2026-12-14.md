# Independent audit of Reviewer 1, Comment 5 (R1.5)

Date: 14 December 2026  
Repository: EZZALDEEN049/Y-PPE-Detection-RFDETR  
Branch: revision/stage12  
Disposition: **ADDRESSED WITHIN THE STATED CONDITIONAL ESTIMANDS AND LIMITATIONS**

## 1. Original reviewer request

The reviewer asked for boundary-aware uncertainty for sparse and clustered outcomes, specifically noting that all-missed no_boots bootstrap samples produced degenerate 1.000–1.000 intervals and should not be interpreted as certainty about unseen data. The reviewer requested methods that account for boundary estimates and clustering, together with an explicit statement of the limitations of the bootstrap approach.

## 2. Evidence inspected

- G06 manuscript: Methods §§2.9 and 3.1; Results §§3.4 and 3.8; Tables 6 and 10.
- Supplementary Methods: §§S8.1–S8.3.
- G07 response: R1.5.
- Stage 11E safety-bootstrap protocol/report and `stage11e_image_cluster_bootstrap_safety_ci.csv`.
- Stage 12C uncertainty protocol and `boundary_uncertainty.py`.
- Stage 11E2 mAP bootstrap protocol and runner.
- Google Drive folder [Stage11E2_MAP_Bootstrap](https://drive.google.com/drive/folders/1wMcNirD8QFgEx3S7J2i0EerD6VjNuLdF): status JSON, summary CSV, replicate CSV, archive-validation CSV, and 12 per-image prediction archives.

No detector training, model inference, threshold selection, checkpoint selection, or bootstrap rerun was performed for this audit. Existing outputs were reopened and checked for consistency.

## 3. Findings

### A. Original safety-outcome image-cluster bootstrap

The archived Stage 11E safety bootstrap used the image as the resampling unit, 10,000 percentile replicates, and deterministic seed 20261009. It reports uncertainty conditional on the six fixed trained models and the observed test-image samples. It is not site-level population uncertainty and does not incorporate architecture uncertainty.

For no_boots, all observed objects were missed in both cross-domain directions, producing degenerate bootstrap distributions (consensus false-negative rate 1.000–1.000 and mean recall 0.000–0.000). G06 Table 6 now retains the point estimates but displays an em dash for the degenerate interval and explicitly states that the interval is non-informative for unseen outcomes. This directly addresses the reviewer's concern and avoids presenting the boundary bootstrap as certainty.

### B. Separate complete-image three-seed consensus-failure endpoint

The manuscript adds a distinct binary image-level endpoint: a class-positive image is a complete-failure image when every annotated object of that class is missed by all three fixed models. Where the per-image allocation of detected objects is unavailable, the complete-failure image count is bounded using the recorded object totals, and the envelope of two-sided pointwise 95% Clopper–Pearson intervals is reported.

For no_boots, the reported endpoint is:

| Direction | Complete-failure images | 95% exact interval |
|---|---:|---:|
| Y-PPE → Construction-PPE | 5/5 | 0.478–1.000 |
| Construction-PPE → Y-PPE | 15/15 | 0.782–1.000 |

This is a different estimand from object-level recall/FNR. Its interpretation is conditional on independent/exchangeable class-positive images and fixed models. It does not resolve scene/site dependence, training-run population uncertainty, or simultaneous coverage across classes. G06 Table 10 and Supplementary Methods §S8.3 state these limitations.

### C. Stage 11E2 mAP50:95 image-cluster bootstrap — recovered completed outputs

The earlier Stage 12C protocol text said Stage 11E2 remained blocked. That statement was stale. The Google Drive output folder contains a status record reporting `STAGE11E2_MAP_BOOTSTRAP_COMPLETE`, 2,000 replicates, seed 20261009, primary `last.pt` checkpoints, no training, no test-informed tuning, and 12 archived evaluation cells.

The recovered outputs were checked as follows:

- 12 per-image prediction archives are present (six fixed models × two test domains).
- The archive-validation CSV contains 12 rows. Every row reports 186 Y-PPE or 138 Construction-PPE test images as appropriate and an exact archive-versus-Ultralytics mAP50:95 difference of 0.0.
- The replicate CSV contains exactly 2,000 rows.
- The six-row summary CSV reports in-domain, cross-domain, and domain-gap intervals for both training domains.
- Percentile 95% intervals recalculated from the archived 2,000 replicate values match all six summary intervals exactly to the stored precision.

The reported domain-gap intervals are 0.135033–0.212810 for Y-PPE training and 0.136881–0.205328 for Construction-PPE training. This is a readback and integrity check of archived outputs, not a rerun of the detector or bootstrap.

Accordingly, the Stage 11E2 bootstrap is completed and supported by archived outputs. The obsolete blocked-status statement in the Stage 12C protocol has been corrected. G06 Supplementary Methods §S8.2 and the G07 R1.5 response may retain the 2,000-replicate mAP-bootstrap statement.

## 4. Assessment

| Reviewer concern | Evidence | Assessment |
|---|---|---|
| Degenerate boundary bootstrap intervals imply certainty | G06 Table 6 marks degenerate intervals as non-informative while retaining point estimates | Addressed |
| Clustered observations require image-level resampling | Stage 11E used image-cluster resampling with 10,000 replicates | Addressed within fixed-model/test-image scope |
| Boundary estimates require a non-degenerate interval | Separate complete-image endpoint uses exact Clopper–Pearson intervals/envelopes | Addressed for the stated image-level endpoint |
| Uncertainty limitations must be explicit | G06 and Supplementary Methods distinguish object-level FNR, image-level complete failure, site dependence, and fixed-model conditioning | Addressed |
| mAP gap uncertainty statement must be supported | Stage 11E2 output archive, 12/12 exact reconstructions, 2,000 replicates, and matching six summary intervals | Verified from archived outputs |

## 5. Remaining limitations

1. The safety bootstrap intervals are conditional on the six fitted models and observed image samples; they do not quantify site/scene-level uncertainty.
2. The exact image-level Clopper–Pearson endpoint assumes independent/exchangeable class-positive images; scene dependence remains unresolved.
3. The complete-failure image count is only partially identified for classes where per-image allocation is unavailable; the reported interval is an envelope over feasible counts.
4. The mAP bootstrap is conditional on the six fitted YOLO11m realizations and test-image resampling; it does not quantify architecture or training-run population uncertainty.
5. Exact page/line anchors must be refreshed after regeneration of the final line-numbered G06 PDF.

## 6. Audit decision

- R1.5: **Addressed within the stated conditional estimands and limitations.**
- No safety bootstrap or mAP bootstrap was rerun.
- No detector inference, training, threshold tuning, checkpoint selection, split change, label edit, or primary-metric change was performed.
- The stale Stage 12C statement that Stage 11E2 remained blocked was corrected using the recovered completed outputs.
- No additional analysis is required for R1.5 before proceeding to R1.6.