# SRAC-PPE — Alternative C Feasibility and Data Audit

**Date:** 30 December 2026  
**Status:** Preliminary feasibility assessment; no confirmatory experiment authorized  
**Selected scope:** Public-dataset, image/object-level PPE detection confidence calibration and selective prediction under cross-dataset shift  
**Governing decision:** The original single-site Stage 03 v1.0 protocol remains frozen and is not retrospectively amended.

## 1. Executive decision

Alternative C is **conditionally feasible as a distinct image-level/object-level study**, but the currently available Y-PPE and Construction-PPE datasets are not suitable as a clean new confirmatory benchmark. Both have substantial prior exposure in the existing project, and the Y-PPE source overlaps the frozen detector's training domain.

The viable direction is a prospective, multi-dataset evaluation of a frozen RF-DETR Small detector, focused on:

1. post-hoc calibration of detection confidence;
2. calibration sample-efficiency under target-domain shift;
3. detection-level selective prediction and risk–coverage trade-offs;
4. explicit accounting of unmatched ground-truth objects (missed detections).

The study must not claim worker-level compliance, site-policy violations, worker-level false-clearance risk, or real-site deployment. Public object annotations do not establish whether PPE was required for a particular worker or task.

**Current gate:** CONDITIONAL GO for data acquisition and protocol design; NO-GO for confirmatory inference until candidate datasets, source overlap, annotation completeness, model output mapping, and a new protocol version pass review.

## 2. Scope boundary and protocol control

The site-access record Q04 confirms that no authorized construction site is currently available. The registered Stage 03 v1.0 design requires site authorization, a defined acquisition frame, authoritative site/task PPE policy, and independent acquisition components. That design is infeasible under current access conditions.

The selected alternative therefore changes the unit of analysis from a policy-adjudicated worker to an annotated object detection. It is a new study design, not a completion of the registered worker-level study.

- Preserve Stage 03 v1.0 unchanged as the historical registered protocol.
- Do not create F/C/T partitions under the old worker-level protocol.
- Prepare a separate prospective protocol, provisionally named **SRAC-PPE-OD v0.1**, after the dataset gate is passed.
- Keep the original SRAC-PPE worker-level manuscript and this alternative study as distinct scope versions until a formal project decision integrates them.

## 3. Existing data inventory and exposure audit

### 3.1 Y-PPE-h9-v2 archive — found and integrity checked

A complete Y-PPE-h9-v2 ZIP was found in the connected Drive and materialized for local inspection.

| Item | Verified value |
|---|---:|
| Total images | 1,778 |
| Train | 1,236 |
| Validation | 356 |
| Test | 186 |
| Labels | 1,778 matched label files |
| Retained instances | 9,471 |
| Classes | 9 |
| SHA-256 | 96ef8829a6b4b0850a858e1492d73c3182fcd4f0ee7474627d14dd4b7de97bcb |

The archive manifest reports the nine classes person, helmet, gloves, vest, boots, goggles, no_helmet, no_gloves, and no_boots. The archive hash independently matches the Drive metadata checksum.

**Disposition:** do not use Y-PPE-h9-v2 as an independent target-domain test set for the frozen RF-DETR model. It is a harmonized derivative of the same Y-PPE source project on which the registered 17-class RF-DETR Small model was trained. It may be used for source-domain ontology documentation, provenance checks, and development-only diagnostics, with the overlap limitation stated.

The original Roboflow project records 2,327 source images and 17 classes. Version 2 exports 5,577 records because training-only augmentation expands the training split to 4,875; this is not 5,577 independent original images. The frozen model remains altayyar-0oflt-lafos-qqauz/2.

### 3.2 Construction-PPE-h9-v2 — prior study and probe exposure

The existing G06 cross-domain study used the pinned older Construction-PPE v1.0.0 source artifact, documented in the repository as 1,416 images, 11 source classes, and an AGPL-3.0 license. The final conservative nine-class derivative contains:

| Split | Images |
|---|---:|
| Train | 1,046 |
| Validation | 132 |
| Test | 138 |
| Total | 1,316 |

