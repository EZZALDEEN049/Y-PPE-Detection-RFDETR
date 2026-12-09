# Stage 12E — revision evidence register

Roboflow training route closed at Stage12D-R2. No new training performed. This branch contains draft manuscript patches and a proposed point-by-point response, plus a manual audit protocol and reproducible descriptive safety metrics. The manuscript PDF and old response DOCX have not been overwritten. The manuscript's editable source is needed to integrate patches. The author must confirm historical checkpoint rationale and supply human review ratings before any claims of completed review.

| Evidence | Run / artifact |
|---|---|
| Y-PPE structural audit | 47718426431 / 16016750394 |
| Filtering composition | 47718685477 / 16016661612 |
| Exact image endpoint intervals | 47719725711 / 16016738242 |
| Historical duplicate-label discrepancy and export outliers | 47949391928 / 16118038110 |
| Additional safety metrics | evidence/stage12e_safety_class_metrics.csv and evidence/stage12e_safety_direction_metrics.csv, calculated from archived Stage11E full-precision estimates with integer and denominator checks |
| Manual review | deterministic sampling and empty private forms; actual human review pending |

All new numeric evidence is diagnostic/descriptive, not a new detector trial. R2.2, R2.8 standard training, R2.5 intervention, R1.2/R2.3 cross-domain semantic validation and R2.7 operational false-alarm analysis remain incomplete.

## 8 December 2026 — recovered evidence update
See [verified update](STAGE12E_RECOVERED_EVIDENCE_UPDATE.md) and [reconciled safety metrics](evidence/stage12e_safety_metrics_reconciled.csv). This update supersedes earlier unavailability statements: both frozen datasets and six YOLO checkpoints are available; Stage 11E2 AP bootstrap completed, cross-domain structural audit completed, archived confidence diagnostics and focused CPU no_boots geometry diagnostics completed. R2.7 object-level FPPI and recall/precision/F1 evidence is available; operational alert rates remain unmeasured. No human visual review or inter-rater agreement was performed. No new training. R2.2, R2.5 causal interventions and R2.8 standard training remain open. The working patches and response are not the final manuscript or submitted letter.

## 9 December 2026 — submitted-baseline manuscript integration and closure register

Reference baseline: the author-supplied 27-page Editorial Manager submission PDF RINENG-D-26-23702 (manuscript body PDF pages 7–26; original Tables 1–7 and Figures 1–6). The revised editable working manuscript is RINENG-D-26-23702_Revised_Manuscript_Submitted_Baseline.docx (SHA-256 0897a73d624e287c013280e282187a48d5c665e051801dcff44baac70a4a60c8; 14 editable tables, six figures, 31 references). This is a reconstruction/revision aligned to the submitted PDF, not the original Editorial Manager Word source. The full working manuscript remains a separate local/downloadable author file; it is not deposited in this public repository. Do not confuse it with the earlier WORKING.docx. Original submission and primary results are preserved.

Status below was checked against the original decision letter and the revised Word text/tables. Reviewer identifiers are internal tracking labels; no confidential reviewer text is reproduced here. "Addressed" means the available revision action is incorporated, not that the journal has accepted it.

