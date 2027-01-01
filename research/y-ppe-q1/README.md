# Y-PPE thesis-to-Q1 research track

[Live execution and review register — opened 1 January 2027](EXECUTION_REGISTER.md) · **E1 HOLD · E2 HOLD · E3 HOLD · Submission NO-GO**

**Canonical proposal:** Version 3.5.0 (22 November 2026), maintained in the research project workspace.  
**GitHub role:** public-safe progress, decision, and evidence checkpoint; not a mirror of the unpublished full manuscript or raw data.  
**Latest status checkpoint:** [30 December 2026](STATUS_CHECKPOINT_2026-12-30.md). The earlier 49% estimate dated 22 November is stale; no new weighted percentage is asserted.  
**Current status:** V4.4 has passed the documented technical checks for the bounded L1 scope, subject to independent human review. E2 synthetic tests, actual V4.4 COCO structural preflight, and two-replica actual Train/Validation YOLO/RF-DETR data-loader checks have passed. Native YOLO11m/RF-DETR Small head dimensions and index mapping have passed architecture-only checks. The actual V4.4 bbox AP and FNR/FPPI metric-contract tests using GT-derived fixtures have passed. Native post-processing fixtures passed in run 52654956644. Real prediction validation, checkpoint loading and GPU/resource qualification remain open; E2 is not passed. E3 has not started; publication remains NO-GO.

## Start here

- [Latest status checkpoint — 30 December 2026](STATUS_CHECKPOINT_2026-12-30.md)
- [Full GitHub evidence audit — 30 December 2026](GITHUB_REPOSITORY_AUDIT_2026-12-30.md)
- [E1/E2 evidence archive register — 30 December 2026](E1_EVIDENCE_ARCHIVE_REGISTER_2026-12-30.md)
- [E1 independent reviewer package — 30 December 2026](E1_INDEPENDENT_REVIEW_PACKAGE_2026-12-30.md)
- [E2 real-data preflight plan v0.2](E2_REAL_DATA_PREFLIGHT_PLAN_v0.2_2026-12-30.md)
- [Actual V4.4 structural preflight summary (JSON)](E2_REAL_V44_STRUCTURAL_PREFLIGHT_SUMMARY_2026-12-30.json)
- [Actual YOLO/RF-DETR native adapter preflight summary (JSON)](E2_NATIVE_ADAPTER_PREFLIGHT_SUMMARY_2026-12-30.json)
- [Native YOLO11m/RF-DETR Small head preflight summary (JSON)](E2_NATIVE_HEAD_PREFLIGHT_SUMMARY_2026-12-30.json)
- [Actual V4.4 AP/FNR/FPPI metric-contract workflow](../../.github/workflows/y-ppe-e2-real-metric-contract.yml)
- [Actual V4.4 AP/FNR/FPPI metric-contract summary (JSON)](E2_REAL_DATA_METRIC_CONTRACT_SUMMARY_2026-12-30.json)
- [Native YOLO/RF-DETR post-processing/output contract workflow](../../.github/workflows/y-ppe-e2-prediction-output-contract.yml)
- [Colab GPU runtime preflight script](tools/e2_gpu_runtime_preflight.py)
- [Colab GPU runtime preflight instructions](E2_GPU_RUNTIME_PREFLIGHT_INSTRUCTIONS_2026-12-30.md)
- [Native prediction output contract script](tools/e2_prediction_output_contract.py)
- [Actual V4.4 metric-contract script](tools/e2_real_data_metric_contract.py)
- [E2 native YOLO/RF-DETR adapter preflight workflow](../../.github/workflows/y-ppe-e2-native-adapter-preflight.yml)
- [E2 independent technical review package (draft)](E2_INDEPENDENT_TECHNICAL_REVIEW_PACKAGE_DRAFT_2026-12-30.md)
- [E2 native adapter preflight script](tools/e2_native_adapter_preflight.py)
- [E2 actual V4.4 COCO structural preflight tool](tools/e2_real_data_preflight.py)
- [E2 actual V4.4 COCO structural preflight workflow](../../.github/workflows/y-ppe-e2-real-data-preflight.yml)
- [Historical progress checkpoint — 22 November 2026](PROGRESS_CHECKPOINT_2026-11-22.md)
- [Decision register Q1–Q15](DECISION_REGISTER_Q1_Q15.md)
- [Roboflow and SEER-PPE evidence audit](ROBOFLOW_SEER_EVIDENCE_AUDIT_2026-11-22.md)
- [Machine-readable project state](PROJECT_STATE_2026-11-22.json)
- [Internal peer review of manuscript v0.1](MANUSCRIPT_PEER_REVIEW_v0.1_2026-11-22.md)
- [Manuscript v0.2 revision log](MANUSCRIPT_REVISION_LOG_v0.2_2026-11-22.md)
- [Latest session handoff — complete repository inventory v0.5](SESSION_HANDOFF_2026-11-22_v0.5.md)
- [Complete research results inventory](RESEARCH_RESULTS_INVENTORY_2026-11-22.md)
- [Canonical master proposal v3.5.0 — archived text](source_documents/MASTER_PROPOSAL_v3.5.0.md)
- [Journal manuscript scaffold v0.1](source_documents/JOURNAL_MANUSCRIPT_SCAFFOLD_v0.1.md)
- [Research tracker v2.6.0 — extracted workbook](source_documents/Y_PPE_Research_Tracker_v2.6.0_EXTRACTED.md)
- [Previous session handoff — complete E1/E2 status v0.4](SESSION_HANDOFF_2026-11-22_v0.4.md)
- [Historical COCO export retrieval status](E1_HISTORICAL_COCO_EXPORT_RETRIEVAL_2026-11-22.md)
- [Previous session handoff — E1 continuation v0.3](SESSION_HANDOFF_2026-11-22_v0.3.md)
- [Current Roboflow dataset parity](Y_PPE_CURRENT_DATASET_PARITY_2026-11-22.json)
- [SEER V13 source-overlap transfer to Y-PPE](Y_PPE_SEER_V13_SOURCE_OVERLAP_TRANSFER_2026-11-22.json)
- [Previous session handoff — manuscript v0.2 and icon](SESSION_HANDOFF_2026-11-22_v0.2.md)
- [Research icon (SVG)](assets/Y_PPE_Research_Icon.svg)
- [Repository-level YOLOv11m vs RF-DETR comparison protocol](../../docs/comparison_protocol.md)

