# Y-PPE Detection Research Repository

[Live execution and review register — opened 1 January 2027](research/y-ppe-q1/EXECUTION_REGISTER.md) · **E1 HOLD · E2 HOLD · E3 HOLD · Submission NO-GO**


## Y-PPE thesis-to-Q1 reassessment — 1 January 2027

**Latest verified status:** V4.4 has a technically verified bounded L1 build and manifest/ledger reconciliation, but independent scientific release is still pending. E2 synthetic contract checks (25/25), synthetic COCO AP checks (14/14), actual V4.4 COCO structural preflight, and two-replica actual Train/Validation YOLO/RF-DETR native data-loader checks have passed; native YOLO11m/RF-DETR Small head dimensions and index mapping have passed architecture-only checks; the actual V4.4 bbox AP and FNR/FPPI metric-contract tests using GT-derived fixtures have passed; native post-processing fixtures passed in run 52654956644. Real prediction validation, checkpoint loading and GPU/resource qualification remain open. E3 training has not started, no new paired model results exist, and the Q1 submission gate remains **NO-GO**. No current weighted progress percentage is asserted.

- [Latest Y-PPE status checkpoint — 30 December 2026](research/y-ppe-q1/STATUS_CHECKPOINT_2026-12-30.md)
- [Full GitHub evidence audit — 30 December 2026](research/y-ppe-q1/GITHUB_REPOSITORY_AUDIT_2026-12-30.md)
- [E1/E2 evidence archive register](research/y-ppe-q1/E1_EVIDENCE_ARCHIVE_REGISTER_2026-12-30.md)
- [E1 independent reviewer package](research/y-ppe-q1/E1_INDEPENDENT_REVIEW_PACKAGE_2026-12-30.md)
- [E2 real-data preflight plan](research/y-ppe-q1/E2_REAL_DATA_PREFLIGHT_PLAN_v0.2_2026-12-30.md)
- [Actual V4.4 structural preflight summary (JSON)](research/y-ppe-q1/E2_REAL_V44_STRUCTURAL_PREFLIGHT_SUMMARY_2026-12-30.json)
- [Actual YOLO/RF-DETR native adapter preflight summary (JSON)](research/y-ppe-q1/E2_NATIVE_ADAPTER_PREFLIGHT_SUMMARY_2026-12-30.json)
- [Native YOLO11m/RF-DETR Small head preflight summary (JSON)](research/y-ppe-q1/E2_NATIVE_HEAD_PREFLIGHT_SUMMARY_2026-12-30.json)
- [Actual V4.4 AP/FNR/FPPI metric-contract workflow](.github/workflows/y-ppe-e2-real-metric-contract.yml)
- [Actual V4.4 AP/FNR/FPPI metric-contract summary (JSON)](research/y-ppe-q1/E2_REAL_DATA_METRIC_CONTRACT_SUMMARY_2026-12-30.json)
- [Native YOLO/RF-DETR post-processing/output contract workflow](.github/workflows/y-ppe-e2-prediction-output-contract.yml)
- [Colab GPU runtime preflight script](research/y-ppe-q1/tools/e2_gpu_runtime_preflight.py)
- [Colab GPU runtime preflight instructions](research/y-ppe-q1/E2_GPU_RUNTIME_PREFLIGHT_INSTRUCTIONS_2026-12-30.md)
- [E2 native YOLO/RF-DETR adapter preflight](.github/workflows/y-ppe-e2-native-adapter-preflight.yml)
- [E2 independent technical review package (draft)](research/y-ppe-q1/E2_INDEPENDENT_TECHNICAL_REVIEW_PACKAGE_DRAFT_2026-12-30.md)
- [E2 actual V4.4 COCO preflight workflow](.github/workflows/y-ppe-e2-real-data-preflight.yml)
- [Y-PPE Q1 research hub](research/y-ppe-q1/README.md)
- [Historical progress checkpoint — 22 November 2026](research/y-ppe-q1/PROGRESS_CHECKPOINT_2026-11-22.md)
- [Q1–Q15 decision register](research/y-ppe-q1/DECISION_REGISTER_Q1_Q15.md)
- [Roboflow and SEER-PPE evidence audit](research/y-ppe-q1/ROBOFLOW_SEER_EVIDENCE_AUDIT_2026-11-22.md)
- [Updated YOLOv11m vs RF-DETR comparison protocol](docs/comparison_protocol.md)