| Item | Status | Integrated evidence and location | Remaining action |
|---|---|---|---|
| R1.1 | Addressed | Introduction and §1.1: paired source/seed deficits, baseline-vs-transfer interpretation and consensus persistence; no architectural novelty claim | Final response anchors |
| R1.2 | Partial | §2.2, §2.7, §3.5, Table 12, §4.1: both frozen datasets structurally audited; asymmetric filtering and Y-PPE within-train duplicate geometry discrepancy documented | Visual/semantic consistency across both domains (especially three negative classes); filtering-performance impact not isolated |
| R1.3 | Addressed with source limitation | §1.1 and references [10–11]: two suggested studies critically discussed in context of architecture, camera perspective and category definitions | First paper assessed from publisher abstract; verify full text if accessible and final bibliographic details |
| R1.4 | Partial | §§3.3–3.5, Tables 8, 12–13, §3.7 and Discussion: support/scale, threshold sensitivity, focused no_boots geometry, checkpoint sensitivity | Actual annotation/visibility evidence and controlled tests needed to discriminate causal contributors; geometry is nonexclusive and focused on no_boots |
| R1.5 | Addressed within stated estimand | §2.9, §3.1, §3.4, Tables 3, 10–11: degenerate CIs flagged, exact complete-image endpoint, AP bootstrap | Site-level/scene-dependent uncertainty remains unestimated; exact image endpoint is distinct from object FNR |
| R2.1 | Addressed | Introduction and §1.1 | Final response anchors |
| R2.2 | Not experimentally fulfilled | §2.1 and §4.1 limit scope to YOLO11m | Complete and evaluate an additional architecture under comparable data/protocol; RF-DETR Small is project-selected, not explicitly named as a reviewer requirement |
| R2.3 | Partial | §2.2, §2.7, §3.5, §4.1: both-domain structural audit, mapping and filtering documentation | Stronger semantic labeling consistency evidence; no claim of independent human review or agreement. Two human raters were an internal proposed method, not an explicit journal request |
| R2.4 | Addressed analytically | §2.9, Tables 10–12, §4.1: object and positive-image support, boundary-aware uncertainty | Small samples remain a limitation; no claim of additional data, sites, or representativeness |
| R2.5 | Partial; intervention open | §§3.3–3.5, Tables 8, 12–13, Discussion | Controlled targeted intervention(s) to distinguish effects of class support/imbalance, scale, labeling or training; present analyses do not causally isolate them |
| R2.6 | Partial | §§3.3–3.5, Tables 8 and 13, §3.7, Discussion: no_boots persists at low confidence and across last/best; geometric diagnostics | Training/annotation/visibility mechanisms not established; no inference of absent learned representation solely from low recall |
| R2.7 | Addressed at object detection level | §2.5, §3.3, Tables 6–8, Discussion: micro/macro recall/FNR, precision, F1, FPPI and confidence diagnostic | Operational alarm rates, compliance and latency not measured; not claimed. No explicit requirement for a field deployment in decision letter |
| R2.8 | Partial | §2.3, §3.7, Table 14: final-epoch rationale and existing best.pt sensitivity | Confirm historical rationale with author; run controlled standard-training recipe (not merely reselect best.pt) |

Priority unresolved empirical work: (1) R2.2 additional architecture; (2) R2.8 standard training control; (3) R2.5 targeted controlled experiment(s), potentially supporting R1.4/R2.6. Separate partial issue: semantic annotation consistency (R1.2/R2.3). GPU unavailable in recent Colab checks; no new detector training reported. Avoid inventing stages, treating partial training as a completed comparator, or presenting exploratory diagnostics as interventions. No new requirement for a second human reviewer, more datasets or operational field trials should be attributed to the reviewers where not explicitly requested.

The original decision requested a point-by-point change list or rebuttal and revision by 20 December 2026. Finalize actual revised page/line anchors, update the response and submission attachments as needed, verify references and availability claims, and resolve or transparently rebut remaining items. No submission made. Current manuscript is an integrated working revision, not ready for unconditional resubmission.


## 9 December 2026 — no_boots input-resolution intervention

See [Stage 12E no_boots input-resolution intervention](STAGE12E_NO_BOOTS_RESOLUTION_INTERVENTION.md). The six original YOLO11m checkpoints were evaluated on the frozen no_boots-positive held-out image subsets at 640 and 960 input resolution using the original Stage 6 evaluator (Ultralytics 8.4.156, CPU, confidence 0.25, NMS IoU 0.70, matching IoU 0.50). The run passed its integrity/count checks and produced 24 model/domain/resolution rows; no training or checkpoint selection occurred.

The intervention did not improve no_boots recall at 960. For Y-trained models on Y-PPE, mean seed recall decreased from 0.3667 at 640 to 0.2667 at 960; pooled TP/FP/FN changed from 33/3/57 to 24/10/66. All C-trained evaluations and all cross-domain evaluations had zero TP at both resolutions. The test subset contained only 15 positive Y-PPE images (30 objects) and 5 positive Construction-PPE images (15 objects). Because only positive images were evaluated, FP/precision are conditional on those subsets and must not be described as whole-test FPPI or operational false-alarm rates. A subsequent paired image-cluster bootstrap was reported for the Y-trained/Y-PPE comparison; see [the bootstrap report](STAGE12E_NO_BOOTS_PAIRED_IMAGE_BOOTSTRAP.md).

This adds a limited inference-resolution sensitivity result for R1.4/R2.5/R2.6; it does not resolve causal training/imbalance effects, semantic label consistency, R2.2 architecture comparison, or R2.8 standard-training control. R2.5 remains partial/open; R1.4 and R2.6 remain partial. R1.2/R2.3 remain partial. R2.2 and R2.8 remain experimentally unfulfilled. No new training was performed. The author-supplied screenshots were checked; the referenced CSV/JSON files in Drive were not independently downloaded during this update.

