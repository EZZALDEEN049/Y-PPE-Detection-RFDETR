# Y-PPE Q1 manuscript status checkpoint — 30 December 2026

## Executive status
**Publication decision: NO-GO.** The research design and bounded L1 dataset work are substantially advanced. V4.4 has passed the documented technical checks for the ratified L1 scope, subject to an independent human review that has not been signed. E2 is partially prepared; its synthetic tests pass, but real-data adapter validation, native model compatibility, common evaluator validation on actual predictions, and GPU/resource qualification remain incomplete. E3 has not started. No new comparative performance results exist.

## Manuscript artifacts and review
- The project record identifies the initial Word draft v0.1 as approximately 5,081 words, delivered as a conversation attachment.
- The manuscript revision log records v0.2 as approximately 6,355 words and seven tables, with a revised subtitle naming both RF-DETR Small and YOLOv11m. The DOCX was delivered as a conversation attachment and was not committed as a binary to this public repository.
- The current repository contains a methods-only manuscript scaffold v0.1. It explicitly leaves Results empty and is not a submission-ready manuscript.
- The v0.1 internal peer review decision was **MAJOR REVISION — NOT READY FOR SUBMISSION**. The v0.2 revision log records revisions but does not constitute a new independent review of the v0.2 binary.
- A full GitHub tree inspection found no Y-PPE v0.1/v0.2 manuscript DOCX in this repository. Targeted Google Drive searches also did not locate the binary. The earlier conversation attachment may still exist in that conversation, but the file could not be retrieved in this session. Do not claim that the full editable DOCX is currently archived in GitHub or Drive.
- The v0.1 scaffold title names RF-DETR only, whereas the v0.2 revision log says the subtitle was changed to name both RF-DETR Small and YOLOv11m. The exact v0.2 title must be checked against the actual DOCX before submission.
- The prior README estimate of 49% is based on a 22 November checkpoint and is stale. No new weighted completion percentage is asserted here. The repository-level README and Q1–Q15 decision register were synchronized on 30 December; see `GITHUB_REPOSITORY_AUDIT_2026-12-30.md`.

## Author metadata supplied
The thesis/project records identify Ezzaldeen Nabil Ghaleb Obadi Al-Tayyar and Faculty of Engineering and Information Technology, Taiz University, Yemen. The abbreviated display form used in some working records and the corresponding-author email must be confirmed by the author before submission. No current Y-PPE manuscript binary was available to verify title-page metadata.

## E1 — data and provenance

- The V4.4 builder retrieves the unaugmented reference export `master-fylfq/altayyar-0oflt-lafos-qqauz-ty5nh/2` (the `yolo_ref_v2` source in `audit_historical_source_bridge_v2_1.py`). It does not download the separately defined RF-DETR `rf_ref_v3` export during the V4.4 rebuild. This is a single common source-of-truth candidate for both new models, not an independently verified byte-parity merge of two model-linked exports.
- The V4.4 workflow stores four JSON metadata members, not the raw dataset ZIP. The ZIP is created in temporary runner storage; its reported SHA-256 is `626afb5754576a2f7f31e606fa25d05f7f0dc788dfa9b32288fa7b4cb6993272`, but the actual archive was not retained in the CI artifact and cannot now be rehashed from that artifact. A controlled archive or reproducible materialization bundle is required before E2.
- V4.4 contains 2,193 images and 15,375 annotations across 17 used classes: Train 1,514 images / 10,958 annotations; Validation 445 / 3,286; Test 234 / 1,131.
- The V4.4 build and audit evidence report matching metadata artifacts across two independent CI jobs. A separate 30 December artifact readback verified ZIP CRCs, identical member hashes across both V4.4 replicas, 2,193 unique split-scoped (split, COCO image ID) keys, byte hashes and RGB hashes, and exact V4.3-to-V4.4 reconciliation: 42 exclusions / 741 annotations, no additions, all retained manifest rows identical, and unchanged Test membership.
- The risk disposition is limited to the ratified L1 scope. It does not prove acquisition/session/site independence or semantic validity of every annotation. 173 ordinary candidate source-pair rows still retain both sides; they are not authenticated source links or confirmed leakage.
- Internal technical re-check recommends acceptance for a finite-cohort descriptive L1 study. The ratified protocol explicitly requires an independent scientific review. The reviewer decision record remains blank: no reviewer identity, signed decision, date, or authenticated approval is present.
- **E1 status: technical candidate PASS; formal E1-L1 release HOLD pending independent human review.**