The frozen derivative contains 9,514 retained instances and has manifest fingerprint 59469299ba67355dbcb0e725851f73d244a7ad6e93522d44601be3c8323d3c14.

The G06 manuscript reports six completed YOLO11m runs (three seeds per source domain), bidirectional in-domain/cross-domain evaluation, fixed-threshold class metrics, and split-dependence/checkpoint sensitivities. This is already a distinct cross-domain detection study. Reusing the same two harmonized datasets and repeating the same cross-domain mAP/recall analysis would create substantial publication overlap.

The frozen RF-DETR Small model was also previously run on 48 images from the public Construction-PPE test partition (24 positive-stratum and 24 deterministic comparison images). The recorded 22/24 and 1/24 image-level detection counts are exploratory label-presence observations only; they are not worker-level recall, a validated false-positive rate, calibration, or safety-risk evidence. The exact 48 image IDs must be recovered from the original selection record. Until then, quarantine the entire Construction-PPE test partition from confirmatory use.

**Disposition:** retain Construction-PPE-h9-v2 and its Stage 11A strict/conservative subsets as prior-work and sensitivity evidence only. Do not treat the 138-image or 115-image subsets as new independent test data.

### 3.3 Stage 11A sensitivity records

The private Drive records identify two pre-existing sensitivity scenarios:

| Scenario | Y-PPE test images | Construction-PPE test images |
|---|---:|---:|
| Strict near-duplicate exclusion | 182 | 138 |
| Conservative train-scene exclusion | 180 | 115 |

The recorded Stage 11A status is sensitivity evaluation complete, with no new training and no test-informed tuning in that sensitivity stage. The underlying results are for the prior YOLO11m runs; they are not RF-DETR calibration experiments and do not create additional independent datasets.

### 3.4 Current Ultralytics Construction-PPE release — version distinction

Do not conflate the older pinned 1,416-image/11-class artifact used in G06 with the newer official Ultralytics Construction-PPE documentation. The current documentation describes a November 2026 base release of 1,000 images, 14,863 boxes, and 12 classes under CC BY 4.0, with a December addition of 12 real-world images and 149 reviewed boxes. The current documentation snapshot therefore reports 1,012 images and 15,012 boxes. It has an 800/200 train/validation split and no separate test split.

This newer release is not automatically independent of the older artifact or the previous probe. It is a possible calibration/development source only after exact archive hashing and image/scene overlap checks. It cannot provide a final independent test split as currently documented.

## 4. Candidate external datasets

The following candidates were checked against live Roboflow project/version metadata and public project pages. Their exports were marked ready by Roboflow, but the raw export archives have not yet been transferred into the analysis workspace or audited. They remain candidates, not accepted datasets.

### 4.1 Construction Site Safety — Roboflow Universe, version 30

| Item | Metadata |
|---|---:|
| Images | 717 |
| Train / validation / test | 521 / 114 / 82 |
| Unannotated images | Unresolved; project-level metadata returned 0, not verified at version level |
| Declared classes | 25 |
| License shown on project page | CC BY 4.0 |

Relevant labels include Person, Hardhat, NO-Hardhat, Safety Vest, NO-Safety Vest, Gloves, Mask, and NO-Mask. Version 30 is the raw-images latest version and is preferable to earlier generated/augmented versions for an initial audit.

**Main limitation and correction:** the earlier provisional figure of 193 unannotated images is withdrawn because it was not reproduced in the live metadata check. The current project metadata returned unannotated=0, but this is not a version-specific annotation-completeness audit. A project-wide Universe image search returned 3,033 source records across versions, and some sampled records had empty annotation arrays; these records cannot be mapped reliably to version 30. Therefore the exact number and split distribution of unannotated images in version 30, label completeness, image provenance, and cross-project overlap remain unresolved until the version-30 archive is inspected. Empty annotations must not be interpreted as true negatives.

Roboflow reports the YOLOv8 export as ready (approximately 82.16 MB); it has not yet been downloaded or inspected.

Source: https://universe.roboflow.com/roboflow-universe-projects/construction-site-safety

### 4.2 PPE Detection for Construction Site — APD, version 2