The earlier 47% estimate belongs to the 22 November 2026 checkpoint and is historical, not the current project status. The Y-PPE Q1 reassessment is separate from the SRAC-PPE and SEER-PPE tracks below; evidence is not transferred across tracks without exact source/version identity.

**Metric caution:** the Roboflow overview metrics and model-linked export counts below are historical/platform records. They are not results from the new controlled V4.4 comparison and must not be presented as such.

> **Latest research — V27–V29; working manuscript v0.27 (22 November 2026):** [read the complete working paper](research/seer-ppe/MANUSCRIPT_MASTER.md) · [V27–V29 actual perturbation/timing report](research/seer-ppe/V27_V29_ACTUAL_XAI_AND_PERFORMANCE_REPORT_2026-11-22.md) · [latest checkpoint](research/seer-ppe/DUAL_TRACK_CHECKPOINT_2026-11-22_V29.md) · [editable Word v0.27](research/seer-ppe/exports/SEER_PPE_Research_Manuscript_v0.27_2026-11-22.docx) (export requested; verify CI before use).

> **V27:** 10 frozen target detections, 27 original-model passes, 9/10 target detections lost after Gaussian box blur; mean target drop 0.622325 vs control drop 0.008304. A5/A6 each used eight slots; no worker-safety superiority claim.
>
> **V28:** 30 archived repeat passes plus 30 unarchived first-attempt passes; black deletion lost 10/10, target-only insertion retained 7/10. These are one-step box perturbations, not progressive Faithfulness curves.
>
> **V29:** 10 direct hosted timing calls; mean request round-trip 1.5206 s, median 1.469 s. No provider-reported model time, process memory, Joules or financial usage available. Across V27–V29, 97 actual model calls were made; 30 first-attempt V28 outputs were not persisted and are excluded from analysis.

**Researcher:** Ezzaldeen Nabil Ghaleb Obadi Al-Tayar  
**Degree:** Master of Engineering Project Management  
**Institution:** Taiz University, Republic of Yemen

## Project Overview

This repository supports comparative research on AI-assisted Personal Protective Equipment (PPE) compliance monitoring for construction and occupational-safety applications. Two Roboflow projects are intentionally retained because they represent separate trained-model tracks over the Y-PPE data: a YOLOv11 Medium track and an RF-DETR Small track.

## Y-PPE Data — historical Roboflow platform snapshot

The repository's recorded Roboflow platform snapshot reports 17 object-detection classes and 5,577 generated images for each model-linked dataset version, while the Universe overview reports 2,327 source images. These are historical platform/export counts, not the V4.4 common research derivative. Generated/versioned image counts must be distinguished from original source-image counts in academic reporting.

## Historical Model Track A — YOLOv11 Medium

Public project:

https://universe.roboflow.com/master-fylfq/altayyar-0oflt-lafos-qqauz-ty5nh

- Workspace: `master-fylfq`
- Project: `altayyar-0oflt-lafos-qqauz-ty5nh`
- Model ID: `altayyar-0oflt-lafos-qqauz-ty5nh/1`
- Dataset version: `1`
- Architecture: YOLOv11 Object Detection (Medium)
- Classes: 17
- Historical Roboflow overview metrics: mAP@50 92.2%, Precision 95.3%, Recall 87.2% (platform-reported; not a new controlled result)

## Historical Model Track B — RF-DETR Small

Public project:

https://universe.roboflow.com/softyyemen/altayyar-0oflt-lafos-qqauz

- Workspace: `softyyemen`
- Project: `altayyar-0oflt-lafos-qqauz`
- Model ID: `altayyar-0oflt-lafos-qqauz/2`
- Dataset version: `2`
- Architecture: RF-DETR (Small)
- Classes: 17
- Historical Roboflow overview metrics: mAP@50 94.0%, Precision 94.4%, Recall 88.0% (platform-reported; not a new controlled result)

