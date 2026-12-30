# Y-PPE GitHub repository verification audit — 30 December 2026

## 1. Scope and method

This is a read-only verification of the public repository `EZZALDEEN049/Y-PPE-Detection-RFDETR`, default branch `main`, with targeted inspection of the complete `research/y-ppe-q1/` tree, the E1/E2 source files, workflow definitions, workflow-run metadata, and downloadable CI artifacts. The audit does not claim access to the private Roboflow key, raw source images outside the temporary CI run, or an uncommitted manuscript binary.

Repository metadata: public; default branch `main`; repository ID 1226827737. The 30 December status checkpoint and project README are the current Y-PPE status entry points. The top-level README had not been synchronized to that checkpoint at the start of this audit.

## 2. E1 V4.4 — CI and artifact verification

### Workflow execution
- Workflow: `.github/workflows/y-ppe-e1-l1-v4-4.yml`.
- Run: [47729039417](https://github.com/EZZALDEEN049/Y-PPE-Detection-RFDETR/actions/runs/47729039417), completed successfully on 7 December 2026.
- Both matrix jobs completed successfully: 146333884983 (replica a) and 146333885297 (replica b). Checkout, Python setup, dependency installation, V4.4 reconstruction/audit, and metadata-artifact upload all succeeded.
- Artifacts: 16021026235 (`y-ppe-e1-l1-v44-a`) and 16020696915 (`y-ppe-e1-l1-v44-b`). At audit time both were available and scheduled to expire on 6 January 2027.

### Independent artifact readback performed in this audit
Both V4.4 ZIP artifacts were downloaded and passed ZIP CRC testing. Their four JSON members were byte-identical across the two runner replicas, as shown by matching member SHA-256 values:
- `membership_manifest.json`: 593a3cb1c09b1593cd2eb9b83ee74bc82f7437004cb67523b7f391aa3a9f6012
- `exclusion_ledger.json`: a16c5868470f0fac8bfd953cb0cac310c15209bc85488c12bcad4fd806093cb9
- `report.json`: 5f5cc74c40c060bc8c91dd886dea4e692394ad76f8a0d6971148674e76779435
- `source_reconciliation.json`: 5a9285f10d748144d06e4174142b99f459e793b6df16b7f3f11f2418143dffe4

The two outer artifact ZIP files have different SHA-256 values, but all four contained evidence files are identical. This is not a discrepancy in the underlying evidence members.

### V4.3-to-V4.4 membership reconciliation
The prior V4.3 artifact 16016611027 was also downloaded and CRC-tested. Direct comparison of its manifest with both V4.4 manifests established:
- V4.3: 2,235 images (Train 1,546; Validation 455; Test 234).
- V4.4: 2,193 images (Train 1,514; Validation 445; Test 234).
- Exactly 42 V4.3 image records were removed; no new records were added.
- The 42 removed records match the V4.4 exclusion ledger exactly.
- The removed records account for exactly 741 annotations.
- Every retained manifest row is identical between V4.3 and V4.4.
- Test membership is unchanged.

The V4.4 counts reconcile to 15,375 annotations: Train 10,958; Validation 3,286; Test 1,131. The 2,193 retained records have 2,193 unique `(split, COCO image ID)` keys, byte hashes and decoded-RGB hashes. Image IDs are unique within each split (1,514 Train, 445 Validation, 234 Test) but are reused across separate split JSONs; there are 1,538 distinct bare COCO IDs across the combined manifest. The AP evaluator rejects duplicate IDs in one GT object, so E2 must evaluate one split at a time or namespace IDs before combining split files.

The executed V4.4 report records 1,132,136 cross-split image comparisons, zero exact byte/RGB cross-split matches, zero dHash64 candidates at the specified distance threshold, zero within-split exact duplicate excess, zero same-class near-box pairs at IoU >= 0.995, zero invalid/out-of-bounds boxes, zero dimension mismatches and zero unreferenced images. All 17 used classes are represented in each split. These are technical checks on the defined image/annotation representation; they do not prove independent acquisition sessions, sites, or semantic annotation validity.

### E1 limitations that remain
- The protocol v1.2 and ratification define L1 as bounded image nonidentity, not statistical or acquisition-level independence.
- 173 of 280 ordinary source-candidate pair rows still retain both sides; 11 priority Validation images remain. These are unresolved source-candidate relations, not authenticated duplicates and not proof of independence.
- No new raw visual adjudication was performed in the V4.4 round.
- The existing Test split is historically exposed. Its bytes/membership were preserved, but it is not a fresh external benchmark.
- The independent scientific reviewer record is blank. There is no reviewer identity, conflict declaration, evidence-inspection record, decision, date, signature, or authenticated approval.
- Therefore, **V4.4 has a verified technical build/audit result, but formal E1-L1 release remains HOLD**.

### Source-of-truth and archive-retention issue
The V4.4 builder `tools/e1_l1_rebuild_v4_4.py` downloads `REFS['yolo_ref_v2']`, defined in `tools/audit_historical_source_bridge_v2_1.py` as `master-fylfq/altayyar-0oflt-lafos-qqauz-ty5nh/2`. The V4.4 build does not download the separately defined `rf_ref_v3` export. This is acceptable as a single common source-of-truth for training/evaluating both new models, provided the manuscript states this lineage precisely; it must not be described as an independently verified byte-parity merge of both model-linked Roboflow exports.

The V4.4 workflow uploads only JSON metadata. The actual V4.4 dataset ZIP is created inside temporary runner storage and is not preserved in GitHub. The report records ZIP SHA-256 `626afb5754576a2f7f31e606fa25d05f7f0dc788dfa9b32288fa7b4cb6993272`, but the raw ZIP was not included in the artifacts and therefore its archive hash cannot be independently recomputed from the retained artifact download. The membership manifest and its image-level hashes were independently read back and verified. A controlled, access-restricted archival copy of the dataset or a reproducible materialization bundle is still needed before E2.

## 3. E2 — preflight verification

### CPU preflight
- Workflow: `.github/workflows/y-ppe-e2-cpu-preflight.yml`.
- Run: [47731998220](https://github.com/EZZALDEEN049/Y-PPE-Detection-RFDETR/actions/runs/47731998220), completed successfully on 7 December 2026.
- Artifact 16022381229 was downloaded and CRC-tested. Its two JSON members match the hashes recorded in the repository's E2 preflight record.
- The synthetic data/matching contract suite passed 25/25 checks.
- YOLO11m generic initialization candidate: 40,684,120 bytes; SHA-256 `d5ffc1a674953a08e11a8d21e022781b1b23a19b730afc309290bd9fb5305b95`. No publisher checksum was independently supplied in this workflow.
- RF-DETR Small generic initialization candidate: 386,045,550 bytes; SHA-256 `d81979a9213a2109345158ce9232668df4c1ae52e9b8db3f2ec0a8cbad959b33`; MD5 `fb37061c1af7bace359c91b723a8d5c1`, matching the checksum recorded in the Roboflow source.
- Neither weight file was deserialized or loaded. Files were temporary and removed at runner teardown.
- The runner was CPU-only; `nvidia-smi` was absent. No GPU reservation, CUDA runtime, training, inference, or real dataset read occurred.

### Shared COCO AP evaluator
- Workflow: `.github/workflows/y-ppe-e2-coco-ap-tests.yml`.
- Successful run: [52633947357](https://github.com/EZZALDEEN049/Y-PPE-Detection-RFDETR/actions/runs/52633947357), 29 December 2026.
- Job 162878944352 completed successfully; Python 3.11.11 and `pycocotools==2.0.10` were installed.
- Artifact 18190968598 was downloaded, CRC-tested, and its report read directly: 14/14 synthetic acceptance checks passed.
- The current evaluator source and workflow blobs are identical to those tested in the successful run.
- Three preceding attempts (52633269203, 52633404070, 52633492105) failed at the synthetic AP test step before the successful fourth attempt. The development history is retained; the successful run is the final verified state.
- The evaluator explicitly rejects crowd/ignore ground-truth annotations pending an approved policy. The real V4.4 data have not yet been audited and reported for those fields in the retained E1 summary. No real V4.4 predictions were evaluated.

### Actual V4.4 COCO structural preflight — completed 30 December 2026

- Workflow: `.github/workflows/y-ppe-e2-real-data-preflight.yml`.
- Successful run: [52644267325](https://github.com/EZZALDEEN049/Y-PPE-Detection-RFDETR/actions/runs/52644267325); artifact 18196322167, retained for 90 days and backed up to the private Drive evidence archive.
- The workflow rebuilt V4.4. The builder report reproduced the recorded archive digest `626afb5754576a2f7f31e606fa25d05f7f0dc788dfa9b32288fa7b4cb6993272`; the actual raw ZIP remained temporary and was not uploaded.
- Structural report: `STRUCTURAL_PREFLIGHT_PASS_NOT_E2_PASS`, zero blockers. The parser self-test passed 6/6 checks.
- Train: 1,514 images / 10,958 annotations; all 1,514 images decoded. Validation: 445 / 3,286; all 445 images decoded. Test: 234 / 1,131; only COCO metadata and archive member presence were inspected; zero Test image bytes were opened.
- All three COCO JSON SHA-256 values matched the frozen V4.4 references. All 17 used classes were present in every split. No empty images, missing/unreferenced files, decode errors, invalid dimensions, within-split duplicate IDs, orphan annotations, unknown categories, invalid/out-of-bounds boxes, missing/invalid area, or >1% bbox-area discrepancies were found.
- `iscrowd` and `ignore` were zero/valid in all splits. Segmentation was empty for most annotations and polygonal for a minority (Train 10,718/240; Validation 3,209/77; Test 1,099/32). The current evaluator is bbox-only; no segmentation AP is claimed, and bbox-only scoring must be explicitly frozen.
- Image IDs are reused 655 times and annotation IDs 4,239 times across separate split JSONs. They are unique within each split. All COCO evaluation must remain split-wise unless IDs are namespaced before combining.
- This structural audit does not test native YOLO/RF-DETR loaders, native head class order, transform parity, model outputs, GPU/runtime, or resource controls.

Thus, **E2 remains NOT PASSED / HOLD**. Synthetic acceptance tests and the actual-data structural preflight do not verify native YOLO/RF-DETR loaders, native detector-head class indices, model/runtime compatibility, post-processing parity, real prediction geometry, or the complete FNR/FPPI/AP scoring pipeline.

## 4. Manuscript and document inventory

The `research/y-ppe-q1/` tree contains the proposal, decision register, data audits, E1/E2 code, methods scaffold, internal review and manuscript revision log. It does not contain `Y_PPE_Q1_First_Manuscript_Draft_v0.1.docx` or `Y_PPE_Q1_First_Manuscript_Draft_v0.2.docx`. The only Y-PPE manuscript source currently in the repository is `source_documents/JOURNAL_MANUSCRIPT_SCAFFOLD_v0.1.md`, a methods-only scaffold whose Results section is intentionally empty. The v0.2 revision log reports an approximately 6,355-word, seven-table DOCX delivered as a conversation attachment, but the binary is not committed to GitHub and was not located in the targeted Drive search.

The available internal review of v0.1 is **MAJOR REVISION — NOT READY FOR SUBMISSION**. The v0.2 revision log documents changes but is not a fresh independent review of the v0.2 DOCX. The v0.1 scaffold title names RF-DETR only, whereas the v0.2 revision log says the subtitle was revised to name both RF-DETR Small and YOLOv11m. The exact v0.2 title must be confirmed from the actual DOCX before submission. Do not treat the scaffold as the current complete manuscript.

## 5. Documentation inconsistencies identified

1. The repository-level `README.md` still presented a 47% progress estimate and a 22 November 2026 status as current. This was stale relative to the 30 December Y-PPE checkpoint.
2. `DECISION_REGISTER_Q1_Q15.md` was still labelled last synchronized 22 November and did not record the later L1 ratification or the current E1/E2/E3 gate state.
3. The historical Roboflow overview metrics in the repository-level README (YOLO mAP@50 92.2%, RF-DETR mAP@50 94.0%) are platform overview records, not new controlled V4.4 results. They must remain explicitly labelled historical/platform-derived.
4. The V4.4 dataset lineage needs to identify the YOLO project version 2 unaugmented reference as the build input; the raw V4.4 archive is not retained in the repository.
5. The full editable Y-PPE manuscript binary is not archived in this repository. The v0.1 scaffold and v0.2 revision log are not substitutes.
6. Author display name and corresponding-author email need final confirmation from the author before submission; no current Y-PPE manuscript binary was available to verify the title-page metadata.

Following this audit, the top-level README, Y-PPE research README, 30 December status checkpoint and Q1–Q15 decision register were synchronized with the verified state. Historical checkpoint files dated 22 November are intentionally retained as historical records rather than overwritten. The 30 December status checkpoint now also records the split-scoped COCO ID constraint.

## 6. Required next actions

### Immediate preservation and governance
1. Before 6 January 2027, preserve the V4.3/V4.4/E2 CI artifacts in an access-controlled long-term archive. Do not place image filenames, source IDs or restricted metadata in a public repository without a data-rights review.
2. Preserve or deterministically rematerialize the V4.4 archive, verify its SHA-256 against the runner report, and record the exact source export version and access route.
3. Obtain an independent human scientific review and signed E1-L1 release decision. Internal assistant review and replicated CI jobs are not substitutes.

### E2 completion
4. Audit real V4.4 COCO fields for `iscrowd`, `ignore`, `segmentation`, area and annotation-ID uniqueness; approve a consistent crowd/ignore policy before scoring.
5. Build separate native YOLO11m and RF-DETR adapters; verify the full 17-class name-to-native-index mappings, image roster, box conventions, empty images, deterministic coordinate transforms and round-trip geometry on actual V4.4 Train/Validation data.
6. Pin exact package/runtime versions, verify the generic weight files again by SHA-256, inspect model architecture/head compatibility without training, and document pretraining provenance/limitations and licenses.
7. Secure an authorized GPU environment and approve a finite resource ceiling, accounting rules, common conditions where feasible, and all training/stopping/checkpoint-selection settings.
8. Freeze and review the complete common AP/FNR/FPPI evaluator and all post-processing/score-filtering/matching rules; then issue a formal E2 pass before any pilot or training.

### E3 and manuscript
9. After E2 passes, execute the prespecified feasibility/HPO and six final fits (three seeds per model: 11, 29, 47), preserving all logs and failures.
10. Generate paired predictions on the same eligible image roster, choose thresholds on Validation only, then conduct the locked Test analysis with historical Test exposure disclosed.
11. Reconstruct/retrieve the complete editable manuscript, reconcile its title with the approved two-model scope, update literature and novelty analysis, insert confirmed author metadata, and obtain a fresh scientific review after results are complete.

## Final audit disposition

- E1 V4.4 technical build and manifest/ledger reconciliation: **verified**.
- Formal E1-L1 independent scientific release: **HOLD**.
- E2 synthetic contract: **25/25 passed**.
- Shared COCO AP synthetic evaluator: **14/14 passed**.
- E2 native data/model integration and GPU qualification: **not verified**.
- E3 training and new paired empirical results: **not started**.
- Full Y-PPE manuscript DOCX in GitHub: **not present**.
- Q1 submission readiness: **NO-GO**.

### Native YOLO/RF-DETR adapter qualification — completed 30 December 2026

Two successful actual V4.4 Train/Validation native-loader runs:
- [52649767755](https://github.com/EZZALDEEN049/Y-PPE-Detection-RFDETR/actions/runs/52649767755), artifact 18199825102.
- [52649791765](https://github.com/EZZALDEEN049/Y-PPE-Detection-RFDETR/actions/runs/52649791765), artifact 18199362198.

Both native loaders passed:
- Train: 1,514 images / 10,958 annotations.
- Validation: 445 images / 3,286 annotations.
- All 17 class names and per-class counts matched.
- RF-DETR Roboflow COCO category IDs 1–17 were remapped to contiguous labels 0–16.
- Per-image class/box round-trip checks passed for 1,959 images per model.
- Native image tensor shape 3×640×640; deterministic no-augmentation / no-multi-scale qualification.
- No Test access, model weights, model instantiation, forward pass, training, inference, or GPU test.

The CPU loader-only environment was pinned to PyTorch 2.14.1+cpu and TorchVision 0.29.1+cpu to preserve the `torch.jit.script` API required by RF-DETR 1.10.1. This is not the final GPU training environment. Two metadata-only artifact replicas are CRC-checked and backed up in the private Drive evidence archive; SHA-256 checksums are in the archive register.

**Interpretation:** the actual Train/Validation native data-loader sub-gate passes. E2 remains NOT PASSED / HOLD because native prediction-head class order, real-prediction evaluator qualification, checkpoint compatibility, GPU/runtime/resource qualification, and independent E2 review remain open. E1 remains HOLD pending independent scientific review and raw V4.4 ZIP archival. E3 remains HOLD.

Machine-readable report: `E2_NATIVE_ADAPTER_PREFLIGHT_SUMMARY_2026-12-30.json`.

### Actual V4.4 bbox AP and FNR/FPPI metric-contract qualification — completed

Successful run [52652696857](https://github.com/EZZALDEEN049/Y-PPE-Detection-RFDETR/actions/runs/52652696857), artifact 18199514722:
- Actual Train/Validation COCO annotation metadata were passed through the shared bbox AP evaluator.
- Exact ground-truth-derived fixtures returned AP/AP50/AP75=1.0; empty detections returned AP=0.0; a controlled miss and a high-confidence unmatched FP reduced AP as expected.
- The one-miss class-wise FNR equalled exactly 1/886 on Train and 1/271 on Validation.
- One FP yielded exact pooled FPPI 1/1514 on Train and 1/445 on Validation. Perfect matching yielded FNR=0 and FPPI=0 for all six target classes.
- These are GT-derived evaluator contract fixtures only, not model predictions or model-performance results. No image bytes, Test data, model weights, forward pass, training, inference, or threshold selection were used.
- The original segmentation records were ignored only in the bbox-only derived target view; the source COCO annotations remain unchanged. No segmentation AP is claimed.
- The NumPy-to-JSON serialization defect from the first attempt was corrected; this successful run verifies the corrected reporting path.

This closes the actual-data bbox AP and FNR/FPPI metric-contract sub-gate only. Native model post-processing/prediction serialization, safe initialization/checkpoint compatibility, GPU/runtime/resource qualification, and independent E2 review remain open. E2 remains NOT PASSED / HOLD; E3 remains HOLD.

Machine-readable report: `E2_REAL_DATA_METRIC_CONTRACT_SUMMARY_2026-12-30.json`.

A second corrected replica [52652740093](https://github.com/EZZALDEEN049/Y-PPE-Detection-RFDETR/actions/runs/52652740093), artifact 18200356145, also passed and produced identical Train/Validation metric outputs. Both artifacts are preserved in the private Drive archive register.
