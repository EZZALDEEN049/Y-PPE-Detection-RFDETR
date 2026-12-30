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
## 9. Actual V4.4 structural preflight result — run 52644267325

The third execution of the new preflight workflow completed successfully on 30 December 2026. The parser self-test passed 6/6 checks. The workflow rebuilt V4.4, the builder reported the same dataset ZIP digest as the frozen record (`626afb5754576a2f7f31e606fa25d05f7f0dc788dfa9b32288fa7b4cb6993272`), and the structural audit returned `STRUCTURAL_PREFLIGHT_PASS_NOT_E2_PASS` with **zero blockers**.

Observed actual-data findings:
- Counts and COCO JSON hashes matched the frozen V4.4 reference in all three splits.
- Train: 1,514 images / 10,958 annotations; all 1,514 Train images decoded.
- Validation: 445 images / 3,286 annotations; all 445 Validation images decoded.
- Test: 234 images / 1,131 annotations; Test annotation metadata and archive member presence were inspected, but **zero Test image bytes were opened**.
- All 17 used classes were represented in every split; no empty images.
- No missing/unreferenced image members, decode errors, invalid dimensions, duplicate IDs within a split, orphan annotations, unknown categories, invalid/out-of-bounds boxes, missing/invalid `area`, or >1% bbox-area discrepancies.
- `iscrowd` and `ignore` were zero/valid throughout all three COCO files.
- Segmentation records were empty for most annotations and polygonal for a minority: Train 10,718 empty / 240 polygon; Validation 3,209 / 77; Test 1,099 / 32. The current scorer is bbox AP only; do not claim segmentation AP. Preserve the original segmentation fields and explicitly freeze bbox-only scoring.
- COCO IDs are split-scoped: 655 image-ID reuses and 4,239 annotation-ID reuses occur across separate split JSONs. This is not a within-split duplicate; **all COCO evaluation must remain split-wise unless IDs are namespaced before combining files**.

Warnings are limited to cross-split identifier reuse and empty segmentation under a bbox-only evaluation scope. The actual-data structural audit is successful, but it does not test native YOLO/RF-DETR loaders, native class-head order, coordinate transforms, predictions, runtime/GPU, or resource controls. Therefore E2 remains NOT PASSED / HOLD and E3 remains HOLD.

The report is retained in the private evidence archive under `E2_Real_V44_Preflight_2026-12-30.zip`; its artifact ID is 18196322167 and its SHA-256 is recorded in `E1_EVIDENCE_ARCHIVE_REGISTER_2026-12-30.md`. The raw V4.4 ZIP itself is still not included in that archive.

## 10. Native adapter failure analysis and compatibility correction — 30 December 2026

Two initial native-adapter attempts using the first implementation failed at the YOLO dataset constructor because the script passed an empty dictionary as the Ultralytics hyperparameter object. The implementation was corrected to pass Ultralytics `DEFAULT_CFG`; subsequent runs passed all Train and Validation YOLO image, annotation, class-index, normalized-box, and per-image coordinate round-trip checks:
- Train: 1,514/1,514 images and 10,958/10,958 annotations.
- Validation: 445/445 images and 3,286/3,286 annotations.
- Exact per-image class/box checks: 1,514 Train and 445 Validation.

The next failure occurred only when importing RF-DETR 1.10.1. The retained report traceback identifies `AttributeError: module 'torch.jit' has no attribute 'script'` in `rfdetr.utilities.box_ops`. The workflow's unconstrained resolver had installed PyTorch 2.16.0. PyTorch 2.16 removed the public `torch.jit.script` API; this is a confirmed dependency/API incompatibility, not evidence of malformed V4.4 data. PyTorch 2.15 still exposed the API, while PyTorch 2.16 removed it.

### Controlled correction

The CPU-only native-loader workflow now pins:
- `torch==2.14.1`
- `torchvision==0.29.1`
- `ultralytics==8.4.156`
- `rfdetr[train]==1.10.1`