## Historical Model-Linked Export Configuration (not V4.4)

The repository's historical Roboflow dataset-page snapshot records the following configuration for both model-linked dataset versions:

- Total generated images: 5,577
- Train: 4,875 images (88%)
- Validation: 468 images (8%)
- Test: 234 images (4%)
- Preprocessing: Auto-Orient applied
- Resize: Stretch to 640 × 640
- Augmentation outputs per training example: 3
- Mosaic augmentation: applied

## Important Research Note

The two links are deliberately preserved as separate trained-model experiments. Do not overwrite one with the other or report them as a single model. Matching split counts and preprocessing settings strongly improve comparability, but they do not by themselves prove that the exact same image files belong to each train/validation/test partition.

For a defensible head-to-head comparison, verify split membership directly and use a common evaluation protocol. The detailed protocol is documented in `docs/comparison_protocol.md`.


## Current Q1 Common Dataset Candidate — V4.4

The V4.4 common research derivative is rebuilt from the unaugmented reference export `master-fylfq/altayyar-0oflt-lafos-qqauz-ty5nh/2`, then subjected to the documented exclusions and audits. It contains 2,193 images and 15,375 annotations across 17 used classes: Train 1,514 / 10,958; Validation 445 / 3,286; Test 234 / 1,131. It is a single common source-of-truth candidate intended for both newly trained models; the V4.4 build does not independently download and byte-compare the separate RF-DETR project version 3 export.

The V4.4 CI workflow retains JSON audit metadata, not the raw dataset ZIP. The archive is rebuilt in temporary runner storage and its SHA-256 is recorded in the report. A controlled long-term copy or deterministic materialization bundle is required before E2. The formal E1-L1 independent review remains pending, E2 remains on hold, and no new model training or inference is authorized. See the [full verification audit](research/y-ppe-q1/GITHUB_REPOSITORY_AUDIT_2026-12-30.md).

## Run Inference

Install dependencies:

```bash
pip install -r requirements.txt
```

Set your private Roboflow API key as an environment variable.

Windows PowerShell:

```powershell
$env:ROBOFLOW_API_KEY="YOUR_PRIVATE_API_KEY"
```

Linux/macOS:

```bash
export ROBOFLOW_API_KEY="YOUR_PRIVATE_API_KEY"
```

Run YOLOv11 inference:

```bash
python scripts/roboflow_inference.py --model yolo path/to/image.jpg
```

Run RF-DETR inference:

```bash
python scripts/roboflow_inference.py --model rfdetr path/to/image.jpg
```

## Download a Dataset Version

YOLOv11-linked project:

```bash
python scripts/download_dataset.py --project yolo
```

RF-DETR-linked project:

```bash
python scripts/download_dataset.py --project rfdetr
```

The scripts keep the two Roboflow project identifiers separate so their provenance is preserved.

## Verify Identical Train/Validation/Test Membership

After exporting/downloading both dataset versions into separate directories, run:

```bash
python scripts/compare_splits.py path/to/yolo_dataset path/to/rfdetr_dataset
```

The script calculates SHA-256 hashes for image files in each split and reports the intersection and mismatch counts. A strict controlled comparison should show identical membership for train, validation, and test, or both models should be re-evaluated on one common held-out test set.

## Metric Reporting Caution

The RF-DETR Universe overview currently reports mAP@50 = 94.0%. A separate free-text project description mentions 96.2% mAP@50 on an independent test set. The 96.2% figure should not be used as the principal comparison result until its evaluation artifact, test set, and procedure are documented.

## Security

Never commit Roboflow API keys, access tokens, passwords, or `.env` files to GitHub. Use environment variables or GitHub Actions secrets instead.

## Citation and Reporting

When reporting results, cite the exact Roboflow Universe project/model used and record the model ID, dataset version, split, preprocessing/augmentation settings, evaluation thresholds, and date of evaluation. Keep YOLOv11, RF-DETR, and any later XAI results as separate experimental records.

## Current SRAC-PPE Research Progress