| Item | Metadata |
|---|---:|
| Images | 670 |
| Train / validation / test | 470 / 135 / 65 |
| Unannotated images | Unresolved; project-level metadata returned 0, not verified at version level |
| Classes | 4 |
| License shown on project page | CC BY 4.0 |

The classes are Person, Safety-Boots, Safety-Helmet, and Safety-Vest. This dataset can support positive-object detection calibration for those classes. It does **not** contain explicit no-helmet/no-vest/no-boots classes, so it cannot support a negative-state PPE non-compliance analysis.

Roboflow reports the YOLOv8 export as ready (approximately 161.23 MB); it has not yet been downloaded or inspected. A project-wide Universe image search returned 1,161 source records across versions, and some sampled records had empty annotation arrays. These are not version-2-specific counts; version-2 annotation completeness remains unverified until the archive is inspected.

Source: https://universe.roboflow.com/apd-td356/ppe-detection-for-construction-site-vrrwz

### 4.3 SH17 — manufacturing PPE dataset

The SH17 paper reports 8,099 images and 75,994 instances across 17 classes. Its classes include Person, Helmet, Gloves, Safety-vest, Glasses, Face-mask-medical, and body-part categories. It represents a manufacturing/industrial domain, not a construction-site domain, and has no explicit PPE-absence classes in the published class list.

The public repository states CC BY-NC-SA 4.0 and includes a URL manifest and download scripts; the complete image/annotation package is obtained separately through Kaggle. The repository YAML contains placeholder paths and does not provide a complete ready-to-run independent test manifest. The dataset license, image availability, annotation package, and split integrity must be reviewed before use.

**Disposition:** optional secondary domain only. Do not include in the primary design until the full archive and its usable research/evaluation permissions are verified.

Sources:
- https://www.sciencedirect.com/science/article/pii/S266644962400077X
- https://github.com/ahmadmughees/SH17dataset

## 5. Frozen model and inference feasibility

The registered model remains RF-DETR Small, 17 original classes, model ID altayyar-0oflt-lafos-qqauz/2. Live Roboflow metadata confirms that the version-2 model is still present and its training status is finished.

The following are not yet closed:

- authoritative numeric class IDs and exact class-index mapping from a real version-2 prediction payload;
- exact training-time source bytes and a complete source inventory for overlap comparison;
- model-weight/checkpoint digest and exact build identity;
- raw per-image prediction export containing class, confidence, bounding box, preprocessing, and image identity;
- verified inference/preprocessing parity for the external dataset images.

The hosted inference route is available, but no inference was run on the newly identified Construction Site Safety or APD candidates in this assessment.

Do not substitute current Roboflow project versions 3 or 4 for the frozen version-2 model without a prospective protocol amendment.

## 6. Proposed image-level/object-level estimands

The revised unit is an annotated detection, with image/source-group clustering retained for uncertainty estimation.

### 6.1 Detection confidence calibration

For each predicted box, define correctness by a frozen one-to-one, class-aware match to a ground-truth box at a prespecified IoU threshold (primary 0.50; secondary 0.75). Unmatched predictions are false positives. Unmatched ground-truth objects are missed detections and must be reported separately; they cannot be silently omitted from the study narrative.

Candidate outcomes include:

- class-conditional and overall detection calibration;
- Brier score and negative log-likelihood for the defined detection-correctness target;
- detection/localization-aware calibration metrics, with formulas and treatment of missing objects verified against the selected reference methods before protocol freeze;
- class-, object-size-, and dataset-specific calibration diagnostics.

Do not report a generic ECE alone as sufficient evidence of detector reliability.

### 6.2 Selective prediction and review

A confidence-based policy may accept high-confidence predicted detections and route uncertain predictions to review. Report:

- risk among accepted predicted detections;
- coverage of predicted detections;
- review rate at matched review budgets;
- recall and missed-ground-truth rate over all annotated objects.

The denominator distinction is mandatory: prediction-level coverage is not worker coverage, and abstaining on a predicted box does not recover an object the detector never proposed. No worker-level CLEAR/ALERT or occupational violation claim is permitted.

