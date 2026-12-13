# Independent audit of Reviewer 2, Comment 5 (R2.5)

Date: 14 December 2026  
Repository: EZZALDEEN049/Y-PPE-Detection-RFDETR  
Branch: revision/stage12  
Disposition: **PARTIALLY ADDRESSED; CONTROLLED TRAINING/DATA INTERVENTION UNFULFILLED**

## 1. Original reviewer request

The reviewer stated that the observed cross-domain performance drop was not causally explained by descriptive category-distribution, target-scale, and class-imbalance analyses, and requested more targeted experiments to determine how these factors affect performance.

## 2. Evidence inspected

- G06 §§3.5, 3.6, 3.8, and 4.1; Tables 8–11.
- Supplementary Methods §§S7 and S13.
- G07 response R2.5.
- `STAGE12E_NO_BOOTS_RESOLUTION_INTERVENTION.md`.
- `STAGE12E_NO_BOOTS_PAIRED_IMAGE_BOOTSTRAP.md`.
- `STAGE12E_PAIRED_BOOTSTRAP_INDEPENDENT_AUDIT.md`.
- Archived 90-row image × seed × resolution table, per-seed summary, and paired bootstrap summary recovered from Drive and audited in the cited independent audit.

No new model training, detector inference, threshold selection, or bootstrap computation was performed for this R2.5 audit. Existing records and prior independent audit results were inspected.

## 3. What targeted evidence exists

### A. Inference-resolution comparison

The six fixed YOLO11m checkpoints were evaluated at 640 and 960 pixels. The paired bootstrap analysis was restricted to the 15 Y-PPE test images containing `no_boots` (30 annotated objects), with three fixed seed checkpoints grouped within each image. In the Y-trained/Y-PPE subset, pooled counts changed from TP/FP/FN = 33/3/57 at 640 to 24/10/66 at 960. Precision decreased from 0.9167 to 0.7059, recall from 0.3667 to 0.2667, and F1 from 0.5238 to 0.3871.

The recovered 90-row table contains 15 × 3 × 2 unique image/seed/resolution records. The independent count-level audit reproduced the pooled point estimates and calculated 100,000 paired image-cluster resamples. The resulting nominal metric-wise intervals for 960 minus 640 were:

| Metric | Difference | Independent 95% interval |
|---|---:|---:|
| Precision | −0.2108 | [−0.3744, −0.0447] |
| Recall | −0.1000 | [−0.2949, 0.0889] |
| F1 | −0.1367 | [−0.3338, 0.0822] |

Only the precision interval excludes zero. The recall and F1 intervals include zero. All 15 leave-one-image-out point differences remained negative for all three metrics, but this is directional sensitivity, not a confidence interval or a new significance test. The original 10,000-draw screenshot intervals are close but not identical to the independent 100,000-draw intervals; G06 Table 11 and Supplementary Table S7 report the latter.

The original executed notebook source and prediction-to-ground-truth matching implementation were not independently replayed. The audit is count-level reproducibility, not full detector-inference reproducibility. The result is conditional on 15 image clusters and three fixed checkpoints, with no adjustment for the three metrics.

### B. Other diagnostics

- The focused `no_boots` geometry analysis describes overlap patterns but is not a one-to-one error decomposition and does not isolate visibility or annotation causality.
- The archived confidence-threshold diagnostic filters saved post-NMS AP-match flags; it does not rematch raw boxes at every confidence threshold and is not interchangeable with the primary fixed-point counts.
- The finite-cohort FNR bounds for candidate source/scene masks are descriptive bounds, not an intervention or a causal estimate.
- The dataset class-frequency and object-scale analyses identify plausible correlates only.

## 4. What remains unfulfilled

No controlled training/data experiment was completed to isolate the effects of class imbalance, class reweighting/oversampling, object-scale treatment, annotation repair, standard augmentation, or other training choices. The 640-versus-960 analysis changes inference input resolution while keeping trained checkpoints fixed; it is not a training-resolution intervention and cannot establish the causal effect of training scale or class support. No matched sampling or reweighting experiment was completed.

G06 §4.1 correctly states that the study does not causally attribute the observed degradation to class imbalance, annotation semantics, object scale, visibility, or model architecture. The G07 response now distinguishes the single inference-time sensitivity analysis from the requested controlled training/data intervention.

## 5. Audit decision

- R2.5: **Partially addressed.**
- One targeted inference-time resolution comparison is available and count-level audited.
- Controlled training/data intervention: **not completed**.
- No new training, inference, threshold selection, or bootstrap was performed during this audit.
- Remaining causal question: the relative contributions of class support/imbalance, object scale, annotation/visibility, and training choices cannot be identified from the completed evidence.
- Next reviewer comment in sequence: R2.6 (interpretation of persistent class-specific failures and what can/cannot be inferred about model representations).