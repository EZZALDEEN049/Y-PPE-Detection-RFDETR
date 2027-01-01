# Y-PPE Detection | Execution and review register

**Opened 2027-01-01 · YOLO11m vs RF-DETR Small · V4.4 · E1 HOLD · E2 HOLD · E3 HOLD · Submission NO-GO**

This is the live execution record for the [Q1–Q15 decisions](DECISION_REGISTER_Q1_Q15.md). Dated evidence remains historical. Baseline [26143e6](https://github.com/EZZALDEEN049/Y-PPE-Detection-RFDETR/commit/26143e602171f7dabc4f0c0650f28dbec88ecabc). No comparative results exist. No training or inference is authorized. The register records decisions and does not enforce runtime permissions.

## Release rules

Read rows in order. HOLD means an unresolved requirement. BLOCKED means a prerequisite has not been released. Only CLOSED with linked evidence and a recorded decision releases the next row for consideration. No automatic promotion from CI. No completion percentage. Preserve unsuccessful runs and adverse findings. Reopen affected rows and suspend downstream releases after changes to data, code, weights or protocol that invalidate evidence.

For every change append an entry below, then update the corresponding row. Use a versioned path or immutable run/commit ID for each required record. Proposed filenames below describe deliverables, not existing evidence. Keep restricted images, archives, signatures, personal details and access URLs private. Publish only permitted metadata, hashes and opaque approval references.

| ID | Task | State | Evidence on file / review outcome | Required files and release decision |
|---|---|---|---|---|
| 01 | E1 data | HOLD | [Archive inventory](E1_EVIDENCE_ARCHIVE_REGISTER_2026-12-30.md) · [hash-matched reconstruction and private restore verified](E1_E2_REPLAY_2027-01-01.md) · unsigned | Accept documented reconstruction route and obtain [independent E1 form](E1_INDEPENDENT_REVIEW_PACKAGE_2026-12-30.md) signed ACCEPT RESTRICTED L1 with no unresolved blockers |
| 02 | E2 comparison | HOLD | [14 artifacts and both weight hashes checked](E1_E2_REPLAY_2027-01-01.md) · independent decision pending | A–F evidence bundle, runtime and weight reports, [independent technical form](E2_INDEPENDENT_TECHNICAL_REVIEW_PACKAGE_DRAFT_2026-12-30.md) updated against current evidence and signed ACCEPT E2 |
| 03 | Protocol freeze | BLOCKED | No approved execution lock | Versioned protocol, evaluator configuration, environment lock, resource budget and hashes. Record approval and separate explicit pilot authorization |
| 04 | E3.1 feasibility | BLOCKED | No pilot reviewed | One Train/Validation pilot per detector. Logs, peak VRAM, elapsed time, precision stability and resume test. Approve feasible effective batch and accumulation within the authorized envelope |
| 05 | E3.2 bounded search | BLOCKED | No selection | Candidate manifest, complete trial ledger, Validation scores and compute by model. Approve and hash both selected recipes before final runs |
| 06 | E3.3 final training | BLOCKED | No runs reviewed | Six run bundles, selected checkpoints, Validation predictions, threshold selection table and lock. Verify completeness and authorize Test only after all locks |
| 07 | Paired Test evaluation | BLOCKED | No predictions | Sealed predictions, image roster including empty outputs, per-object matches, evaluator hash and run logs. Verify identical eligible images and all six runs |
| 08 | Statistical analysis | BLOCKED | No estimates | Per-seed metrics, paired differences, support counts, bootstrap draws and interval tables. Recompute from saved matches and predictions and sign off discrepancies |
| 09 | E4–E6 | BLOCKED | No analyses reviewed | Size-stratified FNR, hardware benchmark logs and sensitivity tables. Review each separately and document any approved omission with corresponding claims removed |
| 10 | Manuscript | BLOCKED | [v0.2 recovery pending](STATUS_CHECKPOINT_2026-12-30.md) | Recover and verify full Word v0.2, or document an approved reconstruction. Reconcile manuscript, tables, figures, references and supplements with raw outputs |
| 11 | Independent review | BLOCKED | No final reviews | Three separate reports, response matrix and corrected package hashes. Close scientific, statistical/computational and editorial findings with documented rechecks |
| 12 | Journal submission | BLOCKED | NO-GO | Dated journal eligibility record, author-approved files, submission authorization and portal receipt. Preparation alone does not close submission |

## E1 archive and review

[Build A/B](https://github.com/EZZALDEEN049/Y-PPE-Detection-RFDETR/actions/runs/47729039417) succeeded. The [checkpoint](STATUS_CHECKPOINT_2026-12-30.md) reports a single common source export, not verified equivalence of two historical exports. Verify split membership, labels, image hashes, exclusions and source reconciliation against the four retained JSON records. Confirm 17 used categories.

| Split | Images | Annotations |
|---|---:|---:|
| Train | 1,514 | 10,958 |
| Validation | 445 | 3,286 |
| Test | 234 | 1,131 |
| Total | 2,193 | 15,375 |

Recomputed and restored dataset SHA-256: `626afb5754576a2f7f31e606fa25d05f7f0dc788dfa9b32288fa7b4cb6993272`. The 14 archived evidence ZIPs do not contain the dataset ZIP. The original runner file was not found. The deterministic reconstruction (120,484,565 bytes) was privately saved, restored, rehashed and compared byte for byte on 2027-01-01. Reviewer acceptance of this route is pending. A mismatch blocks release. If only a rebuild is possible, label it as such, reconcile file and annotation membership, document any byte differences and obtain explicit approval of the replacement route before release. Never silently relabel a rebuild as the original.

Independent human review must specify scope, conflicts, materials examined, recomputations, decision and authenticated reference. L1 supports bounded image nonidentity only. Test has prior evaluation and publication exposure. No unseen prospective, independent-site or acquisition-session claim.

## E2 evidence and open checks

| Item | Recorded evidence | Remaining decision |
|---|---|---|
| A/B native loaders | [Run 1](https://github.com/EZZALDEEN049/Y-PPE-Detection-RFDETR/actions/runs/52649767755) · [Run 2](https://github.com/EZZALDEEN049/Y-PPE-Detection-RFDETR/actions/runs/52649791765) · [summary](E2_NATIVE_ADAPTER_PREFLIGHT_SUMMARY_2026-12-30.json) | Review Train/Validation identity, counts, per-image boxes and categories for both loaders |
| C conversion | Same adapter evidence, COCO IDs 1–17 to indices 0–16 | Document round-trip tolerance, clipping, multiplicities and zero lost or reassigned labels. Resolve any untested reverse path |
| D metrics | [Run](https://github.com/EZZALDEEN049/Y-PPE-Detection-RFDETR/actions/runs/52652740093) · [GT-derived fixtures](E2_REAL_DATA_METRIC_CONTRACT_SUMMARY_2026-12-30.json) | Review one-to-one matching, IoU, score ordering, empty cases and AP settings. Verify the full output-to-evaluator path before performance claims |
| D outputs | [Run](https://github.com/EZZALDEEN049/Y-PPE-Detection-RFDETR/actions/runs/52654956644) · [fixture code](tools/e2_prediction_output_contract.py) | Native YOLO NMS and RF-DETR postprocessing fixtures passed with cap 300. Reconcile serialization, original image coordinates and evaluator maxDets separately. Real predictions remain unverified |
| E heads and initialization | [Run](https://github.com/EZZALDEEN049/Y-PPE-Detection-RFDETR/actions/runs/52651540427) · [architecture only](E2_NATIVE_HEAD_PREFLIGHT_SUMMARY_2026-12-30.json) | YOLO 17, RF-DETR 17 foreground plus index 17 reserved. Source, license evidence and fresh SHA-256 recorded. Require a safe load report, missing/unexpected keys, head replacement and class map. No pretrained load established |
| F runtime | [GPU procedure](E2_GPU_RUNTIME_PREFLIGHT_INSTRUCTIONS_2026-12-30.md) | CPU evidence only. Record actual GPU, CUDA, driver, packages, VRAM, resolution, precision, batch, accumulation, time and cost ceilings. Attach CUDA preflight and resource approval |

Use non-training checks for E2. If a required check needs model inference, obtain a separate scoped authorization before running it. Keep Test out of development. For either independent review, REVISE requires correction and re-review. REJECT stops the affected design.

## Prospective controls for rows 03–09

- Freeze the comparison budget, preprocessing, augmentation, optimizer, schedule, stopping, checkpoint rule, tie handling, failure policy and allowed pilot adjustments before use. Version any amendment before affected runs. Proposed HPO rule: at most four declared settings per model, ranked by Validation COCO bbox mAP@50:95 across 17 classes. Train on Train only.
- Final matrix: YOLO11m and RF-DETR Small each use seeds 11, 29 and 47. Retain final and selected weights with SHA-256, losses, configs, environment, Validation metrics, runtime and GPU usage for every run. No best-seed reporting or Test-driven retraining.
- Operating classes: No Hard Hat, No Gloves, No Face Mask, No Safety Boots, No Safety Vest, No Safety Attire. For each model use Validation only, thresholds 0.05 through 0.95 in 0.05 steps. Maximize six-class micro-F1, then minimize pooled FPPI, then prefer higher threshold. Specify how seeds contribute to one model threshold before training. Lock before Test. Keep the AP score stream separate from operating-point filtering.
- Report class FNR = FN/(TP+FN) and pooled missing-PPE FPPI = total six-class FP/all evaluated images separately. No weighted safety score. Also report mAP@50, mAP@50:95, precision, recall and F1 with averaging rules. Zero denominator means undefined.
- Freeze contrast direction, seed aggregation, interval method and valid-draw rules in row 03. Use 2,000 paired draws, seed 20261106, 95% pointwise intervals. Resample the same units for both models and all seeds, recomputing the statistic. Report positive units by class and valid counts/fractions. Use authenticated acquisition groups where available. Image-only intervals without such groups are conditional and descriptive. Do not count repeated seeds as additional independent scenes.
- E4: predefine size bins from GT boxes only, report FNR and support, no size-specific FPPI. E5: same GPU, warm-up, repeats, synchronization, timing boundaries including preprocessing status, latency, FPS and VRAM. E6: sensitivity to thresholds and statistical assumptions without Test reselection. Mark weak evidence inconclusive.

## Publication checks

Document literature databases, queries, dates and selection. Distinguish prior thesis and published evidence from new experiments, including overlap and historical Test exposure. Avoid unverified priority claims. Trace the audit flow, distributions, settings, performance, error rates, intervals, size, sensitivity and resource exhibits to source files. Verify novelty, equations, reproducibility, English, DOIs, ethics, reuse rights, funding and conflicts. At submission verify scope, article type, quartile by index/category/year, current author instructions, fees, data/code and prior-work policies. Include cover letter, declarations, supplements and any required highlights or graphical abstract. Submission requires author approval.

## Decision history

| Date | Rows | Decision / scope | Evidence and outstanding action |
|---|---|---|---|
| 2027-01-01 | 01–12 | Register opened. No independent approval recorded | Checked GitHub job conclusions for the six linked runs and repository records. No new dataset hash, model execution or performance measurement. First action: recover V4.4 and complete independent L1 review |
| 2027-01-01 | 01–02 | HOLD retained after internal replay | [Reproduction report](E1_E2_REPLAY_2027-01-01.md) · private restore matched byte for byte. Both offline checks repeated from the packaged reviewer kit. Pending independent L1 decision, initialization compatibility, runtime, resource approval and technical review. No release |

Append each decision with UTC date, row, previous and new state, evidence version and digest, reviewer role, authenticated reference, scope, unresolved findings, corrective action and next permitted activity. Preserve prior entries.