### 6.3 Calibration data efficiency and transfer

After source and split independence are audited, evaluate target-calibration budgets (for example 5%, 10%, 25%, 50%, and 100% of the eligible calibration pool) and cross-dataset calibration transfer where the class ontology overlaps.

Candidate post-hoc baselines are raw confidence, global Platt scaling, class-conditional Platt scaling, isotonic regression, and beta calibration. Temperature scaling is admissible only if genuine model logits are available; applying a temperature to a transformed hosted confidence score must not be mislabeled as native-logit temperature scaling.

Use image/source-group bootstrap rather than treating boxes from the same image as independent observations. Freeze all calibrator fitting and threshold selection on calibration data; keep the final test partition sealed.

## 7. Novelty and publication-risk assessment

The current project novelty audit already identifies direct prior work in:

- uncertainty calibration of pretrained object detectors, including missing-object considerations (Huseljic et al., IJCV 2025);
- PPE classification with temperature scaling, ECE, repeated runs, and video-group splits (Akhazhanov et al., Buildings 2026);
- cross-site construction object detection and external PPE evaluation (Seong et al. 2026; Wang et al. 2026).

Therefore, none of the following is a defensible novelty claim by itself: object-detector calibration, ECE, temperature scaling, uncertainty estimation, selective review, or cross-dataset evaluation.

A potentially distinct contribution would need to be demonstrated, not asserted: **label-efficient, detection/localization-aware calibration and matched-review selective prediction for a frozen PPE detector across multiple genuinely external datasets, with explicit missed-ground-truth accounting and calibration-transfer analysis**. This remains a provisional research hypothesis. A new algorithm or a clearly valuable multi-domain benchmark may be necessary for a strong Q1 contribution.

The existing G06 YOLO11m cross-domain manuscript is a separate prior-work track. Its data/results must not be repackaged as SRAC-PPE results. Any eventual manuscript should disclose the related study and explain the different model, estimands, methods, datasets, and non-overlapping results.

## 8. Required data before protocol freeze

1. Transfer the ready Roboflow exports for Construction Site Safety v30 and APD v2 into the controlled analysis workspace; record archive SHA-256 and export metadata.
2. Inspect archive contents, per-split image/label counts, empty/unannotated images, class-ID order, malformed boxes, and label completeness.
3. Recover the exact 48-image RF-DETR probe selection IDs; quarantine those images and any related source/scene groups.
4. Compare candidate images against the complete available Y-PPE training-source inventory, the old Construction-PPE archive, APD, Construction Site Safety, and all prior development/probe data using SHA-256, decoded-pixel hashes, perceptual hashes, and conservative visual/source review.
5. Verify per-image licensing/provenance and the dataset-specific permissions for research and publication.
6. Freeze a strict shared class ontology. APD is positive-class-only; SH17 is optional and does not provide PPE-absence classes.
7. Verify the RF-DETR version-2 numeric class mapping and preserve raw inference outputs for every eligible image.
8. Define calibration/test source groups, sample-size feasibility, calibration budgets, matching rules, metric formulas, matched-review baselines, bootstrap unit, and multiplicity plan.
9. Approve a new prospective protocol version before any candidate test inference or threshold selection.

## 9. Decision and next stage

**Decision:** Alternative C is conditionally feasible as an image-level/object-level calibration and selective-prediction study. The current in-house Y-PPE/Construction-PPE pair alone is insufficient for a clean new confirmatory paper because of training-source overlap, previous probe exposure, and substantial overlap with the existing G06 cross-domain study.

**Next stage:** Stage 04-R — Public Dataset Acquisition, Provenance, and Annotation Feasibility.

Stage 04-R can pass only after at least two external candidate datasets have complete, verified archives; usable licensing; acceptable annotation coverage; a frozen class mapping; and no unresolved overlap with the frozen detector's training/development sources. If these conditions fail, reduce the scope to a transparent feasibility/benchmark audit or select a different dataset. Do not begin confirmatory inference before the new protocol is frozen.

**No new inference, calibration, selective-prediction result, or empirical SRAC-PPE performance claim was produced in this assessment.**