The PyTorch/TorchVision pair follows the official PyTorch CPU-wheel installation matrix. A framework smoke-test now verifies exact versions, presence of `torch.jit.script`, and imports `RFDETRSmallConfig`, `TrainConfig`, and `RFDETRDataModule` before dataset-loader tests. The Python adapter also records framework versions and fails with an explicit compatibility diagnostic if the required API is absent.

This is a **CPU-only CI compatibility pin for the data-loader audit**, not the final GPU training environment. Do not propagate it automatically into the Colab/GPU training environment. GPU framework versions must be separately qualified against the actual accelerator/driver and frozen before E3.

The correction is not considered successful until a new workflow run passes the framework smoke test and the full RF-DETR Train/Validation data-loader and class/box round-trip checks. E2 remains NOT PASSED / HOLD pending that evidence and the remaining evaluator/runtime/resource checks.

References:
- PyTorch 2.16 release notes: https://github.com/pytorch/pytorch/releases/tag/v2.16.0
- Official PyTorch previous-version CPU installation commands: https://pytorch.org/get-started/previous-versions/

## 11. Actual native Train/Validation adapter result — PASS, 30 December 2026

The controlled CPU framework correction was successful in two independent GitHub Actions replicas:
- [Run 52649767755](https://github.com/EZZALDEEN049/Y-PPE-Detection-RFDETR/actions/runs/52649767755), artifact 18199825102.
- [Run 52649791765](https://github.com/EZZALDEEN049/Y-PPE-Detection-RFDETR/actions/runs/52649791765), artifact 18199362198.

Both runs completed every workflow step successfully, including the framework smoke test, V4.4 reconstruction, native loaders, package freeze capture, and metadata evidence upload.

### Actual loader findings

| Split | Expected images | YOLO images loaded | RF-DETR images loaded | Expected annotations | YOLO annotations | RF-DETR annotations |
|---|---:|---:|---:|---:|---:|---:|
| Train | 1,514 | 1,514 | 1,514 | 10,958 | 10,958 | 10,958 |
| Validation | 445 | 445 | 445 | 3,286 | 3,286 | 3,286 |

- All 17 frozen class names matched exactly in both native data paths.
- COCO category IDs 1–17 were remapped by the RF-DETR Roboflow dataset path to contiguous model labels 0–16; all per-class annotation counts matched the canonical V4.4 counts.
- Exact per-image class/box round-trip checks passed for all 1,514 Train and 445 Validation images in each model adapter (1,959 checks per model).
- Both adapters produced 3×640×640 image tensors.
- Augmentation was disabled (`aug_config={}`); RF-DETR scale jitter and multi-scale were disabled for deterministic qualification.
- The two replicas produced identical YOLO results and identical RF-DETR class-name, split-count, and per-image box results.
- The smoke test confirmed PyTorch 2.14.1+cpu, TorchVision 0.29.1+cpu, Ultralytics 8.4.156, RF-DETR 1.10.1, and availability of `torch.jit.script`.

No Test annotations or image bytes were accessed. No model weights were loaded; no detector model was instantiated, no forward pass was run, and no training or inference occurred.

Machine-readable result: `E2_NATIVE_ADAPTER_PREFLIGHT_SUMMARY_2026-12-30.json`. Both ZIP artifacts and SHA-256 values are retained in the private Drive evidence archive register.

### Gate interpretation

The actual native Train/Validation data-loader and class/box adapter sub-gate is **PASS**. This does **not** make E2 PASS. The following remain open:
1. Instantiate each native detector architecture without loading training weights and verify the actual prediction-head class index order against the frozen 17-class mapping.
2. Validate the common evaluator against real native-format predictions on Train/Validation only, including category-ID remapping, box-coordinate conversion, confidence handling, AP/IoU matching, FNR and FPPI denominators.
3. Verify checkpoint architecture compatibility and initialization provenance.
4. Qualify the actual GPU/runtime, memory, deterministic settings, and resource ceiling.
5. Obtain independent technical review of the complete E2 evidence.
6. Close E1 through independent scientific review and controlled archival of the raw V4.4 ZIP.

Therefore `E2 = NOT PASSED / HOLD` and `E3 = HOLD`. Training and inference remain unauthorized.

## 12. Native detector-head architecture and class-index audit — PASS, 30 December 2026

Architecture-only run [52651540427](https://github.com/EZZALDEEN049/Y-PPE-Detection-RFDETR/actions/runs/52651540427), artifact 18198902839, completed successfully.

### YOLO11m (Ultralytics 8.4.156)
- Packaged YOLO11m scale was explicitly resolved as `m`.
- The native `Detect` head exposes exactly 17 class outputs.
- Output indices 0–16 were reconciled to the frozen V4.4 class-name order.
- The parsed architecture contains 20,066,115 parameters.
- No checkpoint weights were loaded and no forward pass was executed.

### RF-DETR Small (RF-DETR 1.10.1)
- `RFDETRSmallConfig.num_classes=17`.
- The native decoder `class_embed` exposes 18 logits: foreground indices 0–16 plus the final no-object/background index 17.
- All 13 two-stage encoder classification heads expose the same 18 outputs.
- The 17 foreground indices were reconciled to the same frozen class-name order already verified by the actual RF-DETR data-loader mapping.
- Architecture was built with `pretrain_weights=None`, `pretrained_encoder=None`, and `force_no_pretrain=True`; no pretrained checkpoint or encoder weights were loaded.
- No forward pass was executed.

The workflow read only Train/Validation COCO category metadata. No image bytes or Test data were accessed. The result verifies architecture dimensions and the index-to-name contract, not learned semantic discrimination or actual post-processing.

Machine-readable evidence: `NATIVE_HEADS_PASS_NOT_E2_PASS` in the workflow artifact. A private Drive backup was created and SHA-256 recorded in the evidence archive register.

### Updated E2 disposition

The following sub-gates now pass:
1. Actual V4.4 COCO structural audit.
2. Actual Train/Validation YOLO and RF-DETR native data-loader, taxonomy and per-image box round-trip checks.
3. Native YOLO11m and RF-DETR Small head dimensions and foreground index mapping.

Still open:
- Real-data evaluator integration for bbox AP and FNR/FPPI using explicitly labelled GT-derived contract fixtures (not model predictions).
- Native prediction post-processing/output serialization contract.
- Initialization/checkpoint provenance and compatibility review.
- Actual GPU/runtime/resource qualification.
- Independent technical review of the full E2 evidence.

No model inference, training, or Test access is authorized. E2 remains NOT PASSED / HOLD; E3 remains HOLD.

## 13. Actual V4.4 bbox AP and FNR/FPPI metric-contract qualification — PASS, 30 December 2026

Successful workflow: [52652696857](https://github.com/EZZALDEEN049/Y-PPE-Detection-RFDETR/actions/runs/52652696857), artifact 18199514722. The run passed synthetic contract tests, V4.4 reconstruction, and the actual Train/Validation metric-contract fixtures.

### Test design and interpretation

The test uses actual V4.4 Train/Validation COCO annotations, but the detections are deterministic fixtures copied or perturbed from ground truth. **They are not predictions from YOLO or RF-DETR and are not model-performance results.** No images were read; no model or weights were loaded; no inference, training, threshold selection, or Test access occurred.

### Actual-data results

| Metric contract | Train | Validation |
|---|---:|---:|
| Images in complete evaluation roster | 1,514 | 445 |
| Ground-truth annotations | 10,958 | 3,286 |
| Segmentation records ignored in bbox-only derived view | 240 | 77 |
| Exact GT-derived detections: AP / AP50 / AP75 | 1.000 / 1.000 / 1.000 | 1.000 / 1.000 / 1.000 |
| Empty detections: AP | 0.000 | 0.000 |
| One missed annotation: AP | 0.999418 | 0.999418 |
| One high-confidence unmatched FP: AP | 0.999928 | 0.999784 |
| Exact-match FNR for target classes 6–11 | 0 for all six | 0 for all six |
| Exact-match FPPI | 0 | 0 |

The controlled one-miss fixture produced the exact expected class-wise FNR:
- Train: expected and observed (1/886 = 0.0011286682) for the selected target class.
- Validation: expected and observed (1/271 = 0.0036900369) for the selected target class.

The controlled one-false-positive fixture produced the exact expected pooled FPPI:
- Train: (1/1514 = 0.0006605020).
- Validation: (1/445 = 0.0022471910).

The high-confidence false positive reduced COCO AP as expected. The complete image roster is used in FPPI denominators, including images without the selected target class. The evaluator uses IoU thresholds 0.50–0.95 in 0.05 increments and max detections [1, 10, 100].

An initial run [52652077758](https://github.com/EZZALDEEN049/Y-PPE-Detection-RFDETR/actions/runs/52652077758) failed after metric calculation because NumPy IoU-threshold arrays were not JSON serializable. This was corrected by converting arrays to JSON-native lists and adding a safe NumPy scalar/array serializer. The successful run above verifies the corrected report path. The FNR/FPPI matcher was also indexed by image/class to make full-split checks computationally efficient.

Machine-readable report: `E2_REAL_DATA_METRIC_CONTRACT_SUMMARY_2026-12-30.json`. The full metadata artifact and checksum are retained in the private Drive archive register.

### Gate interpretation

The actual-data metric-contract sub-gate is **PASS** for bbox AP and the specified FNR/FPPI matching/denominators. This does not validate native model predictions, post-processing, confidence calibration, model performance, or model comparison.

Still open before E2 can pass:
1. Verify the native prediction output and post-processing contracts for both detectors, including class-index remapping and canonical 640×640 xywh conversion, without accessing Test.
2. Review initialization/checkpoint compatibility and provenance using safe, non-executing inspection.
3. Qualify the actual target GPU/runtime, memory headroom, deterministic configuration, and resource ceiling.
4. Complete independent technical review of E2 evidence.
5. Close E1 through independent scientific review and controlled raw V4.4 ZIP archival.

Therefore `E2 = NOT PASSED / HOLD`; `E3 = HOLD`. Training and inference remain unauthorized.

### Replica reconciliation

A second corrected replica [52652740093](https://github.com/EZZALDEEN049/Y-PPE-Detection-RFDETR/actions/runs/52652740093), artifact 18200356145, also completed successfully. Its full Train/Validation metric report is identical to run 52652696857. Both artifacts were CRC-checked, backed up to the private owner-only Drive folder, and their SHA-256 values were verified against Drive metadata. The machine-readable summary lists both runs and checksums.


## 14. Actual target GPU/runtime qualification — pending manual Colab execution

The GitHub Actions qualification environment is CPU-only and cannot establish the user's intended Colab GPU model, VRAM, CUDA driver/runtime, or CUDA NMS kernel availability. Added:
- `tools/e2_gpu_runtime_preflight.py`
- `E2_GPU_RUNTIME_PREFLIGHT_INSTRUCTIONS_2026-12-30.md`

The script records the actual Python/PyTorch/TorchVision/Ultralytics/RF-DETR versions, CUDA/cuDNN/driver, GPU model and compute capability, total/free VRAM, deterministic/cuDNN/TF32 flags, native postprocessor imports, a small CUDA matrix operation, and a TorchVision CUDA NMS smoke. It does not load model weights, instantiate a detector, access images, train, or run inference. It does not install or upgrade packages.

**No target GPU report has been received.** E2 cannot pass hardware/runtime qualification until the script is run in the exact intended Colab runtime and its unmodified JSON report is archived. A CUDA smoke pass alone is not a full-model VRAM or throughput feasibility result; a separately authorized feasibility pilot and resource ceiling are still required after E1/E2 release.