## E2 — model eligibility and experimental control
- Intended models: YOLO11m and RF-DETR Small. Historical Y-PPE-tuned checkpoints are not eligible as initialization for the new primary comparison because historical training exports show Train/Test overlap and non-identical training realizations.
- Generic COCO-pretrained initialization candidates were downloaded and SHA-256 hashed in an ephemeral GitHub Actions runner, but not deserialized or loaded. RF-DETR's MD5 matched the published checksum in the Roboflow source code; YOLO11m's digest was computed locally without an independently verified publisher checksum. The downloaded files were ephemeral and must be re-fetched and re-hashed before any authorized training.
- Proposed common class-name mapping covers all 17 classes. Native detector-head index mapping and pinned-runtime compatibility have not been verified.
- The synthetic data/matching contract suite passed 25/25 checks. This is software-fixture evidence, not a test of actual V4.4 loaders or model inference.
- A shared COCO bbox AP evaluator using pycocotools 2.0.10 passed 14/14 synthetic acceptance checks in GitHub Actions run 52633947357 (29 December 2026), artifact 18190968598. This verifies defined synthetic cases only. No real V4.4 predictions were evaluated. Crowd/ignore annotations are explicitly rejected pending a documented policy; their presence in the real data has not been resolved by this test.
- Real V4.4 Train/Validation conversion through native YOLO/RF-DETR loaders, deterministic coordinate round-trips, native class-index mapping, full prediction confidence/post-processing compatibility, and actual-data evaluator integration remain open. COCO image IDs are unique within each split but are reused across separate split JSONs; evaluation must remain split-wise or IDs must be namespaced before any combined-split evaluator input.
- The tested GitHub Actions environment was CPU-only. No GPU allocation, CUDA runtime, training environment lock, or numerical GPU-hour budget has been verified.
- **E2 status: NOT PASSED / HOLD.**

## E3 and downstream analyses
- No new training or inference has been run.
- No paired YOLO11m/RF-DETR predictions on a common admissible roster exist.
- No new validation-selected thresholds, FNR/FPPI comparison, mAP comparison, paired uncertainty estimates, or test results exist.
- The three final seeds 11, 29, and 47 per model remain a planned protocol, not completed experiments.
- E4/Q14 subgroup robustness, E5 resource profiling, and E6 sensitivity analyses have not been executed for the new controlled study.

## Remaining work, in strict order
1. Obtain an actual independent human review of the V4.4 L1 evidence packet; record reviewer identity/role, conflict declaration, inspected evidence, decision, rationale, date, and authenticated approval. Do not self-sign this record.
2. After E1 release, test actual V4.4 Train/Validation exports with native YOLO and RF-DETR data loaders. Verify image roster, all 17 class indices, box conventions, transforms, annotation counts, empty-image handling, and deterministic round-trip geometry. Keep Test inaccessible to tuning.
3. Complete and freeze the common COCO AP/FNR/FPPI evaluator policy, including crowd/ignore treatment, score filtering, NMS/post-processing, maximum detections, deterministic ordering, class-exact one-to-one matching, and denominators. Run real-data structural checks before any model inference.
4. Verify generic initialization files again by SHA-256; pin exact framework/model/library versions; verify architecture/head compatibility and document pretraining provenance limitations and licenses.
5. Secure and test an authorized GPU environment. Define a finite, documented resource ceiling, common accelerator conditions where feasible, actual GPU-hour accounting, batch/accumulation/precision settings, and stopping/selection rules. Equal epochs alone do not establish equal compute.
6. Freeze the E2 protocol and obtain an explicit E2 pass before any pilot or training. No training is authorized now.
7. Only after E2 passes, run the prespecified feasibility/HPO stages and then three final independent fits per model with seeds 11, 29, 47. Preserve all run logs and failures; do not select or drop seeds based on outcome.
8. Generate paired predictions on the same eligible image roster; select thresholds on Validation only; then conduct the locked Test evaluation and paired descriptive uncertainty analysis.
9. Revise the manuscript using actual admissible results, update the external literature search and novelty assessment, verify all references/DOIs, finalize ethics/data-rights and reproducibility statements, insert the author information, and obtain a fresh internal review before selecting a target journal and submission format.

