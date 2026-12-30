# E2 independent technical review package — draft, 30 December 2026

**Status:** DRAFT — evidence collection and native adapter validation are still in progress.  
**Gate:** E2 NOT PASSED / HOLD.  
**Training/inference authorization:** NOT GRANTED.

## 1. Review objective and boundary

Determine whether the actual V4.4 Train/Validation data paths, model-specific data adapters, taxonomy mappings, coordinate transformations, shared evaluation contract, initialization compatibility, runtime and resource controls are sufficiently verified for a controlled paired experiment.

This is a technical review of E2. It is not a substitute for the independent scientific review of E1-L1. A structural data audit, successful synthetic tests, or successful import/compile check alone cannot authorize training.

## 2. Frozen inputs and evidence available

1. E2 plan: `E2_REAL_DATA_PREFLIGHT_PLAN_v0.2_2026-12-30.md`.
2. E1 V4.4 candidate and protocol:
   - `E1_COMMON_CLEAN_DATASET_PROTOCOL_v1.2_L1.md`
   - `E1_L1_RATIFICATION_2026-12-07.md`
   - `E1_V44_RISK_DISPOSITION_POLICY_2026-12-07.md`
3. Actual V4.4 structural report:
   - `E2_REAL_V44_STRUCTURAL_PREFLIGHT_SUMMARY_2026-12-30.json`
   - workflow [52644267325](https://github.com/EZZALDEEN049/Y-PPE-Detection-RFDETR/actions/runs/52644267325)
4. Synthetic evaluator tests:
   - workflow [52633947357](https://github.com/EZZALDEEN049/Y-PPE-Detection-RFDETR/actions/runs/52633947357), 14/14 tests.
5. Earlier E2 CPU contract preflight:
   - workflow 47731998220, 25/25 synthetic contract checks.
6. Native adapter implementation:
   - `tools/e2_native_adapter_preflight.py`
   - `.github/workflows/y-ppe-e2-native-adapter-preflight.yml`
   - pinned packages: Ultralytics 8.4.156 and RF-DETR 1.10.1.
7. Evidence archive register:
   - `E1_EVIDENCE_ARCHIVE_REGISTER_2026-12-30.md`

The first two native adapter runs (52646113948 and 52646141522) failed in the Ultralytics test harness because an empty dictionary was supplied where the pinned loader expects an attribute-based hyperparameter configuration. This is an implementation/test-harness failure, not evidence of a dataset defect and not a successful loader validation. The defect was corrected by using Ultralytics `DEFAULT_CFG`.

Subsequent runs:
- [52647760196](https://github.com/EZZALDEEN049/Y-PPE-Detection-RFDETR/actions/runs/52647760196): started after the Ultralytics configuration correction.
- [52648170432](https://github.com/EZZALDEEN049/Y-PPE-Detection-RFDETR/actions/runs/52648170432): started after further hardening of the RF-DETR adapter, including disabling packed targets and adding image-ID keyed class/box round-trip checks.

Their final results must be inspected and appended before this review package is considered ready for independent review.

## 3. Actual-data structural findings already observed

- Train: 1,514 images / 10,958 annotations; all Train images decoded.
- Validation: 445 images / 3,286 annotations; all Validation images decoded.
- Test: 234 images / 1,131 annotations; Test annotation metadata and archive membership were checked, but no Test image bytes were opened.
- All 17 used classes were represented in each split.
- No within-split duplicate IDs, missing/unreferenced files, decode failures, invalid dimensions, orphan annotations, unknown categories, invalid/out-of-bounds boxes, missing/invalid `area`, >1% bbox-area discrepancies, nonzero `iscrowd`, or nonzero `ignore` values were found.
- 655 image-ID reuses and 4,239 annotation-ID reuses occur across split JSONs. Evaluation must remain split-wise unless IDs are namespaced before combining.
- Segmentation is empty for most annotations and polygonal for a minority. The current primary scope is bbox-only AP; segmentation AP must not be claimed.

## 4. Required independent technical checks

### A. Reproducibility and package/API control
- Confirm the exact package versions and dependency lock from the successful native-adapter run.
- Confirm the source code/API corresponds to the pinned package versions, not an unpinned development branch.
- Confirm the V4.4 archive is reconstructed from the frozen protocol and that the three COCO JSON hashes/counts match the approved references.

### B. Ultralytics YOLO11m data path
- Verify native dataset loader discovers exactly 1,514 Train and 445 Validation images.
- Verify all 10,958 Train and 3,286 Validation annotations are retained.
- Verify contiguous zero-based class indices 0–16 correspond exactly to the frozen taxonomy order.
- Compare every image's native class/normalized-xywh box rows with canonical COCO-derived rows within the predeclared numerical tolerance.
- Verify 640×640 input shape and no stochastic augmentation in the adapter qualification run.
- Verify empty images and multi-object images are handled without label loss.

### C. RF-DETR Small data path
- Verify the pinned RF-DETR native COCO loader accepts the actual Roboflow COCO directory.
- Verify category IDs 1–17 map bijectively to model labels 0–16; unused category ID 0 is not treated as a target class.
- Verify the exposed class-name order exactly matches the frozen 17-class list.
- Verify every image ID is preserved and unique within each split.
- Verify all boxes and class labels are preserved per image after native loading and transforms, not only aggregate class counts.
- Verify input geometry, deterministic preprocessing and no stochastic augmentation in adapter qualification.
- Confirm `setup("fit")` only constructs Train/Validation and no Test path is accessed.

### D. Shared evaluator and metrics
- Validate real Train/Validation prediction records against a manually verified fixture and an independent COCO reference implementation.
- Freeze bbox-only AP, AP50, AP75, size-stratified AP semantics, maximum detections and confidence filtering.
- Freeze one-to-one IoU matching, class-wise FNR and pooled FPPI, including denominators and empty-image handling.
- Verify no model-specific score truncation or hidden post-processing asymmetry.
- Do not use Test predictions to debug, tune thresholds, select checkpoints or modify the evaluator.

### E. Model-head and initialization compatibility
- Inspect instantiated native head class count/order without loading pretrained weights for the data-loader-only stage.
- Separately verify generic initialization checkpoint architecture, class-head replacement behavior, provenance, license and SHA-256 before any authorized pilot.
- Keep historical Y-PPE checkpoints excluded from primary retraining initialization.
- Do not claim benchmark-overlap absence unless provenance supports it.

### F. Runtime and experimental controls
- Verify exact Python, PyTorch, torchvision, CUDA, driver, Ultralytics, RF-DETR and pycocotools versions.
- Verify GPU model/VRAM and a common accelerator family where feasible.
- Freeze deterministic settings, precision, batch/accumulation, epochs/steps, optimizer/scheduler, validation cadence, checkpoint selection and early-stopping policy.
- Approve resource ceiling and accounting for feasibility, HPO, failed jobs and final runs.
- Preserve all predeclared final seeds; do not drop a seed based on observed performance.

## 5. Known limitations that must remain visible

- E1-L1 independent scientific review has not been signed.
- The raw V4.4 dataset ZIP is not yet preserved in the controlled archive; current evidence artifacts are metadata-only.
- The actual-data structural preflight does not validate native model loaders or predictions.
- Native adapter workflow attempts have had harness failures; only a completed successful run can be accepted.
- No actual model predictions or new paired performance results exist.
- GPU/runtime and resource qualification are incomplete.
- Test image bytes were not accessed during structural/native adapter preflight and must remain excluded from tuning and model selection.

## 6. Reviewer decision record

The reviewer must fill this section personally after inspecting the evidence.

- Reviewer name:
- Affiliation and technical expertise:
- Independence statement (not involved in data curation, adapter implementation, analysis, or manuscript decisions):
- Conflict-of-interest declaration:
- Review date:
- Exact evidence files, workflow runs and artifact replicas inspected:
- Independent checks/recomputations performed:
- Decision: **ACCEPT E2 / REVISE / REJECT**
- Blocking findings:
- Required corrections and evidence:
- Conditional scope, if any:
- Signature or authenticated institutional approval reference:

A blank form, internal assistant assessment, CI success, or researcher ratification is not an independent technical review.

## 7. Gate consequences

- **ACCEPT E2:** record the signed independent decision. A separate explicit feasibility-pilot authorization is still required; this review does not itself authorize final E3 training.
- **REVISE:** resolve every blocking finding, version affected code/configuration, rerun impacted tests, preserve new evidence, and request reviewer re-check.
- **REJECT:** do not proceed to training; redesign the adapters/evaluator or revise the comparison protocol.

## 8. Current disposition

`E2 = NOT PASSED / HOLD`.  
`E3 = HOLD`.  
No training or inference is authorized.