**Current unresolved empirical priorities:** (1) R2.2 additional architecture; (2) R2.8 standard-training control; (3) a prespecified controlled training/data intervention for R2.5 and the remaining causal aspects of R1.4/R2.6; (4) semantic annotation-consistency review for R1.2/R2.3.


## 9 December 2026 — progress checkpoint

See [Stage 12E progress checkpoint](STAGE12E_PROGRESS_CHECKPOINT_2026-12-09.md). The paired image-cluster bootstrap has since been reported as completed in Colab and is documented in [STAGE12E_NO_BOOTS_PAIRED_IMAGE_BOOTSTRAP.md](STAGE12E_NO_BOOTS_PAIRED_IMAGE_BOOTSTRAP.md). Its screenshot-supported results are preserved with explicit limits: the source cell and per-image input/output files still require independent audit. No manuscript source was edited in this checkpoint.


## 9 December 2026 — paired image-cluster bootstrap

The Colab screenshot reports a paired image-cluster bootstrap with 15 unique Y-PPE positive-image clusters, fixed seeds 17/42/2026, and 10,000 replicates. The reported 960-minus-640 differences and 95% intervals are: precision -0.2108 [-0.3756, -0.0455], recall -0.1000 [-0.2963, 0.0889], and F1 -0.1367 [-0.3351, 0.0839]. Only the precision interval excludes zero. These are conditional estimates based on 15 image clusters and three fixed checkpoints; they are not whole-test-set operational metrics and do not capture retraining variability. Raw per-image inputs and the executed cell remain unaudited. See [paired bootstrap report](STAGE12E_NO_BOOTS_PAIRED_IMAGE_BOOTSTRAP.md).

## 9 December 2026 — superseding independent audit and current gates
Original count-level inputs recovered; 90 unique image/seed/resolution rows verified, independent 100,000-draw paired bootstrap and 15 leave-one-image-out analyses completed. See [independent audit](STAGE12E_PAIRED_BOOTSTRAP_INDEPENDENT_AUDIT.md). Original source cell and prediction matching not replayed. Resolution report corrected (Y→C 640 FP=1). Companion response and manuscript patch H updated; actual DOCX integration pending. Author screenshot confirms both frozen manifest fingerprints and CPU-only Colab (CUDA unavailable); this is not a new all-file or human semantic audit. R1.2/R2.3 semantic review pending, R1.4/R2.5/R2.6 partial, R2.2 and standard-training control R2.8 unfulfilled. R2.7 addressed at object level. No new training or submission.

## 9 December 2026 — cross-domain semantic audit preparation and historical evidence
Historical Stage 3 records document pre-training visual review of 108 panels and nine class-level decisions. Negative-state definition/region matches were recorded YES; contextual matches PARTIAL. These are historical qualitative records, not new human ratings. Recovered historical archive SHA-256 matched Stage12F; all 6,188 image/label files verified; deterministic private review packet generated (486 unique ordinary images: 283 Y-PPE, 203 Construction-PPE; 1,458 blank image/category rows per reviewer; two separate duplicate alternatives). See [preparation report](STAGE12E_CROSS_DOMAIN_SEMANTIC_AUDIT_PREPARATION.md) and aggregate JSON/CSV in evidence/. R1.2/R2.3 strengthened but remain partial; actual semantic ratings and missing-label estimates pending. No data/labels changed, no GPU training, no original DOCX edit, no extension requested. Original journal deadline remains 20 December 2026.

## 9 December 2026 — AI-assisted exploratory semantic screening completed
See [screening report](STAGE12E_AI_ASSISTED_SEMANTIC_SCREENING.md) and aggregate CSVs evidence/stage12e_semantic_ai_target_screen.csv and evidence/stage12e_semantic_ai_unconditioned_screen.csv. Actual visual screening of 70 annotated targets (66 distinct images) and 24 separately selected unconditioned images (89 unique overall) yielded 52 visually compatible, 12 uncertain and six suspected localization cases; all six were in Construction-PPE (two per negative class). Five of 12 Construction-PPE unconditioned images and none of 12 Y-PPE images had candidate omission flags. These are AI-assisted exploratory findings, not population annotation-error rates or independent human judgments. Actual human validation and full 486-image protocol remain incomplete. R1.2/R2.3 and annotation-related R1.4/R2.6 strengthened but partial. No model tuning, new training, relabeling or actual manuscript edit.