## Latest saved session

The 30 December 2026 checkpoint and GitHub audit provide historical context. V4.4 has 2,193 images and 15,375 annotations and remains conditional on independent human E1-L1 review. The V4.4 builder uses the unaugmented reference export from the YOLO project version 2 as its single source-of-truth input; the V4.4 workflow retains JSON metadata only, not the raw dataset ZIP. The E2 synthetic data/matching contract passed 25/25 tests; the shared COCO bbox AP evaluator passed 14/14 synthetic checks in GitHub Actions run 52633947357. These are software-fixture results only. The loader and architecture checks above do not establish pretrained weight compatibility or GPU readiness. Training and paired predictions remain pending. E2 and E3 are on hold; publication remains NO-GO.

The manuscript v0.2 revision log records an approximately 6,355-word DOCX delivered as a conversation attachment, but the binary is not committed to this repository and was not located in the current Google Drive search. The methods-only scaffold is not a substitute for the full manuscript. The v0.1 scaffold title names RF-DETR only, while the v0.2 revision log says the title/subtitle was revised to name both RF-DETR Small and YOLOv11m; the exact current title must be checked against the actual v0.2 DOCX before submission. See the dated checkpoint and full GitHub audit for the complete remaining-work sequence.


## Scope separation

This folder tracks the **Y-PPE thesis-to-Q1 comparative reassessment** titled *From Aggregate Accuracy to Safety-Relevant Reliability*. It is distinct from:
- research/seer-ppe/: the separate SEER-PPE study and its source/prediction audits.
- research/srac-ppe/: the separate SRAC-PPE worker-level risk-adaptive research track.
- cross_domain_reliability/: the separate cross-domain study workspace.

Evidence may be reused across tracks only after exact dataset/model/version identity and admissible scope are established. A successful audit in one track does not automatically establish a gate in another.

## Research guardrails

1. Historical thesis/paper/platform metrics are not new experimental results.
2. Matching dataset counts and preprocessing do not prove identical split membership.
3. Source-image identity, scene/session independence, site independence, and external independence are different claims.
4. Q5 thresholds must be selected on eligible validation data only.
5. Q14 subgroup analysis is conditional on pre-existing verified metadata or mechanically derived GT-box scale; no new human visual labels are authorized under Q12 Option A.
6. A paired RF-DETR/YOLOv11m result requires both models' predictions on the same admissible images, using the same reference annotations and frozen matching rules.
7. Do not publish API keys, temporary export URLs, raw private images, or model-weight binaries in this public repository.
