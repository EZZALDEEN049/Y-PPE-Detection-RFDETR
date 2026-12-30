# E2 real-data preflight plan v0.2 — 30 December 2026

**Status:** implementation plan; not an E2 pass.  
**Prerequisite:** signed independent E1-L1 release.  
**Training/inference:** prohibited until a separate formal E2 pass.

## 1. Purpose

Convert the synthetic-only E2 preflight into verifiable checks on the actual V4.4 COCO archive and both native detector data paths. This stage audits metadata, data-loader compatibility, geometry, taxonomy, evaluator contracts, runtime and resources. It does not train or run inference.

## 2. Actual V4.4 COCO structural audit

Run independently on Train, Validation, and Test annotation JSONs, but do not load Test images or pass Test data to training/tuning loaders.

Required checks:
- Expected split sizes: Train 1,514 images / 10,958 annotations; Validation 445 / 3,286; Test 234 / 1,131.
- Exact category map: COCO IDs 1–17 map to the frozen 17 class names; category ID 0 “objects” remains unused.
- Image IDs unique within each split; annotation IDs unique within each split; all annotations reference an image in the same split.
- Image roster/file membership is complete and safe; Train/Validation images decode and agree with recorded 640×640 dimensions.
- All boxes are finite, positive, in bounds, and preserve the canonical 640×640 coordinate convention.
- Inspect presence, type, validity, and counts for `area`, `segmentation`, `iscrowd`, and `ignore`.
- Record area versus bbox-area discrepancies rather than silently overwriting COCO area.
- Report per-class support and images with no annotations.
- Report cross-split ID collisions. COCO image IDs may repeat across split-specific JSONs; evaluate each split separately or namespace IDs before constructing any combined COCO object.
- Do not open Test image bytes for loader/transform experiments. Test remains excluded from all tuning and model-selection paths.

Any nonzero `iscrowd` or `ignore` count is a blocking issue until a documented, common COCO policy is approved and tested. Missing/invalid area or malformed annotation fields must be resolved before the common evaluator is accepted. Segmentation may be unused for bbox AP, but its actual structure must be recorded and must not be silently reinterpreted.

## 3. Native model adapters

Implement separate adapters for:
- Ultralytics YOLO11m native dataset loader.
- RF-DETR Small native dataset loader.

For each adapter:
- Verify the actual installed library version and immutable source commit.
- Verify native model-head class order from the instantiated architecture/configuration; do not infer it from Roboflow or COCO labels.
- Assert a bijection between the 17 frozen class names and native indices.
- Verify empty images, all positive boxes, multi-object images, and all 17 classes.
- Compare native loader outputs with canonical COCO targets on sampled Train/Validation images.
- Test deterministic resize/padding/normalization and inverse coordinate transforms back to canonical 640×640 pixels.
- Verify no label drop, class shift, duplicate target, coordinate clipping, or implicit augmentation.
- Explicitly disable stochastic augmentation for the primary baseline unless a revised, symmetric and versioned policy is approved.
- Record resolved configuration, package lock, code commit, image hashes, and transform outputs.

Synthetic fixtures must pass before real Train/Validation batches are used. No Test images are loaded by either adapter.

## 4. Shared evaluator

The existing `e2_coco_ap_evaluator.py` passed 14/14 synthetic acceptance tests. It is not yet validated on actual V4.4 annotations or model predictions.

Before E2 pass:
- Apply the approved crowd/ignore policy consistently to both models and all metrics.
- Validate COCO bbox AP against a small, manually verified real Train/Validation fixture and an independent reference implementation.
- Verify AP, AP50, AP75, AP-small/medium/large and recall definitions, category IDs, max detections, confidence filtering, and post-processing.
- Freeze one-to-one IoU matching, class-wise FNR, pooled FPPI, confidence thresholds, and all denominators.
- Preserve all predictions before threshold selection and avoid hidden model-specific truncation.
- Evaluate Train/Validation only during adapter/evaluator qualification; Test is not used for debugging or threshold selection.
- Keep split-wise COCO evaluation unless image IDs are namespaced before any combined dataset object.

## 5. Initialization and runtime

- Re-download and hash generic initialization weights immediately before use.
- Verify source URL, license, architecture/config, file size, SHA-256, and publisher checksum where available.
- Inspect checkpoint architecture/head compatibility without training.
- Record known and unknown pretraining provenance; do not claim guaranteed absence of benchmark overlap.
- Pin Python, PyTorch, CUDA, driver, Ultralytics, RF-DETR, pycocotools, and all transitive dependencies.
- Confirm safe checkpoint loading and avoid untrusted pickle deserialization.
- Verify GPU model, VRAM, CUDA compatibility, and a common accelerator family where feasible.

## 6. Experimental controls and resources

Before the E2 decision:
- Resolve all preprocessing, augmentation, optimizer, scheduler, precision, batch/accumulation, epochs/steps, validation cadence, checkpoint selection, early stopping, and deterministic settings.
- Approve a finite resource ceiling and accounting rules for feasibility, HPO, failed jobs, and final runs.
- Confirm authorized GPU access and storage quotas.
- Preserve the planned final seeds 11, 29, and 47; no seed is dropped based on outcome.
- Confirm the historical Y-PPE checkpoints remain excluded from primary retraining initialization.

## 7. Formal E2 acceptance

E2 may be marked PASS only after all actual-data, native-loader, taxonomy, transform, evaluator, initialization, runtime, resource, and protocol checks have documented evidence and independent technical review. A successful synthetic test suite alone is insufficient.

After E2 PASS, a separately authorized feasibility pilot may be considered. The three-seed final training stage remains E3 and is not part of E2.

## 8. Current disposition

`E1 = HOLD` pending independent scientific review.  
`E2 = NOT PASSED / HOLD` pending real-data and native integration checks.  
`E3 = HOLD`; no training or inference.