The current **Trustworthy and Risk-Aware Vision Transformers for PPE Compliance Monitoring Under Domain Shift and Limited Data** project is tracked in [SRAC-PPE Research Progress Hub](research/srac-ppe/README.md). The canonical, dated status and remaining experimental gates are documented in [PROJECT.md](research/srac-ppe/PROJECT.md). This public tracking page does **not** include the full unpublished manuscript, private data, or model credentials.


### SEER-PPE continuation V04 — 21 November 2026

Latest **read-only** research checkpoint: [source-triage expansion, Train Case D preflight, and safe path gate](research/seer-ppe/DUAL_TRACK_CHECKPOINT_2026-11-21_V04.md). Three further Train↔Valid candidates were AI-screened (no pixel identity verdict); the four Train pilot Eval Cases remain incomplete; original RF-DETR data/model and sealed Test are untouched. [Path-hardened original-byte audit tool](research/seer-ppe/tools/source_pixel_hash_audit.py) has added negative tests, verified passing in [GitHub Actions run 44830713403](https://github.com/EZZALDEEN049/Y-PPE-Detection-RFDETR/actions/runs/44830713403). The actual original-image audit is still pending. **Research scoring gate remains CLOSED**.

### SEER-PPE V05 original Source-byte audit — 21 November 2026

**Verified:** The [six-image original Roboflow Source pilot](research/seer-ppe/SOURCE_ORIGINAL_PIXEL_PILOT_2026-11-21_V01.md) successfully measured real raw SHA-256, decoded RGB SHA-256 and dHash on 3 Train↔Valid pairs. All 6 originals decoded; none of those 3 pairs matched raw bytes or decoded RGB pixels. A [complete 2,093-image Train/Valid original audit](https://github.com/EZZALDEEN049/Y-PPE-Detection-RFDETR/actions/runs/44834307184) was triggered and remained **unverified/in progress at V05 checkpoint**. [V05 checkpoint](research/seer-ppe/DUAL_TRACK_CHECKPOINT_2026-11-21_V05.md). No Test accessed, model or annotations changed, or scoring readiness claimed.

### SEER-PPE V06 — full original Source audit verified (21 November 2026)

The [full read-only original-Source audit](research/seer-ppe/SOURCE_ORIGINAL_FULL_AUDIT_2026-11-21_V01.md) verified **2,093/2,093** Train/Valid originals, 0 missing/decode errors, no byte/RGB-equal Train↔Valid pairs, and **46** perceptually close pairs across 31 Valid images. The [merged 99-Valid-source curator queue](research/seer-ppe/SOURCE_FAMILY_REVIEW_QUEUE_2026-11-21_V06.md), [person-PPE handoff](research/seer-ppe/PERSON_PPE_HUMAN_REVIEW_HANDOFF_2026-11-21_V06.md), [paper v0.8](research/seer-ppe/MANUSCRIPT_MASTER.md) and [V06 checkpoint](research/seer-ppe/DUAL_TRACK_CHECKPOINT_2026-11-21_V06.md) are updated. **Five** previous source holds remain, **19** human worker links preserved, **Test** uninspected, and **scientific scoring not authorized**.

### SEER-PPE V09 — four Train-only conservative Workflow preflight calls completed

The original frozen RF-DETR 17-class model ran through the existing read-only [Conservative Review Cues v0.2 Workflow on four original Train cases](research/seer-ppe/TRAIN_ONLY_UNSCORED_PREFLIGHT_2026-11-21_V09.md). Predictions per case A/B/C/D: 5/16/29/1; person candidates 1/2/4/0. All associations/policies remain UNKNOWN; 19 researcher-approved wearer-item links and 38/42 saved human visual states were preserved ([readback snapshot](research/seer-ppe/PERSON_PPE_REFERENCE_LIVE_SNAPSHOT_2026-11-21_V09.md)). The [V09 remote CI gate passed](research/seer-ppe/GITHUB_ACTIONS_V09_VERIFIED_2026-11-21_V01.md); [paper v0.9](research/seer-ppe/MANUSCRIPT_MASTER.md) and [V09 checkpoint](research/seer-ppe/DUAL_TRACK_CHECKPOINT_2026-11-21_V09.md) are current. **Engineering only:** no mAP/F1/compliance/energy scores, no Test access and no original data/model mutations.