## 9 December 2026 — extended AI-assisted semantic screening
See [extension report](STAGE12E_AI_ASSISTED_SEMANTIC_SCREENING_EXTENSION.md). Actual additional screening: 33 target boxes in distinct new images and 12 additional unconditioned images, no repeated previously inspected audit IDs. Cumulative: 103 targets in 99 images, 36 unconditioned images, 134 distinct images overall. Target judgments: Y-PPE 47 compatible/7 uncertain/0 suspected localization (n=54); Construction-PPE 25/11/13 (n=49). Candidate omissions: Y-PPE 0/18, Construction-PPE 6/18. Descriptive AI-assisted observations only, not population error rates or human agreement. Human validation pending; R1.2/R2.3 and annotation-related R1.4/R2.6 remain partial. No frozen label changes, training or manuscript DOCX edit.

## Verified preservation gate — 9 December 2026
See [evidence preservation and resume rules](STAGE12E_EVIDENCE_PRESERVATION_AND_RESUME.md). Nine new private Drive objects saved in Stage12_Annotation_Audit, all size/SHA-256 verified, including the complete review packet as four ordered parts, private keys and both screening evidence bundles. Aggregate evidence and reviewer draft history preserved. Author requested save/readback after each subsequent execution. No new visual ratings in this preservation operation.

## 9 December 2026 — priority semantic screen and re-review
See [priority report](STAGE12E_AI_ASSISTED_SEMANTIC_PRIORITY_REVIEW.md). 15 new distinct Construction-PPE images, 4 compatible, 2 uncertain, 9 suspected localization. Cumulative 118 target records (76/20/22), 149 distinct image IDs, 36 unconditioned image records unchanged. Eight old uncertain no_boots/no_gloves records re-reviewed, all remain uncertain and not recounted. Private archive uploaded and SHA-256 verified. R1.2/R2.3 partial; AI-assisted only; no causal proof or new human validation.

## 9 December 2026 — fourth semantic screening batch
See [batch 4 report](STAGE12E_AI_ASSISTED_SEMANTIC_BATCH4.md). 32 new targets in 32 previously uninspected images: 23 compatible, 6 uncertain, 3 suspected localization (all three Construction-PPE). Combined 150 targets: 99 compatible, 26 uncertain, 25 suspected localization; Y-PPE 72 (60/12/0), Construction-PPE 78 (39/14/25). 181 distinct image IDs; 36 unconditioned image records and six omission candidates unchanged. Private archive saved and verified in university Drive. AI-assisted descriptive judgments only; human validation pending, R1.2/R2.3 partial, R1.4/R2.6 not causally resolved. No changes to original labels, training, or DOCX.

## 9 December 2026 — fifth semantic screening batch (completeness)
See [batch 5 report](STAGE12E_AI_ASSISTED_SEMANTIC_BATCH5.md). Twelve new unconditioned images (six per dataset, two per split) screened, five possible omission flags in Construction-PPE and none in Y-PPE. Cumulative unconditioned records: 48; Construction-PPE 11/24 candidate images (2 head, 9 hand, 2 footwear, overlapping), Y-PPE 0/24. Existing-box ratings remain 150 (99 compatible, 26 uncertain, 25 suspected localization); 193 distinct image IDs overall. Private archive saved and remote SHA-256 verified. AI-assisted exploratory observations, not validated annotation errors, population estimates or causal evidence. R1.2/R2.3 remain partial; human verification pending. No original data, model or manuscript DOCX edits.

## 9 December 2026 — sixth semantic screening batch
See [batch 6 report](STAGE12E_AI_ASSISTED_SEMANTIC_BATCH6.md). Thirty new targets in 30 unused images: 18 compatible, 8 uncertain, 4 suspected localization (all Construction-PPE). Cumulative 180 targets (117 compatible, 34 uncertain, 29 flags), Y-PPE 90 (75/15/0), Construction-PPE 90 (42/19/29). 223 distinct image IDs; 48 unconditioned records unchanged (11 candidate omission images, all Construction-PPE). Private ZIP saved and hash verified on Drive. AI-assisted descriptive observations only; human validation pending, R1.2/R2.3 partial and R1.4/R2.6 not causally resolved. No changes to labels, training or DOCX.