## Primary project records
- V4.4 audit and L1 protocol: `research/y-ppe-q1/E1_V44_L1_EXECUTED_AUDIT_2026-12-07.json`, `E1_COMMON_CLEAN_DATASET_PROTOCOL_v1.2_L1.md`.
- Independent review packet and E2 gate: `E1_L1_INDEPENDENT_REVIEW_PACKET_AND_E2_GATE_2026-12-07.md`.
- E2 synthetic contract and weight fingerprints: `E2_CPU_PREFLIGHT_EXECUTED_2026-12-07.json`.
- COCO AP evaluator: `tools/e2_coco_ap_evaluator.py`; CI workflow `.github/workflows/y-ppe-e2-coco-ap-tests.yml`; successful synthetic run 52633947357, artifact 18190968598.
- Manuscript review and revision: `MANUSCRIPT_PEER_REVIEW_v0.1_2026-11-22.md`, `MANUSCRIPT_REVISION_LOG_v0.2_2026-11-22.md`, `source_documents/JOURNAL_MANUSCRIPT_SCAFFOLD_v0.1.md`.

## Final status
**Research design:** substantially prepared.  
**Dataset:** V4.4 technical L1 candidate complete; independent review pending.  
**Model eligibility/control:** partially prepared; E2 not passed.  
**New experiments/results:** none.  
**Submission readiness:** NO-GO.

## Execution update — evidence preservation and E2 real-data audit (30 December 2026)

