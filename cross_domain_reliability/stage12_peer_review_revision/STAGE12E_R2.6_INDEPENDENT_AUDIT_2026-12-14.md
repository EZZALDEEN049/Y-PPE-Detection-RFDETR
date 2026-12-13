# Independent audit of Reviewer 2, Comment 6 (R2.6)

Date: 14 December 2026  
Repository: EZZALDEEN049/Y-PPE-Detection-RFDETR  
Branch: revision/stage12  
Disposition: **PARTIALLY ADDRESSED; CAUSAL LEARNING-FAILURE MECHANISM UNESTABLISHED**

## 1. Original reviewer request

> The recall rate for some categories is close to zero, and we need to further investigate the reasons for the learning failure. Such a low recall rate indicates that the model hasn't effectively learned with the current training setup.

## 2. Evidence inspected

- G06 §§3.3–3.5, 3.7–3.8, and 4; Tables 3–8.
- Supplementary Methods §S13.1–S13.3.
- G07 response R2.6.
- `stage12e_safety_metrics_reconciled.csv`.
- `stage12e_safety_class_metrics.csv` and `stage12e_safety_direction_metrics.csv`.
- `STAGE12E_NO_BOOTS_RESOLUTION_INTERVENTION.md` and `STAGE12E_PAIRED_BOOTSTRAP_INDEPENDENT_AUDIT.md`.

No new training, inference, feature extraction, threshold selection, or bootstrap was performed for this audit. Existing tables and archived summaries were inspected.

## 3. Evidence that the detector-level failure is persistent

### A. In-domain versus cross-domain distinction

Under the primary final-epoch policy, `no_boots` recall was 0.367 ± 0.033 for Y-PPE → Y-PPE and 0.000 for Y-PPE → Construction-PPE. Construction-PPE-trained models had 0.000 recall both in-domain and on Y-PPE. The validation-selected `best.pt` sensitivity gave 0.433 ± 0.067 for Y-PPE → Y-PPE and 0.000 in the other three train/test cells.

This distinction matters: Y-PPE training shows nonzero in-domain detection followed by zero cross-domain recall, whereas Construction-PPE training already has near-zero in-domain operating-point recall. These patterns do not support a single uniform explanation for the failures.

### B. Persistence across the three fixed seeds

The Stage 11E safety-class audit records 15/15 Y-PPE → Construction-PPE `no_boots` objects and 30/30 Construction-PPE → Y-PPE objects as missed by all three fixed seed models. This is persistence across the three completed seed realizations, not independent replication across architectures, sites, or source populations.

### C. Confidence and geometry diagnostics

The archived AP-match threshold diagnostic reports zero `no_boots` true-positive matches in both cross-domain directions at confidence 0.001. In-domain matches remain nonzero in the Y→Y and, to a much smaller extent, C→C cells. This diagnostic filters saved post-NMS AP-match flags rather than rematching raw boxes at every threshold; it is therefore supporting evidence only and must not be treated as interchangeable with the primary fixed-point evaluation.

The focused geometry diagnostic examined all 20 `no_boots`-positive test images (45 annotated objects) with the six fixed models. At confidence 0.001, no same-class predicted box overlapped a `no_boots` annotation at IoU ≥ 0.50 in either cross-domain direction. Its overlap indicators are nonexclusive and do not constitute a complete one-to-one error taxonomy or a causal explanation.

### D. Checkpoint and inference-resolution sensitivity

The `best.pt` sensitivity did not remove the cross-domain zero-recall outcome. The 640-versus-960 comparison also did not recover cross-domain `no_boots` true positives. On the 15 Y-PPE positive images, Y-trained/Y-tested pooled recall decreased from 0.3667 to 0.2667 as inference resolution increased; the paired 100,000-draw image-cluster interval for recall included zero. Only the nominal precision interval excluded zero. This is an exploratory inference-only comparison, not a training-resolution experiment.

## 4. What cannot be inferred

Near-zero recall at a fixed operating point establishes poor detector output relative to the available annotations under the specified evaluation protocol. It does not, by itself, prove that the backbone learned no useful representation. The observed misses could involve class discrimination, confidence calibration, localization, object visibility/scale, annotation semantics, post-processing, or interactions among these factors.

No direct feature/embedding probe, representation analysis, controlled training intervention, annotation intervention, or independent visibility/occlusion measurement was completed. The existing geometry and confidence diagnostics narrow the description of the output failure but do not identify the internal learning mechanism.

## 5. Assessment of manuscript and response

G06 appropriately separates low in-domain operating-point recall from additional transfer loss and states that the mechanism is unresolved. G07 has been strengthened to include the distinct Y-trained and Construction-trained patterns, persistence across seeds/checkpoints, and the limits of the available diagnostics. It does not equate a missed detection with proof of absent feature learning.

## 6. Audit decision

- R2.6: **Partially addressed.**
- Persistent detector-level `no_boots` failure: corroborated by the available fixed-cohort output evidence.
- Representation-level learning failure: **not established**.
- No new training, inference, feature extraction, threshold selection, or bootstrap was performed.
- Remaining requirement for causal identification: a controlled training/data/annotation/visibility experiment or direct representation-level analysis, with adequate independent class-positive data.
- Next reviewer comment in sequence: R2.7 (operational interpretation and false-alarm burden).