- Seven CI evidence ZIPs (V4.3 A/B, V4.4 A/B, E2 CPU preflight, COCO AP synthetic tests, and the new real-data preflight report) were downloaded, ZIP-CRC checked, SHA-256 hashed, uploaded to a private owner-only Google Drive archive, and read back through Drive metadata. Inventory and checksums are in `E1_EVIDENCE_ARCHIVE_REGISTER_2026-12-30.md`. The archive contains metadata evidence only, not the raw V4.4 dataset ZIP.
- The independent reviewer package and blank sign-off form are available in `E1_INDEPENDENT_REVIEW_PACKAGE_2026-12-30.md`. No independent reviewer identity, conflict declaration, evidence-inspection record, decision, or signature has been supplied; E1 remains HOLD.
- Added `tools/e2_real_data_preflight.py` and workflow `.github/workflows/y-ppe-e2-real-data-preflight.yml`. The parser self-test passed 6/6 checks.
- The first preflight attempt 52643592726 exposed that the V4.4 builder deleted its archive at temporary-directory cleanup. The second attempt 52643992159 exposed a missing `shutil` import in the new handoff. Both implementation defects were corrected; the failures are retained in Actions history and are not treated as data-audit results.
- Third attempt [52644267325](https://github.com/EZZALDEEN049/Y-PPE-Detection-RFDETR/actions/runs/52644267325) completed successfully. Actual V4.4 structural preflight status: `STRUCTURAL_PREFLIGHT_PASS_NOT_E2_PASS`, zero blockers. Counts and all three frozen COCO JSON hashes matched; all Train/Validation images decoded; all 17 classes were present; no invalid boxes, missing/invalid areas, orphan annotations, crowd/ignore records, missing files, or unreferenced files were found. No Test image bytes were opened.
- The audit found 655 image-ID reuses and 4,239 annotation-ID reuses across split JSONs. These are cross-split namespace collisions, not within-split duplicates; all evaluation must remain split-wise unless IDs are namespaced. Segmentation is empty for most annotations and polygonal for a minority; the current evaluator is bbox-only, so no segmentation AP may be claimed and bbox-only scoring must be explicitly frozen.
- The actual-data structural audit does not test native YOLO/RF-DETR loaders, native class-head order, transforms, predictions, GPU/runtime, or resource controls. E2 remains NOT PASSED / HOLD; E3 remains HOLD.
- The raw V4.4 dataset archive is still not preserved in a controlled long-term location. The rebuilt runner report reproduced the recorded ZIP digest `626afb5754576a2f7f31e606fa25d05f7f0dc788dfa9b32288fa7b4cb6993272`, but the raw ZIP was not included in the retained artifact and its bytes have not been independently rehashed after archival. Do not describe the raw V4.4 ZIP as backed up.


- Added `tools/e2_native_adapter_preflight.py` and `.github/workflows/y-ppe-e2-native-adapter-preflight.yml` to test the actual Train/Validation data paths with Ultralytics 8.4.156 and RF-DETR 1.10.1. The workflow is CPU-only, uses no model weights, and does not train, infer, or access Test. Runs [52646113948](https://github.com/EZZALDEEN049/Y-PPE-Detection-RFDETR/actions/runs/52646113948) and [52646141522](https://github.com/EZZALDEEN049/Y-PPE-Detection-RFDETR/actions/runs/52646141522) are in progress at this checkpoint; no native-adapter result is claimed yet.
- The machine-readable, public-safe structural result is `E2_REAL_V44_STRUCTURAL_PREFLIGHT_SUMMARY_2026-12-30.json`.

## Native adapter diagnostic update — 30 December 2026

- The first two native adapter runs (52646113948 and 52646141522) exposed a test-harness defect: an empty dictionary was passed as Ultralytics `hyp`. The adapter was corrected to use the pinned Ultralytics `DEFAULT_CFG`.
- The subsequent actual-data runs (52647760196 and 52648170432) passed the complete Ultralytics Train/Validation loader checks: 1,514/1,514 Train images and 10,958/10,958 annotations; 445/445 Validation images and 3,286/3,286 annotations; exact per-image class/box round-trip checks passed for all 1,959 images. The overall workflow then failed at RF-DETR import, not in the YOLO adapter.
- The retained RF-DETR traceback identifies a dependency/API incompatibility: the resolver selected PyTorch 2.16.0, which removed `torch.jit.script`, while pinned RF-DETR 1.10.1 imports it. This is confirmed by the official PyTorch 2.16 release notes. It is not a V4.4 data-integrity failure.
- The CPU-only CI workflow now explicitly pins PyTorch 2.14.1 and TorchVision 0.29.1 from the official CPU wheel index, while retaining Ultralytics 8.4.156 and RF-DETR 1.10.1. A pre-loader smoke test verifies the exact framework versions, the required TorchScript API, and RF-DETR imports. The script now records framework versions and gives an explicit compatibility error if the API is absent.
- Revalidation runs [52649767755](https://github.com/EZZALDEEN049/Y-PPE-Detection-RFDETR/actions/runs/52649767755) and [52649791765](https://github.com/EZZALDEEN049/Y-PPE-Detection-RFDETR/actions/runs/52649791765) were started after the correction and are in progress at this checkpoint. No RF-DETR native-loader pass is claimed yet.
- This CPU-only dependency pin is limited to data-loader qualification. It does not select the final Colab/GPU training stack; GPU/runtime compatibility must be separately tested and frozen.
- E1 remains HOLD pending independent human review. E2 remains NOT PASSED / HOLD pending RF-DETR adapter completion, real-prediction evaluator validation, and runtime/resource checks. E3 remains HOLD; no training or inference has been authorized.


## Native Train/Validation adapters — successful two-replica result (30 December 2026)

- Corrected the CPU CI framework mismatch by pinning PyTorch 2.14.1+cpu and TorchVision 0.29.1+cpu for the loader-only qualification environment. The exact package smoke test passed and confirmed `torch.jit.script` plus successful RF-DETR imports. Ultralytics 8.4.156 and RF-DETR 1.10.1 remain pinned.
- Two independent workflows passed all steps: [52649767755](https://github.com/EZZALDEEN049/Y-PPE-Detection-RFDETR/actions/runs/52649767755) and [52649791765](https://github.com/EZZALDEEN049/Y-PPE-Detection-RFDETR/actions/runs/52649791765).
- YOLO and RF-DETR both loaded Train 1,514/1,514 images and 10,958/10,958 annotations; Validation 445/445 images and 3,286/3,286 annotations.
- Both native data paths matched all 17 class names and class counts. COCO IDs 1–17 were mapped to contiguous labels 0–16 in RF-DETR. Per-image class/box round-trip checks passed for all 1,959 Train/Validation images per model; native image tensors were 3×640×640. The two replicas reconciled to identical data-loader outputs.
- No Test split was accessed; no weights were loaded; no model was instantiated; no forward pass, training, inference, or GPU test occurred. The native data-loader sub-gate is PASS, but E2 is still NOT PASSED / HOLD.
- Both successful metadata-only workflow ZIPs were CRC-checked and uploaded to the private owner-only Drive evidence archive. Their Drive SHA-256 values match the source ZIPs. The archive register now contains nine CI evidence ZIPs and records both new replicas.
- Machine-readable summary: `E2_NATIVE_ADAPTER_PREFLIGHT_SUMMARY_2026-12-30.json`.
- Remaining E2 gates: instantiate detector architectures without loading training weights to verify native head class order; validate the shared AP/FNR/FPPI evaluator against real native predictions on Train/Validation; verify checkpoint/initialization compatibility; qualify GPU/runtime and resource controls; obtain independent technical review.
- E1 remains HOLD pending independent scientific reviewer sign-off and controlled preservation of the raw V4.4 dataset ZIP. E3 remains HOLD; no training or inference is authorized.


## Native head and metric-contract update — 30 December 2026

- Native architecture-only head audit [52651540427](https://github.com/EZZALDEEN049/Y-PPE-Detection-RFDETR/actions/runs/52651540427) passed. YOLO11m `Detect.nc=17`; RF-DETR Small `class_embed.out_features=18` (17 foreground + no-object index 17), with all 13 two-stage encoder class heads also 18. No weights, forward pass, images, Test, training, or inference were used. Summary: `E2_NATIVE_HEAD_PREFLIGHT_SUMMARY_2026-12-30.json`.
- The CPU contract workflow [52651883569](https://github.com/EZZALDEEN049/Y-PPE-Detection-RFDETR/actions/runs/52651883569) passed 25/25 synthetic tests after the bbox-only segmentation policy correction. The same artifact contains initialization weight fingerprints only: YOLO11m SHA-256 `d5ffc1a674953a08e11a8d21e022781b1b23a19b730afc309290bd9fb5305b95`; RF-DETR Small SHA-256 `d81979a9213a2109345158ce9232668df4c1ae52e9b8db3f2ec0a8cbad959b33`, with publisher MD5 match. Neither weight file was loaded; the runner had no GPU.
- First actual-data metric-contract run [52652077758](https://github.com/EZZALDEEN049/Y-PPE-Detection-RFDETR/actions/runs/52652077758) reached the metric calculation but failed when serializing a NumPy IoU-threshold array to JSON. This is a report-serialization defect, not a metric result. The evaluator now converts threshold arrays to JSON-native lists, and the report writer has a NumPy-safe serializer.
- The FNR/FPPI matching implementation was indexed by image/class to avoid repeated full-list scans during full Train/Validation checks.
- Corrected actual-data metric-contract runs [52652696857](https://github.com/EZZALDEEN049/Y-PPE-Detection-RFDETR/actions/runs/52652696857) and [52652740093](https://github.com/EZZALDEEN049/Y-PPE-Detection-RFDETR/actions/runs/52652740093) are in progress at this checkpoint. No real-data AP/FNR/FPPI result is asserted until the reports are retrieved and reconciled.
- E1 remains HOLD pending independent human review and controlled raw V4.4 ZIP archival. E2 remains NOT PASSED / HOLD; native loaders and head dimensions/index mapping have passed, but metric-contract, prediction serialization/post-processing, GPU/runtime/resource, and independent technical review remain open. E3 remains HOLD.


## Actual-data metric-contract result — PASS (30 December 2026)

- Successful workflow [52652696857](https://github.com/EZZALDEEN049/Y-PPE-Detection-RFDETR/actions/runs/52652696857), artifact 18199514722, status `REAL_DATA_METRIC_CONTRACT_PASS_NOT_E2_PASS`.
- On actual V4.4 Train (1,514 images / 10,958 annotations) and Validation (445 / 3,286), the shared COCO bbox evaluator returned AP/AP50/AP75=1.0 for exact ground-truth-derived detections and AP=0.0 for empty detections. A controlled missed annotation and a high-confidence unmatched false positive reduced AP as expected.
- The one-miss FNR matched its exact class-wise denominator: Train 1/886 and Validation 1/271. One false positive produced exact pooled FPPI 1/1514 on Train and 1/445 on Validation. Exact-match FNR/FPPI were zero across all six target classes.
- These are deterministic GT-derived contract fixtures, **not YOLO/RF-DETR predictions and not model-performance results**. No image bytes, Test data, model weights, forward pass, training, inference, or threshold selection were used.
- The first metric run [52652077758](https://github.com/EZZALDEEN049/Y-PPE-Detection-RFDETR/actions/runs/52652077758) exposed a NumPy-to-JSON serialization defect after metric calculation. The evaluator/report serialization was corrected; successful run 52652696857 verifies the corrected path.
- Full machine-readable summary: `E2_REAL_DATA_METRIC_CONTRACT_SUMMARY_2026-12-30.json`. Artifact was CRC-checked, uploaded to private owner-only Drive, and SHA-256 reconciled.
- A second corrected replica [52652740093](https://github.com/EZZALDEEN049/Y-PPE-Detection-RFDETR/actions/runs/52652740093) remains in progress at this checkpoint.
- E2 still remains NOT PASSED / HOLD. Remaining gates: native prediction serialization/post-processing contract; safe initialization/checkpoint compatibility review; actual GPU/runtime/resource qualification; independent E2 technical review. E1 remains HOLD pending independent human review and raw V4.4 ZIP archival. E3 remains HOLD.


- Second corrected metric-contract replica [52652740093](https://github.com/EZZALDEEN049/Y-PPE-Detection-RFDETR/actions/runs/52652740093), artifact 18200356145, also completed successfully. Its full Train/Validation metric report is identical to run 52652696857. Both ZIPs are CRC-checked and backed up to private Drive; the archive register now contains thirteen verified metadata evidence ZIPs.
