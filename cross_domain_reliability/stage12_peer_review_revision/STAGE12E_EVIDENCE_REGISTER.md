# Stage 12E — revision evidence register

Roboflow training route closed at Stage12D-R2. No new training performed. This branch contains draft manuscript patches and a proposed point-by-point response, plus a manual audit protocol and reproducible descriptive safety metrics. The manuscript PDF and old response DOCX have not been overwritten. The manuscript's editable source is needed to integrate patches. The author has confirmed that original image-level human review and iterative annotation/box correction were performed as a single-curator process; this is recorded as completed (author-attested). Do not require a second reviewer unless the journal explicitly requires one. No independent second-rater agreement is available.

| Evidence | Run / artifact |
|---|---|
| Y-PPE structural audit | 47718426431 / 16016750394 |
| Filtering composition | 47718685477 / 16016661612 |
| Exact image endpoint intervals | 47719725711 / 16016738242 |
| Historical duplicate-label discrepancy and export outliers | 47949391928 / 16118038110 |
| Additional safety metrics | evidence/stage12e_safety_class_metrics.csv and evidence/stage12e_safety_direction_metrics.csv, calculated from archived Stage11E full-precision estimates with integer and denominator checks |
| Original author review | completed during dataset preparation and iterative annotation/box correction (single-curator; author-attested) |\n| Optional independent second-rater review | 99-image A/B packet prepared; no returned ratings; no inter-rater agreement claimed; not a journal-mandated requirement |

All new numeric evidence is diagnostic/descriptive, not a new detector trial. R2.2, R2.8 standard training, R2.5 intervention, R1.2/R2.3 cross-domain semantic validation and R2.7 operational false-alarm analysis remain incomplete.

## 8 December 2026 — recovered evidence update
See [verified update](STAGE12E_RECOVERED_EVIDENCE_UPDATE.md) and [reconciled safety metrics](evidence/stage12e_safety_metrics_reconciled.csv). This update supersedes earlier unavailability statements: both frozen datasets and six YOLO checkpoints are available; Stage 11E2 AP bootstrap completed, cross-domain structural audit completed, archived confidence diagnostics and focused CPU no_boots geometry diagnostics completed. R2.7 object-level FPPI and recall/precision/F1 evidence is available; operational alert rates remain unmeasured. Original author-performed single-curator human image review was performed; no independent second-rater review or inter-rater agreement was performed. No new training. R2.2, R2.5 causal interventions and R2.8 standard training remain open. The working patches and response are not the final manuscript or submitted letter.

## 9 December 2026 — submitted-baseline manuscript integration and closure register

Reference baseline: the author-supplied 27-page Editorial Manager submission PDF RINENG-D-26-23702 (manuscript body PDF pages 7–26; original Tables 1–7 and Figures 1–6). The revised editable working manuscript is RINENG-D-26-23702_Revised_Manuscript_Submitted_Baseline.docx (SHA-256 0897a73d624e287c013280e282187a48d5c665e051801dcff44baac70a4a60c8; 14 editable tables, six figures, 31 references). This is a reconstruction/revision aligned to the submitted PDF, not the original Editorial Manager Word source. The full working manuscript remains a separate local/downloadable author file; it is not deposited in this public repository. Do not confuse it with the earlier WORKING.docx. Original submission and primary results are preserved.

Status below was checked against the original decision letter and the revised Word text/tables. Reviewer identifiers are internal tracking labels; no confidential reviewer text is reproduced here. "Addressed" means the available revision action is incorporated, not that the journal has accepted it.

| Item | Status | Integrated evidence and location | Remaining action |
|---|---|---|---|
| R1.1 | Addressed | Introduction and §1.1: paired source/seed deficits, baseline-vs-transfer interpretation and consensus persistence; no architectural novelty claim | Final response anchors |
| R1.2 | Closed as response item within evidence limits | §2.2, §2.7, §3.5, Table 12, §4.1: both frozen datasets structurally audited; asymmetric filtering and Y-PPE within-train duplicate geometry discrepancy documented | Full contextual/policy-level equivalence, independent second-rater agreement, and original row-level exclusion manifests remain unavailable; these limits are disclosed and not claimed as resolved |
| R1.3 | Addressed with source limitation | §1.1 and references [10–11]: two suggested studies critically discussed in context of architecture, camera perspective and category definitions | First paper assessed from publisher abstract; verify full text if accessible and final bibliographic details |
| R1.4 | Partial | §§3.3–3.5, Tables 8, 12–13, §3.7 and Discussion: support/scale, threshold sensitivity, focused no_boots geometry, checkpoint sensitivity | Actual annotation/visibility evidence and controlled tests needed to discriminate causal contributors; geometry is nonexclusive and focused on no_boots |
| R1.5 | Addressed within stated estimand | §2.9, §3.1, §3.4, Tables 3, 10–11: degenerate CIs flagged, exact complete-image endpoint, AP bootstrap | Site-level/scene-dependent uncertainty remains unestimated; exact image endpoint is distinct from object FNR |
| R2.1 | Addressed | Introduction and §1.1 | Final response anchors |
| R2.2 | Not experimentally fulfilled | §2.1 and §4.1 limit scope to YOLO11m | Complete and evaluate an additional architecture under comparable data/protocol; RF-DETR Small is project-selected, not explicitly named as a reviewer requirement |
| R2.3 | Closed as response item within evidence limits | §2.2, §2.7, §3.5, §4.1: both-domain structural audit, mapping and filtering documentation | Semantic/contextual equivalence and independent second-rater agreement are not established; the single-curator audit and its limits are explicitly disclosed. Two human raters were an internal proposed method, not an explicit journal request |
| R2.4 | Partially addressed analytically | §§2.9, 3.4, 3.8, 4.1; Tables 6 and 10; Supplementary §S8.3: class-positive image/object denominators, image-cluster intervals, and exact boundary-aware image endpoint | Sparse positive-image support and unmeasured site/scene dependence remain; no additional test images or sites were added |
| R2.5 | Partially addressed; controlled training/data intervention open | §§3.5, 3.6, 3.8, 4.1; Tables 8–11; Supplementary §§S7, S13 | One fixed-checkpoint inference-resolution comparison plus geometry/threshold diagnostics; no controlled training/data intervention or causal isolation of imbalance, scale, labeling, or training effects |
| R2.6 | Partially addressed; mechanism unresolved | §§3.3–3.5, 3.7–3.8, 4; Tables 3–8; Supplementary §S13 | Persistent no_boots output failures across seeds/checkpoints and focused confidence/geometry/resolution diagnostics; no direct representation probe or causal training/annotation/visibility test |
| R2.7 | Addressed at object-detection evaluation level | §§2.4–2.5, 3.8, 4.1; Tables 8–9; Supplementary Table S6: class-specific/pooled TP/FP/FN, precision, recall, FNR, F1, FPPI, seed/image denominators, and consensus misses | Operational alarm rates, worker compliance, alert latency, incident reduction, and prospective site performance were not measured and are not claimed |
| R2.8 | Partially addressed; standard-augmentation control open | §§2.3, 3.7, 4.1; Table 7; Supplementary §§S3, S9: six-run config, optimizer logs, 12-cell best.pt sensitivity, positive seed gaps | No standard-augmentation control; original historical motivation for last.pt not preserved. Y_YOLO_s2026 resumed from epoch 73 and completed to 100 under the same run/seed |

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

## 9 December 2026 — seventh semantic screening batch (completeness)
See [batch 7 report](STAGE12E_AI_ASSISTED_SEMANTIC_BATCH7.md). Eighteen new unconditioned images (nine per dataset, three per split); one possible missing hand-state annotation in Construction-PPE, none in Y-PPE. Cumulative 66 unconditioned records: Construction-PPE 12/33 candidate images (2 head, 10 hand, 2 footwear, overlapping), Y-PPE 0/33. Existing-box ratings unchanged at 180 (117 compatible, 34 uncertain, 29 suspected localization). Total 241 distinct image IDs. Potential scene dependence noted in five visually similar Construction-PPE rooftop images spanning splits; not verified leakage. Private ZIP saved and remote hash verified. AI-assisted descriptive flags only, human validation pending. R1.2/R2.3 partial; R1.4/R2.6 causal contribution unresolved. No label, training or DOCX changes.

## 9 December 2026 — full-dataset split/source similarity audit
See [full-dataset audit report](STAGE12E_FULL_DATASET_SPLIT_SIMILARITY_AUDIT.md) and aggregate CSV. Scope: all 3,094 frozen images; all 3,094 image and label hashes matched manifests. One exact duplicate pair within Y-PPE train; 27 same-domain multi-split pHash components (83 images); nine cross-domain components (32 images); four pHash-zero cross-domain pairs with differing label files. A high-similarity Construction-PPE test ↔ Y-PPE train candidate and a separate rooftop test/source-train sequence were visually flagged. These are source/scene dependence candidates, not confirmed leakage. Private evidence archive saved and remote SHA-256 verified (2,893,309 bytes; 58de1ba05babe47f1456e1da141db91f8d5566c0bb41573f62bdff8841609c39). R1.4/R2.6 now require source-provenance and group-wise split assessment; R1.2/R2.3 require label-protocol reconciliation. No labels/splits/model/DOCX changed; human confirmation and group-wise re-evaluation pending.

### Reconciliation note — earlier Stage 2 PASS preserved
The supplementary DCT-pHash/ORB/SSIM screen is not a replication of the earlier dHash/source-prefix gate. Prior Y-PPE and Construction-PPE Stage 2 closures remain PASS for their documented scope; the new candidate groups do not automatically reverse those decisions. Historical pair-level Stage 2 artifacts were not retrievable for exact ND-to-current-image reconciliation. Current h9_v2 manifests lack source/video/subject/site IDs. Strict source/scene independence remains unproven pending pair-level reconciliation and independent human/source review. Private archive v02 saved and verified (2,893,802 bytes; SHA-256 e4b94571d47dafb2fb36aa8426210092bb0d045ea500a3a43493d6118ad93359).


## Preservation readback — full-dataset split/source similarity audit
The full-dataset report is `STAGE12E_FULL_DATASET_SPLIT_SIMILARITY_AUDIT.md`; its sanitized machine-readable aggregate is `evidence/STAGE12E_FULL_DATASET_SPLIT_SIMILARITY_AGGREGATE.csv`; preservation metadata and limits are recorded in `STAGE12E_FULL_DATASET_SPLIT_SIMILARITY_PRESERVATION.md`. Both new GitHub files were fetched back and content-matched. Private archive v02 was re-read from Drive metadata (2,893,802 bytes; SHA-256 `e4b94571d47dafb2fb36aa8426210092bb0d045ea500a3a43493d6118ad93359`; restricted folder; shared=false). Findings remain candidate source/scene dependencies, not confirmed leakage. Historical Stage 2 dHash PASS remains scoped to its original gate; pair-level reconciliation and independent source review remain open.


## 9 December 2026 — Stage 2 historical reconciliation and component-level triage
See [Stage 2 reconciliation and component triage report](STAGE12E_STAGE2_RECONCILIATION_AND_COMPONENT_TRIAGE_2026-12-09.md) and [sanitized component aggregate](evidence/STAGE12E_STAGE2_COMPONENT_TRIAGE_AGGREGATE_2026-12-09.csv). Historical Y-PPE and Construction-PPE Stage 2 summary reports, correction manifests, and audit/source-group scripts were recovered from the repository. The original Stage 2 pair-level contact sheets and complete candidate manifests were not recovered from the current GitHub Actions artifact listing or restricted Stage12 Drive search/folder; exact historical ND-to-current-component mapping therefore remains incomplete.

Stage 2 used 64-bit horizontal dHash with Hamming radius 4 and within-dataset comparisons. The current h9_v2 rerun produced eight within-domain dHash candidates (two Construction pairs already named in the 20 September closure and six Y-PPE pairs in the later derivative); the DCT-pHash<=6 set has zero pair overlap with those eight candidates. Cross-domain comparison was outside Stage 2 scope. Earlier Stage 2 PASS decisions remain valid for their original documented scope and are not automatically overturned.

AI-assisted visual triage was completed for all 27 within-domain components (21 high-priority, four medium, two likely visual false positives) and all nine cross-domain components (two critical test-risk extensions, six high-priority, one medium). These are provisional visual/source candidates, not independent human adjudications or confirmed leakage. Two additional overlapping test-risk extensions were recorded: a rooftop sequence and a fence sequence; the latter has the strongest train-test similarity evidence (pHash 8, SSIM 0.858, 804 ORB matches, 793 RANSAC inliers).

A component-ID inconsistency was found in the Stage12E archive for the five two-image cross-domain groups CD-05–CD-09: the code-generated membership CSV and the summary/contact-sheet labels use different IDs. The report uses the code-generated membership table as canonical and provides an explicit legacy contact-sheet crosswalk. No component membership, split, label, or image was changed.

The filename-bearing per-component decision record was saved in the restricted Stage12_Annotation_Audit folder as [private Stage 2 component triage record](https://docs.google.com/document/d/1En_e__BZn15Ty88yLCZ9LcZ0dK9CiDBcpUTMJV9C_Mk/edit?usp=drivesdk). Readback verified the full component table, canonical cross-domain crosswalk, both test extensions, parent folder, and shared=false. No retraining, group-wise re-evaluation, label/split modification, or manuscript DOCX edit occurred. Independent source/provenance review and qualified human adjudication remain pending.


## 9 December 2026 — original Stage 2 artifact recovery audit
The historical Stage 2 run logs were traced and confirm that Y-PPE Run #3 (run 35417099735; artifact 10576277052; 21 files; 2,376,138 bytes; SHA-256 a050e22e9258179cfb005022ab180099633e15bc94972ab2376b62c4f1bded03), Y-PPE Run #4 (run 35418509146; artifact 10576164094; 33 files; 3,188,722 bytes; SHA-256 41b944d31e81a88a553b93044acf74b769e9004a46dc362eeb9e60273ea6829f), and the original Construction-PPE visual-review run (35471342526; artifact 10592549093; 2,878 files; 361,007,963 bytes; SHA-256 3e72aeb7f4201f17da05d12ccdd8fbd165fe9c88a6722d79e1358a94541c4d9c) all successfully uploaded their artifacts before the final audit gate failed. The Construction clean companion (run 35473715789; artifact 10593326807; 15 files; 183,428 bytes; SHA-256 9eb409abb3dd4d03bfe2ecc3e2f06640c9630d162c93f6b6e5b8c17e50f2d2e3) also uploaded successfully. The workflows configured 30-day retention. As of 9 Dec 2026, the artifact index no longer lists them and direct download by all four artifact IDs returns HTTP 404; run logs remain accessible. Local ZIP inventory and connected Drive folder/search found no duplicate originals. Thus exact historical ZIP bytes are not recovered; metadata/provenance are recovered. See [artifact recovery audit](STAGE2_ORIGINAL_ARTIFACT_RECOVERY_AUDIT_2026-12-09.md). No rerun was started. A rerun at the original commits is the reproducible route, pending explicit authorization; resulting ZIPs must be labelled reproduced artifacts, not original ZIP bytes.


## 9 December 2026 — authorized Stage 2 rerun preparation
The user authorized reproducing Y-PPE Run #3, Y-PPE Run #4, and Construction-PPE original Stage 2 at their original source commits. GitHub rejected the rerun-failed-jobs API calls for all three historical run IDs with HTTP 403 because each run was created more than one month ago; no rerun attempt was created. The original workflow YAMLs were fetched at the three exact SHAs and confirmed to declare `workflow_dispatch`; both workflow definitions are enabled.

To preserve the original code revisions, three temporary refs were created and fetched back:
- `recovery/stage2-y-ppe-run3-20260919` -> `7d0ded16ea494946709b9501b754aa7f18218c01`
- `recovery/stage2-y-ppe-run4-20260919` -> `15d994505564342e829b8bee0057e705c87da231`
- `recovery/stage2-construction-original-20260919` -> `77d688b7d5d7408859c1bc118e569cc2b733773b`

The available GitHub connector does not expose a workflow-dispatch write action. Therefore the three new runs are **not yet started**; a user must open the corresponding Actions workflow pages, choose the exact-SHA temporary branch, and click **Run workflow**. Original inputs and direct workflow links are recorded in [Stage 2 rerun dispatch guide](STAGE2_RERUN_DISPATCH_GUIDE_2026-12-09.md). Branch creation changed refs only; no source code, data, labels, splits, weights, or predictions were changed. Any new archives must be labelled reproduced artifacts and checksum-verified. Do not delete the temporary branches until the three new archives are preserved and verified.


### Supplement — structured Stage 2 metrics recovered from historical job logs (9 December 2026)
Fetched the full retained job logs for Y-PPE Run #3 (job 105827745243), Y-PPE Run #4 (job 105831670460), and Construction-PPE original (job 105972754557). Recovered the complete printed split/class instance summaries and near-duplicate summary counts. The detailed transcription, per-split counts, source-group names, artifact metadata, and limitations are recorded in [STAGE2_RUN_LOG_DATA_RECOVERY_2026-12-09.md](STAGE2_RUN_LOG_DATA_RECOVERY_2026-12-09.md).

Important distinction: these are values transcribed from logs, not recovered artifact contents. Original contact sheets, image manifests, issues JSON, pair-level CSVs, and ZIP bytes remain unavailable pending manual workflow dispatch on the verified exact-SHA branches. Y-PPE v1 counts must not be conflated with the Y-PPE v2 source-level or clean-derivative counts.


The Stage 2 run-log recovery note was further cross-checked against the contemporaneous Y-PPE v1 audit report and the pinned official Construction-PPE YAML. Both historical numeric class-ID orders are now preserved in the recovery note; the final clean Y-PPE export still requires its own `data.yaml` verification before any new training.


### Stage 2 ↔ Stage 12E reconciliation and exclusion-manifest audit (9 December 2026)
Recovered and checksum-verified the private Stage12E h9_v2 similarity archive (2,893,802 bytes; SHA-256 `e4b94571d47dafb2fb36aa8426210092bb0d045ea500a3a43493d6118ad93359`). The archive contains 21 files, including the candidate membership table, full hash manifest, pHash/ORB/SSIM tables and five contact sheets; it does not contain the original September Stage 2 ND bundles.

Reconciliation found 27 SD components/83 image records and 9 CD components/32 image records, with four images overlapping both membership sets (Construction image676, image681, image690 and val image705). The unique image count across strict component sets is 111, not 115. The two test-risk extensions overlap existing components and are not additive. Canonical CD IDs are the code-generated membership IDs; the five legacy contact-sheet labels CD-05–CD-09 are cross-mapped in [the reconciliation report](STAGE2_STAGE12E_RECONCILIATION_AND_EXCLUSION_AUDIT_2026-12-09.md).

Manifest arithmetic was checked: Y-PPE v2 has 39 unique exclusions (30 train, 9 validation) and 26 retain records, with no duplicate file/split exclusion key. Construction-PPE has 64 unique exclusions (55 train, 9 validation), no test exclusions and no duplicate file/split key; these exclusions cover 74 distinct ND IDs, while ND015 and ND030 are false positives. The 74 pair IDs are not 74 image exclusions. Exact Y-PPE ND-to-SD/CD mapping remains unavailable because the pair-to-filename manifest was not recovered. Construction original filenames are not present under the same names in the current h9_v2 component manifest, preventing a deterministic filename-only crosswalk.

Stage 2 dHash and Stage 12E pHash/ORB/SSIM have different thresholds and scopes; Stage 2 was within-dataset only and cannot be used to claim it assessed cross-domain CD components. AI-assisted triage remains provisional; independent human/source adjudication is pending. Frozen splits and test identities remain unchanged. No retraining is justified solely by perceptual candidates.


### V06/V13 source-to-h9_v2 crosswalk and Stage12E test exposure (9 December 2026)
A separate V06/V13 source audit (softyyemen ALTAYYAR Version 3, Train/Valid only) provides original Source IDs and 50 pair records; it is not the missing September ND bundle. Annotation-geometry matching mapped 10 original Source IDs to Stage 5 h9_v2 exports with maximum normalized-coordinate deviation ≤0.00040. This establishes current SD-24/SD-25 membership and maps members of CD-01/CD-09. It also resolves a same-basename collision: the current Stage 5 Train export maps to a different source record from the historical high-similarity candidate. One timestamped Validation-side record maps to the current export; its Train counterpart remains unmapped. See `STAGE2_V06_V13_TO_STAGE12E_EXACT_SOURCE_CROSSWALK_2026-12-09.md`.

Stage12E contains six contact sheets and 107 test-relevant pair rows (69 within-domain, 38 cross-domain) involving 54 unique test images (37 Construction, 17 Y-PPE). All 23 strict-component test members are included, plus 31 broader retrieval-only test images. Test pixels were accessed for source-integrity screening and contact-sheet triage, not model-output or performance review. The test is not untouched/blind; document `source_integrity_review_only` exposure.

The visual evidence prioritizes CD-02 rooftop and CD-03 fence Train↔Test scene candidates, plus multiple within-domain test-linked groups. No common video/worker identity is authenticated. The current h9_v2 archive also has one byte/pixel-identical Y-PPE Train image pair with differing boot-box extents (IoUs 0.857 and 0.711). Four cross-domain pHash-zero pairs have differing annotation scope/geometry (49 matched boxes, mean IoU 0.578). No label correction is applied.

Stage 2 Y-PPE Clean, Stage 2 Construction-PPE Clean and Stage 3 semantic harmonization remain PASS within their September derivative scopes. They do not establish Stage12E source/scene independence. Protocol disclosure amendment is required now; no split/label/model changes or retraining yet. Retraining is conditional on independent confirmation of source-group overlap or a documented label correction. See `STAGE12E_SOURCE_SCENE_REVIEW_AND_RETRAINING_DECISION_2026-12-09.md`.


### Executed source-candidate FNR bounds — 9 December 2026
The executed aggregate-count sensitivity analysis reconciled Stage11's 29 conservative candidate test images with Stage12E's 54 retrieval candidates: intersection 23; union 60 (40 C,20 Y). The virtual retained sets contain 98 C and 166 Y images and 100/103 C and 127/132 Y annotated negative-state objects. At the frozen Stage6 operating point, class-specific aggregate FN allocation bounds yield pooled FNR Y→C [0.936667,0.966667], C→Y [0.986877,0.997375], C→C [0.98,1], Y→Y [0.669291,0.708661]. Both cross-domain no_boots FNRs remain exactly 1 (45/45 and 84/84 seed-object opportunities). These are deterministic finite-cohort bounds conditional on archived counts, not confidence intervals or actual subset inference. No split/label/checkpoint changes, no new source adjudication. See `STAGE12E_SOURCE_CANDIDATE_FNR_BOUNDS_2026-12-09.md`.


## Executed archived per-image sensitivity — 9 December 2026
Executed archived per-image rescoring of 12 recovered Stage11E2 NPZs (six last.pt models, 1,944 model-image records), six masks. All image membership and class counts match frozen labels; mAP50:95 and AP50 full-cohort reconstruction exact (12/12); AP75 max discrepancy vs Stage6 5.9515e-6. Union AP YY .281711, YC .093315, CC .204279, CY .084802; gaps .188396 Y and .119477 C versus .169971 and .169680 full. Both gaps positive across six masks; magnitude sensitive. Threshold-filtered archived AP matches (conf>=.25) union negative FNR YY .692913, YC .93, CC .99, CY .984252. Zero no_boots TP persists YC/CY/CC. These are not Stage6 rematched counts (90/108 seed-class count triples differ, 23/36 negative triples); no raw box coordinates recovered. Preserve Stage6 count bounds separately. No new inference/training, label/split changes, human adjudication or causal leakage claims. Full report: `STAGE12E_ARCHIVED_PREDICTION_SENSITIVITY_2026-12-09.md`. Private archive ID 1vmMXraAG0ckTejZoo_0_W-O2uTjCrMea, 218445 bytes SHA256 85d9fc3147206e3dbd51126d3bd66aa2a88934b135ae5a40b5ecf3eb2071c148; Drive size/hash/parent/shared=false verified.


## R2.2 readiness and protocol gate — 9 December 2026
R2.2 readiness check executed 2026-12-09. Local torch 2.10.0+cpu, CUDA false, 0 GPUs, RF-DETR/Ultralytics not installed; remote Colab/Kaggle GPU availability not verified and GitHub runner query blocked by connector. Verified frozen archive SHA and all 6,188 image/label files; train/valid-only RF-DETR layout materialized and 5,540 file hashes rechecked, 2,770 images, no test pixels materialized in this view; RF-DETR loader check pending. Source/scene independence not established; critical candidates unresolved, last documented human signoffs zero. Full similarity audit processed 324 test images, of which 54 appeared in test-relevant pair records (clarification of earlier exposure wording). Proposed six RF-DETR Small runs, both source domains and seeds 17/42/2026, 100 epochs, 640, explicit fixed-scale controls, final EMA, separate common evaluator and source-gate release. Historical interrupted run is not a valid changed-recipe resume. No research training/test inference; R2.2 unresolved. Report: `STAGE12_R2_2_ARCHITECTURE_COMPARISON_GATE_2026-12-09.md`. Verified restricted Drive evidence ID 1IhHFkAZFcK-eY_WzkCUsLm4jexO1aVli; SHA256 aba7d543587737d88fa0a6bbd00e6a2eaf314810bcd5110b9c59f35720ffb5d7, 5650 bytes. Status HOLD_RESEARCH_TRAINING.


## Current Colab session — T4 device visible, research training still held (9 December 2026)
User-executed Cell 1 passed: frozen bundle parts reassembled and SHA256 matched dd8ce20f2650848133ce4323b00139684b0d4ac8b7db618e8df469244221cee9; manifest/materialization assertions passed. User-executed nvidia-smi returned code 0 and shows Tesla T4, driver 580.82.07, reported CUDA 13.0, 15,360 MiB VRAM, 0 used. This is device visibility only; torch CUDA runtime, package pins/imports and FP16 smoke remain pending.
Historical Stage5 resource freeze recovered from Drive: git SHA 2d4c1c0ac1289a9074dbd08c87ff4862ff48b805, torch 2.11.0+cu128, torchvision .26.0+cu128, Ultralytics 8.4.156, RF-DETR 1.10.1, T4 14.563 GiB. Historical orchestrator status (2026-10-06) reports six YOLO complete, five RF-DETR pending, current Y_RFDETR_s17. Exact notebook review found Cell 9 trains all remaining Stage5 runs and only has YOLO resume logic; incomplete RF-DETR is renamed then restarted. DO NOT run Cell 9 / Run all until checkpoint review and source-independence gate release. Safe next action: Cell 2 only, verify frozen SHA and clean tree; then Cell 3/4 package and torch CUDA verification. Full report: STAGE12_COLAB_T4_SESSION_PREFLIGHT_2026-12-09.md. No training or test inference.


## User Colab GPU allocation confirmed — 9 December 2026
A user-provided screenshot from the active Colab session shows `nvidia-smi` return code 0, NVIDIA Tesla T4, 15,360 MiB total VRAM, 0 MiB used, driver 580.82.07, driver-reported CUDA 13.0, no running processes. This confirms device allocation only; PyTorch CUDA/FP16 and compatibility with historical resource freeze remain pending. The historical Stage5 freeze records T4 14.563 GiB, torch 2.11.0+cu128/CUDA 12.8, SHA `2d4c1c0ac1289a9074dbd08c87ff4862ff48b805`. Current Stage5 Drive orchestrator: six YOLO completed; Y_RFDETR_s17 interrupted/current with metrics through epoch 49; five RF-DETR pending. Notebook Cell8 resumes YOLO only; for existing RF-DETR folder it archives it and starts from scratch. Do not run Cell8 or Run all; preserve RF-DETR checkpoints. Run Cells 2–4 individually, compare actual PyTorch runtime and package versions to freeze. Full record: `STAGE12_R2_2_GPU_ALLOCATION_NVIDIA_SMI_2026-12-09.md`. No training/test evaluation performed by this screenshot.


## Stage 5 RF-DETR S17 recovery audit — 9 December 2026
Recovered three distinct Y_RFDETR_s17 attempts from Drive; histories must not be merged. Latest canonical attempt started 2026-10-06T12:49:30Z, torch 2.11.0+cu130/CUDA13.0, T4; metrics.csv max logged epoch index 49 and last validation epoch index 48; last.ckpt (513,487,121 bytes) and periodic .ckpt files exist, but no last_ema.pth or run_manifest_post.json. Older attempts: Sep21 cu128 reached logged epoch index17; Oct5 cu130 reached index33. All six YOLO run manifests use torch2.11.0+cu128/CUDA12.8. Therefore later RF-DETR attempts deviate from original resource freeze and YOLO runtime. Exact pinned RF-DETR 1.10.1 upstream source (release commit e3fc287) supports model.train(..., resume=last.ckpt) and trainer.fit(ckpt_path=...), with full optimizer/scheduler state and metrics.csv history preservation; use same original output_dir. Current Stage5 notebook orchestrator resumes YOLO only and restarts incomplete RF-DETR from scratch. DO NOT run orchestrator for Y_RFDETR_s17. Adapter copies test split into RF-DETR view, but training script sets run_test=False; no held-out evaluation is evidenced. Full audit: STAGE5_RFDETR_S17_CHECKPOINT_RECOVERY_AUDIT_2026-12-09.md. No training, checkpoint modification, test inference, or manuscript edit. Next: execute notebook Cell 2 only, then Cell 3/4 runtime checks, then read-only checkpoint inspection; author decision required on cu130 deviation and research gate before resuming.


## 10 December 2026 — R2.7 independent verification and sequential handoff

See [R2.7 verification and closure gate](STAGE12E_R2_7_SAFETY_METRICS_VERIFICATION_2026-12-10.md). Original Stage 6 metrics, both threshold CSVs and all 128 reconciled GitHub records independently checked; no discrepancies. Technical calculation gate 5/5; final manuscript and response readbacks pending (5/7 administrative checklist). Prior recorded integration is preserved; no current DOCX edit. Author decision: no new training or checkpoint continuation; unfulfilled empirical requests remain explicitly unfulfilled and require transparent scope-limited response, not invented results. Existing historical stages remain immutable. Continue conversation intake and reconcile the ordered master plan before claiming global closure.


## 10 December 2026 — sequential conversation recovery index

See [sequential recovery log](REVISION_SEQUENTIAL_RECOVERY_LOG.md), verified commit `3b2f3582af9d22f1fe8a182a2ad6d1e19b162fc8`. Recovery 001 (R2.7 calculations) and 002 (historical working-record integration) reconciled against existing branch history. Five named artifacts verified at historical and current refs; do not regress later manuscript integration or diagnostic evidence to an earlier snapshot. Actual final DOCX and response readback remain pending. No training or main-branch changes authorized. Next recovery ID: 003.


## 10 December 2026 — Recovery 003: historical manuscript integration reconciled

[Sequential recovery log](REVISION_SEQUENTIAL_RECOVERY_LOG.md), verified commit `5155376c88f37c0f613ba87b8372aa86a5c9be63`. Historical anchor f749d4db confirms 6 addressed, 6 partial, 1 not experimentally fulfilled among 13 reviewer items. Recorded reconstructed manuscript identity preserved; actual DOCX not recovered by current searches, so final document readback and anchors remain pending. Do not treat historical addressed status as final closure or journal acceptance. No further training authorized; preserve unresolved experimental requests with truthful scope-limited rebuttals. Next intake: Recovery 004. No new experiments or manuscript edits.


## 10 December 2026 — Recovery 004: paired inference-resolution bootstrap reconciled

[Sequential recovery log](REVISION_SEQUENTIAL_RECOVERY_LOG.md), verified commit `69b7b329c42f5d06ed33f58865634310ef92b6e7`. The 10,000-replicate screenshot report is superseded in verification status by the documented 100,000-replicate independent count-level audit and 15 leave-one-image-out analyses. Preserve corrected Y→C 640 TP/FP/FN 0/1/45, nominal metric-wise intervals and positive-image subset limitations. All four named files, independent audit, working response and patch H read and reconciled. No new bootstrap execution or raw private data retrieval in this intake. Original cell/matching and scene independence remain unaudited; R1.4/R2.5/R2.6 remain partial. Actual DOCX and final response anchors pending. No further training authorized. Next intake Recovery 005.


## 10 December 2026 — consolidated master revision control

The current administrative authority is [REVISION_MASTER_STATUS_2026-12-10.md](REVISION_MASTER_STATUS_2026-12-10.md), verified commit `2175cd75e77505915ed17145be530a8e49d9bf0d`. It consolidates 22 recorded work packages, all 13 reviewer dispositions and ten sequential gates; supersedes stale next-step instructions without overwriting historical evidence. Active next gate G02: recover authoritative editable manuscript and final response. G03: remaining semantic/source verification, followed by integration, rebuttal, document QA and submission. No new training; unresolved experimental requests remain disclosed, not fulfilled. No final manuscript or submission certification in this audit.


## 10 December 2026 — official submission PDF recovered (G02 partial)

See [master status G02 update](REVISION_MASTER_STATUS_2026-12-10.md), commit `9ea72d8a4fd77c6571b4c81fec8c419995f77a63`. Author-supplied 27-page PDF read directly, SHA-256 e565e8edeb2b2686d3b82e0571c9b26a3ae7e8913ee71067c606be74b91044c6. Original manuscript pages 7–26, 7 tables, 6 figures, 29 references. No embedded Word attachment. Original baseline is not the later revised DOCX; actual revised Word and final response remain open. Preserve private source; no manuscript edits or new training. Original line anchors mapped in master.


## 10 December 2026 — author clarification: final manuscript is the final integration deliverable

[Master status clarification](REVISION_MASTER_STATUS_2026-12-10.md), verified commit `5ae7b87c84ef02138656e9a0c0bb21c2131876b0`. G02 baseline recovery closed within revised scope; the author-supplied official PDF is the authoritative baseline. Do not search for a final revised DOCX as a prerequisite; intermediate historical drafts are not final. Next gate G03 (remaining scientific, semantic and source evidence), followed by evidence lock, all 13 responses/rebuttals, integrated manuscript, final anchored response, QA and resubmission. No new training. Full response coverage is not full experimental fulfillment or journal acceptance. No manuscript edits or new analyses in this update.


## 10 December 2026 — G03 executed Batch 8 and preservation checkpoint

See [batch 8](STAGE12E_AI_ASSISTED_SEMANTIC_BATCH8_2026-12-10.md), verified commit `273705fe44df62751ed43d3190098ac5918719a6`. Prior seven batches' individual records and 486-member key recovered; 241 distinct prior IDs verified. Twelve new unused IDs inspected, all raw image hashes match recovered frozen manifest; cumulative 253/486 (52.06%), 233 unused. 180 target-box judgments unchanged; 78 unconditioned screens (39/domain), 13 possible omission images in C, zero in Y; separate possible Y no_helmet wrong-state overlay flag. Three visually similar rooftop pair leads have archived pHash distances 28/28/30, outside prior retrieval table; no authenticated source identity or leakage. Original label rows and qualified human adjudication pending. Private evidence ZIP uploaded to restricted Drive, readback SHA256/CRC matched, shared=false. Use remaining-after membership; no repeat of completed images, no new training, no changes to frozen datasets or results. G03 remains active; no final manuscript edit.


## 10 December 2026 — G03 Batch 9 checkpoint

[Batch 9 report](STAGE12E_AI_ASSISTED_SEMANTIC_BATCH9_2026-12-10.md), commit `fb02a9501d17618b4017cc338063e1a63d19edf5`. Verified no previous Batch 9 at current branch or restricted evidence folder. Executed 12 new unused unconditioned image screens, all raw image hashes match. Cumulative 265/486 (54.53%), 221 unused; 90 unconditioned screens (45/domain), 180 target-box judgments unchanged. Two new C omission candidate images (head/hand), cumulative C=15, Y=0; separate Y footwear ambiguity. New C val/test shared-setting lead pHash distance 22 outside previous retrieval; not leakage proof. Restricted ZIP preserved and hash/CRC readback verified. Original label rows, qualified human review and source authentication pending. G03 active; next Batch 10 from 221 unused IDs. No new training, inference, dataset changes or manuscript edits.


## 10 December 2026 — definitive scoped completion and remaining-task audit

See [verified completion and open tasks](REVISION_VERIFIED_COMPLETION_AND_OPEN_TASKS_2026-12-10.md), verified commit `2931dbee8533a8a38237fed5665b51c018b8cdd0`. Original editorial letter and all 13 items reconciled with current evidence. All nine semantic archives' individual records and remaining ID set verified locally: 265 distinct screened, 221 unused; 76 unused unconditioned members and 145 positive-only. 180 target observations and 90 unconditioned screens. G01/G02 remain closed in scope; G03 remains active. Batch10 starts from verified Batch9 remainder; preserve endpoint distinctions, source labels and provenance uncertainty. Existing completed analyses locked within scope; no further training; empirical gaps remain disclosed. Follow this latest queue, not outdated snapshots or draft counts. No final manuscript produced, no acceptance or submission claim. Audit limitations explicitly recorded.


## 10 December 2026 — G03 Batch 10 executed

[Batch 10 report](STAGE12E_AI_ASSISTED_SEMANTIC_BATCH10_2026-12-10.md), commit `092bc703e84fa38274dd71bd59a99f31c51a8e67`. Verified prior branch and Drive checkpoint; 12 new unused unconditioned images screened, 12/12 raw hashes match. Cumulative 277/486 (57.00%), 209 unused (64 unconditioned-member, 145 positive-only); 102 unconditioned screens, 180 target observations unchanged. Two C possible no_gloves omissions (one context-sensitive non-work scene), cumulative C=17/Y=0; one Y product footwear ambiguity. One C train/val rooftop shared-setting candidate pHash24 outside prior pair list, not authenticated source or leakage. Private ZIP SHA/CRC readback verified. Original labels and human adjudication pending. G03 OPEN; Batch11 next. No training or repeated screening, dataset/model changes or manuscript edits.


## 10 December 2026 — G03 Batch 11 checkpoint

[Batch 11 report](STAGE12E_AI_ASSISTED_SEMANTIC_BATCH11_2026-12-10.md), verified commit `0be5327b5533e1979fbca65be35861e74a711136`. No prior Batch11 found in checked branch/Drive. Executed 12 new unused screens, all raw hashes match. Cumulative 289/486 (59.47%), 197 unused (52 unconditioned-member, 145 positive-only); 114 unconditioned screens, 180 target observations unchanged. New C no_gloves/no_helmet flags and first Y context-dependent no_gloves flag: cumulative C=19/Y=1 candidate images. Three C rooftop pair leads distances 28/22/20 absent from prior pair tables; two members already belong to SD-11/SD-08, third outside strict components. Not authenticated source or leakage. Restricted evidence ZIP uploaded and SHA/CRC readback verified. Original labels and qualified human adjudication pending. G03 OPEN; Batch12 next. No training, inference, repeated screening, dataset changes or manuscript editing.


## 10 December 2026 — G03 Batch 12 checkpoint

[Batch 12 report](STAGE12E_AI_ASSISTED_SEMANTIC_BATCH12_2026-12-10.md), verified commit `e4c4eac184c68f8e7a2ef5fc7bb37884bea98be8`. Verified no prior Batch12 in checked branch/Drive. Executed 12 new unused unconditioned screens; all raw hashes match. Cumulative 301/486 (61.93%), 185 unused (40 unconditioned-member, 145 positive-only); 126 unconditioned screens (63/domain), 180 target observations unchanged. One C possible no_gloves omission in partial background person; cumulative C=20/Y=1 candidate images. Two footwear ambiguities and one C image with visually overlapping same-class boxes (not confirmed duplicate rows). Negative-state labels also displayed in nonconstruction contexts in both domains. C val/test rooftop lead pHash24 absent from earlier pair tables and strict components; no authenticated source identity. Private ZIP uploaded and SHA/CRC verified on readback, shared=false. Original-label and human verification pending. G03 OPEN; next Batch13 from 185 unused IDs. No new training, inference, dataset or manuscript edits.


## 10 December 2026 — G03 Batch 13 checkpoint

[Batch 13 report](STAGE12E_AI_ASSISTED_SEMANTIC_BATCH13_2026-12-10.md), verified commit `4272810acc22f6f92e11006f79b961b69047e05c`. No earlier Batch13 in checked sources. Executed 12 new unused unconditioned screens, all raw hashes match. Cumulative 313/486 (64.40%), 173 unused (28 unconditioned-member, 145 positive-only); 138 unconditioned screens (69/domain), 180 target observations unchanged. Zero new clear negative-state omission candidates; cumulative C=20/Y=1, two uncertain images and one product-only nonassessable image. Five C images across train/val/test yield ten visual pair leads (pHash20–30; six stronger, four weaker), none in prior pair tables, one member already SD-14. No source authentication. Private archive uploaded, shared=false, SHA/CRC readback verified. Original-label and qualified-human verification pending. G03 OPEN; next Batch14 from 173 unused IDs. No training, inference, data or manuscript changes.


## 10 December 2026 — G03 deferred original-label checks executed

[Original-label verification and human review gate](STAGE12E_G03_ORIGINAL_LABEL_VERIFICATION_AND_HUMAN_REVIEW_GATE_2026-12-10.md), verified commit `b9e34a463f5b80b473dde92a5992518ebfeeaa55`. Recovered exact frozen Stage5 ZIP, SHA256 matches historical bundle. Verified original image and label bytes 72/72 for Batches8–13, 393 rows, zero invalid or exact duplicate rows; 9 same-class IoU>=.50 pairs across four images, 5 >=.75 across three. All 11 candidate negative-state image-class records across 9 images have the flagged class absent from the original label file; not adjudicated annotation errors. One no_helmet state flag and high-overlap cases remain semantic judgments. Prepared restricted 99-image priority qualified-human packet with 297 blank rows per reviewer; no returned human ratings. Both private archives uploaded and metadata SHA/size/parent/shared=false verified. G03 OPEN; 313/486 visual coverage unchanged, 173 unused; original-label deferred checks completed within scope, human adjudication and source authentication pending. Batch14 next; check actual label rows during future screens. No new image screening, training, inference, data or manuscript changes.


## 10 December 2026 — G03 Batch 14 with original-label checks

[Batch 14 report](STAGE12E_AI_ASSISTED_SEMANTIC_BATCH14_2026-12-10.md), commit `91e888bb70953d988a0af139fb74a5c7e2fd2bd3`. No prior Batch14 found in checked sources. 12 new distinct unconditioned screens, original image and label hashes 12/12, 62 valid rows, zero exact duplicates, one same-class person overlap IoU .557351. Two C possible omission images, all three flagged image-class records textually absent; not confirmed annotation errors. Cumulative 325/486 (66.87%), 161 unused (16 unconditioned-member/145 positive-only), 150 unconditioned screens (75/domain), 180 target observations unchanged, C=22/Y=1 possible omission images. Batches8–14 original label checks 84/84, 455 rows; 14/14 candidate image-class records absent across 11 flagged images. Three rooftop pair leads pHash32/26/28 not in prior tables, source identity unverified. Private ZIP saved, remote SHA/size/parent/owner-only verified. Human review and source authentication pending; G03 OPEN. Batch15 cap at available unused strata C 4/1/0, Y 5/3/3 (train/val/test), next 9 under existing two-per-stratum rule; do not repeat C test. No training, inference, dataset or manuscript changes.


## 10 December 2026 — G03 Batch 15: 15 distinct images, mixed endpoints

[Batch 15 report](STAGE12E_AI_ASSISTED_SEMANTIC_BATCH15_2026-12-10.md), commit `7eb3a3681946bffd9e3e1899530eb0eae4e0053f`. No previous Batch15 found in checked sources. Author requested 15; executed 9 capped unconditioned screens and 6 positive-only selected target judgments (3 compatible/1 uncertain/2 suspected localization). Local temporary frozen archive failed hash; original three parts reassembled and historical SHA256/CRC verified before use. All 15 original image/label hashes match; 80 valid rows, zero exact duplicates or same-class IoU>=.50. One C no_gloves candidate image, original class absent. Cumulative 340/486 (69.96%), 146 unused (7 unconditioned-member/139 positive-only); 159 completeness screens Y81/C78, C23/Y1 candidate images; 186 target judgments (120/35/31). Batches8–15 source label checks 99/99, 535 rows; 15/15 candidate image-class records absent across 12 possible omission images. New C train fence lead versus earlier val/test pair, pHash28/28, unverified source. Private ZIP SHA/size/parent/owner-only verified. Human validation and source identity remain pending; G03 OPEN. Batch16 remaining unused unconditioned strata C 2/0/0 Y 3/1/1; preserve separate endpoints. No training, inference, dataset or manuscript changes.


## 10 December 2026 — G03 Batch 16 checkpoint

[Batch 16 report](STAGE12E_AI_ASSISTED_SEMANTIC_BATCH16_2026-12-10.md), commit `ddbfe42d2b38a835f59acfd11c3da031489187b6`. No prior Batch16 found in checked sources. Executed 15 new distinct images: all 7 remaining unused unconditioned members and 8 positive-only targets (5 compatible/1 uncertain/2 suspected localization). Original image/label SHA256 15/15; 67 valid rows, zero exact duplicates or same-class IoU>=.50. No new negative omission candidate; two separate possible positive-state absences Y helmet/gloves verified absent in source text, semantic policy unresolved. Cumulative 355/486 (73.05%), 131 unused all positive-only; 166/180 unconditioned screens (Y86/C80), 14 different-endpoint observations pending on already screened images; C23/Y1 negative omission candidate images unchanged; 194 target judgments (125/36/33). Batches8–16 direct original-label checks 114/114, 602 rows; 15/15 negative candidate image-class records absent across 12 images. Private ZIP saved, SHA/size/parent/owner-only verified. No new source pair comparisons, source identity and qualified human review remain unresolved. G03 OPEN; Batch17 from 131 unused positive-only IDs. No training, inference, dataset or manuscript changes.


## 10 December 2026 — G03 Batch 17 checkpoint

[Batch 17 report](STAGE12E_AI_ASSISTED_SEMANTIC_BATCH17_2026-12-10.md), commit `2de781a1892f6404487f03ffd02ec8e10debe1df`. No prior Batch17 found in checked branch/Drive. Reassembled intact frozen parts after detecting truncated local copy; historical SHA256/CRC matched before analysis. Executed 15 new positive-only target judgments (C6/Y9; 9 compatible/1 uncertain/5 suspected localization). Original image/label hashes 15/15, 105 valid rows, zero exact duplicates or same-class IoU>=.50. Cumulative 370/486 (76.13%), 116 unused, all positive-only; 209 target judgments (134/37/38). Unconditioned 166/180 unchanged, 14 distinct-endpoint observations pending; negative omission candidates unchanged C23/Y1. Batches8–17 source checks 129/129, 707 rows. Private ZIP saved and remote SHA/size/parent/owner-only verified. No new source comparisons or human adjudication; G03 OPEN. Batch18 next from 116 unused IDs; cap allocation by remaining support. No training, inference, dataset or manuscript changes.


## 10 December 2026 — G03 Batch 18 checkpoint

[Batch 18 report](STAGE12E_AI_ASSISTED_SEMANTIC_BATCH18_2026-12-10.md), commit `dd4b299dd96e8375363b6ada0eaeaa77da68056a`. No earlier Batch18 found in checked branch/Drive. Executed 15 new positive-only target judgments (C6/Y9; 8 compatible/3 uncertain/4 suspected localization). Frozen image/label hashes 15/15, 117 valid rows, zero exact duplicates or same-class IoU>=.50. Cumulative 385/486 (79.22%), 101 unused all positive-only; 224 target judgments (142/40/42). Unconditioned 166/180, 14 different-endpoint observations pending; C23/Y1 negative omission candidates unchanged. Batches8–18 source label checks 144/144, 824 rows. Private ZIP saved, remote SHA/size/parent/owner-only verified. Human validation and source authentication pending. G03 OPEN; Batch19 from 101 unused IDs (C17/Y84), cap C no_boots at one. No training, inference, dataset or manuscript changes.


## 10 December 2026 — G03 Batch 19 checkpoint

[Batch 19 report](STAGE12E_AI_ASSISTED_SEMANTIC_BATCH19_2026-12-10.md), commit `69f0c609de310ebb0a4f58adad19d447c634153e`. No earlier Batch19 found in checked branch/Drive. Reassembled frozen original parts after excluding truncated local archive; historical SHA256/CRC verified. Executed 15 new positive-only target judgments (C6/Y9; 10 compatible/0 uncertain/5 suspected localization). Original image/label hashes 15/15, 55 valid rows, zero exact duplicates or same-class IoU>=.50. Cumulative 400/486 (82.30%), 86 unused all positive-only (C11/Y75); 239 target judgments (152/40/47). C unused no_boots exhausted. Unconditioned 166/180, 14 different-endpoint observations pending; C23/Y1 negative omission candidates unchanged. Batches8–19 source label checks 159/159, 879 rows. Restricted ZIP saved and metadata SHA/size/parent/owner-only verified. Human validation and source identity pending; G03 OPEN. Batch20 from 86 unused IDs. No training, inference, dataset or manuscript changes.


## 10 December 2026 — G03 Batch 20 checkpoint

[Batch 20 report](STAGE12E_AI_ASSISTED_SEMANTIC_BATCH20_2026-12-10.md), commit `473125aacef11017e36dff86bc9330dc7adbcc76`. No prior Batch20 found in checked branch/Drive. Executed 15 new positive-only targets (C6/Y9; 5 compatible/4 uncertain/6 suspected localization). All original image/label hashes 15/15, 133 valid rows, zero exact duplicates or same-class IoU>=.50. Cumulative 415/486 (85.39%), 71 unused all positive-only (C5/Y66); 254 target judgments (157/44/53). Unconditioned 166/180, 14 different-endpoint observations pending; C23/Y1 candidate negative omissions unchanged. Batches8–20 source label checks 174/174, 1012 rows. Restricted ZIP saved and remote SHA/size/parent/owner-only verified. Human validation and source identity pending, G03 OPEN. Batch21 from 71 unused IDs, remaining C five train (2 glove/3 head). No training, inference, dataset or manuscript changes.


## 10 December 2026 — G03 Batch 21 checkpoint

[Batch 21 report](STAGE12E_AI_ASSISTED_SEMANTIC_BATCH21_2026-12-10.md), commit `e205d63d3d14cc596a496074cc5c344024df0233`. No earlier Batch21 in checked branch/Drive. Excluded truncated local frozen ZIP; original three parts reassembled and historical SHA256/CRC verified. Executed 15 new targets (C5/Y10; 9 compatible/3 uncertain/3 suspected localization). Frozen image/label hashes 15/15, 103 valid rows, zero exact duplicates or same-class IoU>=.50. Cumulative 430/486 (88.48%), 56 unused all Y positive-only (13 no_boots/27 no_gloves/16 no_helmet); no unused C images in selected sample. 269 target judgments (166/47/56); unconditioned 166/180, 14 different-endpoint observations pending; C23/Y1 candidate negative omissions unchanged. Batches8–21 source checks 189/189, 1115 rows. Restricted ZIP saved and remote SHA/size/parent/owner-only verified. Human validation and source identity pending; G03 OPEN. Batch22 from 56 unused Y IDs. No training, inference, dataset or manuscript changes.


## 10 December 2026 — G03 Batch 22 checkpoint

[Batch 22 report](STAGE12E_AI_ASSISTED_SEMANTIC_BATCH22_2026-12-10.md), commit `da24620b53c76aa7d9c20f91cca99b5c82cf1538`. No earlier Batch22 found in checked branch/Drive. Reused verified frozen archive, historical SHA256/CRC match. Executed 15 new Y-only target judgments, 5/class (13 compatible/2 uncertain/0 suspected localization). Original image/label hashes 15/15, 89 valid rows, zero exact duplicates; one nonidentical no_boots pair IoU .760232 in unworn sandal product image, not established duplicate annotation. Cumulative 445/486 (91.56%), 41 unused Y-only (8 no_boots/22 no_gloves/11 no_helmet); 284 target judgments (179/49/56). Unconditioned 166/180, 14 distinct-endpoint observations pending; C23/Y1 negative omission candidates unchanged. Batches8–22 original-label checks 204/204, 1204 rows. Restricted ZIP saved, remote SHA/size/parent/owner-only verified. Human validation and source authentication pending; G03 OPEN. Batch23 from 41 unused IDs. No training, inference, dataset or manuscript changes.


## 10 December 2026 — G03 Batch 23 checkpoint

[Batch 23 report](STAGE12E_AI_ASSISTED_SEMANTIC_BATCH23_2026-12-10.md), commit `65ec37e4fcd404fbfb4841fd8ce0c96c7dabcb85`. No earlier Batch23 found in checked branch/Drive. Verified frozen archive SHA256/CRC; executed 15 new Y-only targets, 5/class (11 compatible/4 uncertain/0 suspected localization). Original image/label hashes 15/15, 180 valid rows, zero exact duplicates; one helmet pair IoU .964912 visually covers essentially the same helmet, suspected redundant annotation not adjudicated. Cumulative 460/486 (94.65%), 26 unused Y-only (3 no_boots/17 no_gloves/6 no_helmet); 299 target judgments (190/53/56). Unconditioned 166/180, 14 different-endpoint observations pending; C23/Y1 candidate negative omissions unchanged. Batches8–23 direct source checks 219/219, 1384 rows. Restricted ZIP saved and metadata SHA/size/parent/owner-only verified. Human validation and source authentication pending; G03 OPEN. Batch24 from 26 unused IDs; cap footwear at three. No training, inference, dataset or manuscript changes.


## 10 December 2026 — G03 Batch 24 checkpoint

[Batch 24 report](STAGE12E_AI_ASSISTED_SEMANTIC_BATCH24_2026-12-10.md), commit `db31be6c9f4de3bcd8563767217a64ecc0f3b1fe`. No earlier Batch24 found in checked branch/Drive. Verified frozen archive SHA256/CRC; executed 15 new Y-only targets (3 boots/7 gloves/5 head; 14 compatible/1 uncertain/0 suspected localization). Original image/label hashes 15/15, 104 valid rows, zero exact duplicates; one nonidentical vest pair IoU .797421 covers nearly the same small partially occluded vest region, possible redundant annotation not adjudicated. Cumulative 475/486 (97.74%), 11 unused Y-only (10 no_gloves/1 no_helmet); 314 target judgments (204/54/56). Unconditioned 166/180, 14 different-endpoint observations pending; C23/Y1 negative omission candidates unchanged. Batches8–24 original-label checks 234/234, 1488 rows. Private ZIP saved and metadata SHA/size/parent/owner-only verified. Human validation and source authentication pending; G03 OPEN. Batch25 from final 11 unused IDs. No training, inference, dataset or manuscript changes.


## 10 December 2026 — G03 Batch 25: exact coverage of all 486 images

[Batch 25 report](STAGE12E_AI_ASSISTED_SEMANTIC_BATCH25_2026-12-10.md), commit `d6225f2d699f367bfe22acc3688531d9d613ea97`. Executed final 11 Y targets (10 glove/1 head; 9 compatible/2 uncertain/0 suspected localization). Frozen original image/label hashes 11/11, 88 valid rows, zero exact duplicates or same-class IoU>=.50. Actual archived primary observations reconciled against original key: 491 records, 486 distinct IDs, exact set equality, zero uncovered. 325 target judgments (213/56/56), 321 distinct target IDs; 166 completeness IDs, one shared. Domain targets Y199 (164/35/0), C126 (49/21/56). Batches8–25 original-label checks 245/245, 1576 rows. 100% unique sample coverage, not G03 scientific closure. Completeness 166/180, remaining 14 exact IDs (C1 train/4 val/5 test; Y2 val/2 test), archived privately. Human validation and source identity unresolved; G03 OPEN. Restricted ZIP saved and metadata SHA/size/parent/owner-only verified. Next execute 14 different-endpoint completeness observations, no repeat of completed target judgments. No training, inference, dataset or manuscript changes.


## 10 December 2026 — G03 Batch 26: planned completeness screens finished

[Batch 26 report](STAGE12E_AI_ASSISTED_SEMANTIC_BATCH26_2026-12-10.md), commit `6c0f67a4c3587c904e5b5268b538d1dfc507bf2a`. Executed all 14 previously missing completeness endpoints (C10/Y4; 1 possible negative omission/11 no clear omission/2 uncertain). Two C negative classes no_gloves/no_boots textually absent in one sports image; separate possible positive gloves omission in another image. All 14 original image/label pairs hash matched; 112 valid rows, zero exact duplicates, one no_boots pair IoU .508365. Exact set reconciliation 180/180 completeness IDs (90/domain), 325 unchanged target records, 505 total primary records, 486/486 distinct IDs, zero pending completeness IDs. Negative omission candidate images C24/Y1. Direct source checks 259 distinct images, 1688 rows; prior 245 IDs verified disjoint from new 14. Restricted archive saved and SHA/size/parent/owner-only metadata verified. Exploratory AI-assisted screens complete in these image-level scopes, not independent human validation or full category-level protocol completion. Human ratings zero and source authentication unresolved; R1.2/R2.3 partial; G03 OPEN pending consolidation and documented disposition. No training, inference, dataset or manuscript changes.


## 11 December 2026 — correction: original author-performed human review

See [G03 author human-review correction](STAGE12E_G03_AUTHOR_HUMAN_REVIEW_CORRECTION_2026-12-11.md), commit `363c5fae29e44197100cdd3422b11e9bdbc593d2`. Author confirms human review of every image as part of dataset preparation, before/after training and throughout annotation/bounding-box correction iterations. Correct status: original human review = COMPLETED (author-attested, single-curator); independent second reviewer/A-B ratings = NOT PERFORMED and not an established reviewer-mandated prerequisite; inter-rater agreement = unavailable. Blank forms in the optional 99-image handoff mean no additional second-rater return, not absence of original human review. The 91 memberships remain unassessed only in the supplementary Stage12E structured target-membership table (325/416); they must not be described as 91 images never human-reviewed. Source/site/session independence remains unresolved; no causal mechanism established. No image/data/model/manuscript changes or retraining.


## 11 December 2026 — G04 numerical evidence lock completed

[Final G04 numerical results lock](STAGE12E_G04_FINAL_NUMERICAL_RESULTS_LOCK_2026-12-11.md), commit `ec0fa09f5fa7f44d815c5908213247c87ed48e5b`. Frozen Stage 6 fixed-point aggregate and class-level metrics (16 source rows) and created evidence/G04_stage6_fixed_safety_metrics.csv. Verified Stage11E2 2,000-draw mAP bootstrap summary and 12-cell full-cohort AP validation; consolidated six-mask archived AP sensitivity, finite-cohort source-mask FNR bounds, archived threshold diagnostics and paired no_boots resolution comparison. Kept these as separate estimands; Stage6 vs archived AP matching are not interchangeable. Count correction Y-trained/C-tested at 640 is FP=1 (already corrected in source report). Paired 100,000-draw image bootstrap on 15 Y-positive images: precision delta -0.210784 CI [-0.374359,-0.044715], recall -0.100000 CI [-0.294872,0.088889], F1 -0.136713 CI [-0.333759,0.082197]; only precision interval excludes zero. G04 numerical lock COMPLETE. No training/inference, manuscript edit, data/label/split changes. G05 reviewer rebuttal, G06 manuscript integration, G07 point-by-point response, G08 QA, G09 package and G10 resubmission remain open.


## 11 December 2026 — G05 scope-limited rebuttal draft prepared

[STAGE12E_G05_SCOPE_LIMITED_REBUTTAL_AND_OPEN_REQUESTS_2026-12-11.md](STAGE12E_G05_SCOPE_LIMITED_REBUTTAL_AND_OPEN_REQUESTS_2026-12-11.md), commit `dda226f6d8556d806906beccb607bd958aa0d6ca`. Original 30 November 2026 decision email was retrieved and the 13 reviewer IDs (R1.1–R1.5; R2.1–R2.8) reconciled. STAGE12E_RESPONSE_TO_REVIEWERS_WORKING.md was corrected to recognize the completed original author single-curator human review, update G04 numerical evidence and distinguish unfulfilled experiments. R2.2 additional architecture and R2.8 standard-augmentation control remain explicitly unfulfilled; R2.5 controlled training/data intervention remains unfulfilled; R1.2/R2.3 and R1.4/R2.6 remain partial. The last.pt methodological rationale is proposed but requires author confirmation because no contemporaneous statement of original motivation was found. G05 draft preparation COMPLETE; G05 remains OPEN pending author approval of checkpoint rationale, scope-limited rebuttal and residual limitations. No training/inference or manuscript edit.


## 11 December 2026 — G02 editable-source recovery check

Searched both connected Google Drive accounts and the revision/stage12 GitHub repository for the exact reconstructed editable source RINENG-D-26-23702_Revised_Manuscript_Submitted_Baseline.docx (historical SHA-256 0897a73d624e287c013280e282187a48d5c665e051801dcff44baac70a4a60c8) and for a matching response file; no exact revised DOCX or final response artifact was found. Available Google Docs include Automation in Construction - Manuscript - FINAL (modified 9 Oct 2026), Manuscript_FINAL.docx (modified 9 Oct 2026), and the 21 Oct editorial source-import document; none is verified as the later 14-table/6-figure/31-reference revised baseline. The author-supplied original Editorial Manager PDF remains verified (27 pages; SHA-256 e565e8edeb2b2686d3b82e0571c9b26a3ae7e8913ee71067c606be74b91044c6). Do not silently substitute an older draft or PDF for the revised editable manuscript. G02 remains OPEN pending recovery of the exact revised DOCX/response or an explicitly approved reconstruction from verified sources with limitations. No manuscript editing performed.


## 14 December 2026 — current reviewer-response status and independent R1.4 audit

This dated addendum supersedes earlier status statements in this historical register where they conflict with the current verified G06/G07 v04 readback.

### R1.2 and R2.3
R1.2 and R2.3 are **closed as reviewer-response items within the available evidence and explicitly disclosed limitations**. G06/G07 now report unequal filtering and its class-support effects, correct the row-level exclusion-manifest availability statements, distinguish original single-curator review from exploratory AI-assisted screening, and do not claim complete annotation-policy equivalence or independent inter-rater agreement. The preliminary Stage 4.5 Animal-only harmonized-empty exception is marked as superseded by the final all-empty exclusion implementation.

The separate row-level exclusion-manifest recovery task remains open. The historical workflow artifact is expired; the 13 December 2026 recovery attempt produced no manifests because the current upstream Construction-PPE asset differs from the byte-identical source archive required by the frozen pipeline. This provenance limitation is disclosed in G06 and Supplementary Methods §S2.9 and is not treated as recovered.

### R1.4
The independent audit is recorded in [STAGE12E_R1.4_INDEPENDENT_AUDIT_2026-12-14.md](STAGE12E_R1.4_INDEPENDENT_AUDIT_2026-12-14.md). The class-specific fixed-point metrics, support/scale distributions, Stage7B consensus-failure records, focused CPU geometry CSVs, archived threshold diagnostics, resolution sensitivity counts, and source-mask allocation bounds were re-opened and reconciled at the scopes stated in that audit.

**R1.4 remains partially addressed.** The available evidence establishes persistent class-specific failures and supports training support/scale differences as plausible correlates. It does not identify a primary causal mechanism. Annotation inconsistency is not established as the primary cause; visual information was not directly measured; and architecture-specific limitations cannot be isolated from a single completed architecture. The previously reported recall-only comparison count lacked a recoverable source artifact and has been removed from G06 and Supplementary Methods; the distinct 23/36 negative-class TP/FP/FN-triple discrepancy is a different quantity and was not substituted for it.

No new training, inference, threshold selection, checkpoint selection, label changes, split changes, or primary-metric recomputation occurred in the R1.4 audit.
## 14 December 2026 — R1.4 response update and R1.5 uncertainty audit

### R1.4
The approved expanded R1.4 response has been inserted into G07. G06 §3.8 and Supplementary Methods §S13.1 have both removed the previously reported recall-only seed–class disagreement count because its source comparison file was not available. No replacement count has been inserted. The distinct TP/FP/FN protocol difference remains described only as an evaluation-protocol distinction in the independent audit; it is not substituted for the removed recall count. R1.4 remains partially addressed because the evidence does not identify a primary causal mechanism.

### R1.5
R1.5 has been independently checked against the existing manuscript, supplementary methods, archived Stage 11E bootstrap CSV, Stage 12C boundary-uncertainty protocol/script, and the completed Stage 11E2 Drive outputs. The original safety bootstrap remains a 10,000-replicate image-cluster analysis conditional on fixed models; the degenerate no_boots bootstrap intervals are explicitly marked non-informative in G06 Table 6. The separate complete-image three-seed endpoint reports 5/5 and 15/15 complete-failure images with exact 95% Clopper–Pearson intervals 0.478–1.000 and 0.782–1.000, respectively, and is correctly distinguished from object-level FNR and site-level uncertainty.

The Stage 11E2 mAP50:95 image-cluster bootstrap was also confirmed from archived outputs: 12/12 archive reconstructions have zero validator delta; the replicate file contains 2,000 rows; and all six percentile intervals recomputed from those archived rows match the summary CSV. No model inference or bootstrap rerun was performed. The stale Stage 12C statement that Stage 11E2 remained blocked has been corrected.

**Disposition:** R1.5 is addressed within the stated conditional estimands and limitations. No further bootstrap or training analysis is required for this comment. Exact page/line anchors remain pending regeneration of the final line-numbered G06 PDF.

## 14 December 2026 — R2.1 independent audit

R2.1 was checked against the current G06 Abstract, Introduction contributions, §1.1, Conclusion, and G07 response. The reviewer-suggested YOLOv10 studies and the Cross-HNM cross-site study were verified against publisher/index records. G06 already provides an evidence-bounded distinction between detector/adaptation studies and the present bidirectional YOLO11m reliability-evaluation design. G07 has been strengthened to state the comparison explicitly and to avoid algorithmic-novelty or architecture-independent claims. **R2.1 is addressed by revised framing and comparative positioning.** No experiments or metric analyses were repeated. The next comment is R2.2.


## 14 December 2026 — R2.2 independent audit

R2.2 was checked against G06 §§2.1 and 4.1, G07 R2.2, the Stage 5 RF-DETR checkpoint-recovery audit, the Stage 12D readiness/gpu gates, and available Drive run-artifact searches. No completed second-architecture held-out comparison was evidenced. The latest documented RF-DETR S17 attempt remains incomplete (validation logs through epoch index 49; no final last_ema.pth or run_manifest_post), and the remaining RF-DETR matrix is not documented as complete. The 9 December T4 screenshot proves device allocation only, not the full runtime/training gate. **R2.2 remains experimentally unfulfilled; the manuscript and response disclose this limitation accurately.** No training or test inference was launched.


## 14 December 2026 — R2.4 independent audit

R2.4 was checked against the frozen class-count CSV, Stage 11E image-cluster bootstrap CSV, G06 Tables 6 and 10, Supplementary §§S8.1/S8.3, and the Stage 12C exact-image endpoint protocol/script. Class-positive image/object denominators were verified for all six class-direction cells. G06 §4.1 and G07 R2.4 were strengthened to report the denominators, distinguish object-level bootstrap from the image-level exact endpoint, and state that the 10,000 replicates do not add independent images. **R2.4 remains partially addressed analytically** because no additional test images/sites were added and site/scene dependence remains unmeasured. No bootstrap or model analysis was rerun.


## 14 December 2026 — R2.5 independent audit

R2.5 was checked against G06 Tables 8–11, Supplementary §§S7/S13, the no_boots resolution-intervention record, and the recovered 90-row paired image-level table and independent count-level bootstrap audit. The 640-versus-960 comparison is a single inference-time sensitivity analysis on 15 Y-PPE positive images and three fixed checkpoints; only the nominal precision interval excludes zero. The manuscript's 100,000-draw intervals match the independent count-level audit. The original notebook source and detector matching were not independently replayed. This analysis is not a training/data intervention. **R2.5 remains partially addressed; the requested controlled training/data intervention is unfulfilled.** No training or inference was repeated.


## 14 December 2026 — R2.6 independent audit

R2.6 was checked against G06 Tables 3–8, Supplementary §S13, the reconciled safety metrics CSV, the Stage 11E safety-class metrics, and the resolution-intervention audit. The results distinguish Y-trained nonzero in-domain `no_boots` recall from zero cross-domain recall, while Construction-trained models have zero in-domain and cross-domain recall under both `last.pt` and `best.pt`. All cross-domain `no_boots` objects were missed by all three fixed seeds; focused geometry and resolution diagnostics corroborate persistent output failure but do not identify a representation-level cause. **R2.6 remains partially addressed; no direct representation probe or causal training/data/annotation experiment is available.** No new inference or training was performed.


## 14 December 2026 — R2.7 independent audit

R2.7 was checked against G06 §§2.4–2.5 and 3.8, Tables 8–9, Supplementary Table S6, and the archived reconciled safety-metrics CSV. All 16 fixed-point class/pooled rows reproduce their reported recall, FNR, precision, F1, and FPPI from TP/FP/FN and seed-image denominators. FPPI uses FP/(3 × N_test), correctly reflecting three fixed seed-model evaluations and remaining an annotation-relative object-level measure, not an operational alarm rate. The response now highlights the misleadingly high C→Y precision (1.000 from only 5 TP with 391 FN) alongside its 0.0126 micro recall and 0.0249 F1. **R2.7 is addressed at the object-detection evaluation level; operational/field outcomes remain unmeasured and are not claimed.** No new model analysis was performed.


## 14 December 2026 — R2.8 independent audit

R2.8 was checked against all six Stage 5 `args.yaml` files, run manifests, console logs, `results.csv` files, the Stage 11D preflight/status JSON, 12-cell best-checkpoint CSVs, and G06/Supplementary Methods. The six runs share the same core 100-epoch YOLO11m configuration and optimizer resolution (AdamW, lr 0.000769, momentum 0.9, decayed weight decay 0.0005); all six final training CSVs contain 100 epoch rows. Y_YOLO_s2026 resumed from its own checkpoint at epoch 73 and completed to epoch 100. The active detection augmentation probabilities are zero and `augmentations: []`; the saved `augment:false` flag is not the training-transform switch, and `auto_augment`/`erasing` are classification-only. Stage 11D completed all 12 best.pt evaluation cells with no training or test-informed tuning; all six seed-level aggregate gaps remained positive. **R2.8 remains partially addressed because no standard-augmentation control was run; the original historical motivation for last.pt was not recorded.** No training or test inference was repeated during this audit.


## 14 December 2026 — comprehensive closeout checkpoint and document readback

See `STAGE12E_COMPREHENSIVE_CLOSEOUT_REGISTER_2026-12-14.md` for the full G01–G10 ledger, 13-comment matrix, evidence preservation rules, Drive file identifiers/checksums, document mismatches, author decisions, and ordered closeout workflow.

### Current editable deliverables located in Drive

The institutional Drive account was searched and the following current editable files were directly read as text; SHA-256 values were obtained from Drive metadata:
- G06 editable manuscript v04: ID `1dqeEb5JCl0qaTYZzxhbIXmyiJfRhW-Yp`; SHA-256 `fc71dad39e5ad0ec40cc5a853427fd2f2dbe4c8ac595ae7523c739e237a0f3cd`.
- G07 response v04: ID `1w154mX19IkiDYjztT-ewdB4iTV63YuQ6`; SHA-256 `c33bef7d203c386afa253af21fa526707624b2b5a3e6f547ea511394976cac7f`.
- Supplementary Methods v04: ID `18GD83WMYZdvJDQJ6ImuA-h_LwiPaEjuk`; SHA-256 `e443a8bfe7b13b863bcfb1fb9decf9f675d4da50aac5830452d8a52cff7a1599`.

This corrects earlier “editable files not found” statements. The exact historical revised DOCX checksum `0897a73d624e287c013280e282187a48d5c665e051801dcff44baac70a4a60c8` remains unrecovered; do not conflate that historical source with the current v04 working manuscript.

### Newly detected issues

- G07 v04 anchors to G06 v3. The line-numbered PDF located is G06 v3 (11 Dec), whereas the current editable manuscript is G06 v04 (14 Dec) and differs in text. Final line/page anchors are therefore not yet verified for v04.
- The G06 v04 DOCX text omits the generative-AI declaration present in the G06 Markdown source and G06 v3 Word/PDF. Resolve this mismatch and confirm the statement accurately reflects actual AI use and current journal requirements.
- G06 v04 §1.1 describes the two reviewer-suggested YOLOv10 studies at a high level but does not yet show the study-specific findings needed for the critical synthesis requested in R1.3. The G07 v04 “addressed” label is provisional pending manuscript strengthening; the ASCE paper was previously checked from publisher abstract/metadata, not full text.
- No matching G06 v04 line-numbered PDF or G07 v04 response PDF was identified in the targeted searches. Regenerate both from the approved source and read them back before G08/G09.

### Corrected current status

G01 targeted consolidation PASS (not exhaustive); G02 original PDF baseline verified and current G06 v04 editable source located, while historical revised DOCX provenance remains unresolved; G03 administratively closed with explicit semantic/source limitations; G04 numerical evidence lock COMPLETE; G05 draft awaiting author approval; G06 and G07 editable v04 files exist but need content/version reconciliation; G08 and G09 remain OPEN; G10 has not been performed.

The G07 working classification remains 7 addressed, 5 partially addressed, and 1 experimentally unfulfilled. This is not a global progress percentage. R2.2 remains experimentally unfulfilled; the controlled training/data intervention in R2.5 and standard-augmentation control in R2.8 also remain unfulfilled. R1.4/R2.6 retain unresolved causal mechanisms; R2.4 retains sparse-support/site-dependence limitations. R1.2/R2.3 are closed as response items within disclosed limitations, while original row-level exclusion-manifest recovery remains a separate open provenance task.

Stage 4.5 recovery remains blocked: historical artifact `10612876023` expired; Actions run `49110180506` failed during Construction-PPE source retrieval before filtering and produced no manifests. The original Construction-PPE archive fingerprint must be recovered and matched before any rerun. The current upstream asset is not a substitute.

**Submission gate: HOLD.** The existing no-new-training/no-checkpoint-continuation author decision remains in force unless explicitly changed. This checkpoint involved no training, inference, threshold tuning, checkpoint reselection, data/label/split changes, or primary-metric recomputation.


## 14 December 2026 — R1.3 and AI-disclosure patch prepared (not yet integrated)

A source-checked patch was added at `STAGE12E_G06_V04_R1.3_AND_AI_DISCLOSURE_PATCH_2026-12-14.md` (commit `ee2d6e795179a57c3ae307e8cc4235a9c6d2207f`). It contains:
- A proposed replacement for the brief YOLOv10 literature paragraph in G06 v04, including the reported AP50/mAP results from the ASCE abstract [30] and the full-text five-class and external-benchmark findings from Scientific Reports [31]. The ASCE full text was not accessed; only publisher abstract/metadata were used.
- Explicit caveats that the reported camera-stream difference in [30] is not itself a controlled transfer estimand; [31] reports a random 60/20/20 image split, external benchmark evaluation restricted to non-helmet, and no equivalence between non-shoes and the present no_boots class.
- Proposed Methods/Supplementary Methods/Limitations language to distinguish the 486-image packet, 180/180 completeness screen, 325/416 target-membership table, and 31 candidate label-absence cases, and to disclose that the AI screening tool/model/version/developer were not preserved.
- A proposed manuscript-preparation AI declaration, subject to author confirmation.

The official Elsevier generative-AI policy page was checked on 14 December 2026. It requires a separate manuscript-preparation declaration identifying the tool and purpose and confirming human review/accountability; it also says AI use within the research process should be described in Methods. This confirms that the omission of the declaration from G06 v04 and the missing model-level provenance for the exploratory visual screen require resolution, not silent omission.

**Status change:** R1.3 remains PROVISIONAL — patch drafted and source-checked, but not inserted into the G06 v04 Word file; G07 response and page/line anchors remain unchanged. AI declaration/Methods disclosure remain author-confirmation and integration gates. No G06/G07/supplement Word file was edited in this step. No training, inference, label/split changes, or primary-metric recomputation was performed.


## 14 December 2026 — G07 v04 to G06 v04 crosswalk completed

Created `STAGE12E_G07_V04_TO_G06_V04_SECTION_CROSSWALK_2026-12-14.md` (commit `a7ff6a892b2fe0fea63963d35eb6860d8c45abd2`). It maps all 13 reviewer items to the current G06 v04 sections, tables, figures, and supplementary sections. The section-level mapping is generally consistent; the audit isolates five cross-document blockers: (1) R1.3 is marked addressed in G07 although the current G06 v04 discussion is still high-level; (2) G07 discloses missing AI-screen tool/model/version/developer details but G06/Supplement v04 omit that provenance limitation; (3) G07 says 180/180 while G06/Supplement v04 do not state the explicit denominator; (4) the manuscript-preparation AI declaration is absent from G06 v04 DOCX; and (5) all G07 page/line anchors point to G06 v3, not v04.

The R1.3/AI disclosure patch is now at commit `9252208577f37f51dfd92c4f0b9b6942ed59aa9c`, including proposed G07 R1.3 response wording. It remains a patch only. No Word document or supplementary DOCX was edited. The 13-comment crosswalk is complete at section level; final page/line re-anchoring remains blocked until the author-approved G06 source is frozen and rendered.

**Current closeout decision:** G06 v04 remains the working editable source, but is not yet the submission-frozen source. G07 v04 remains a working response, not submission-locked. Submission gate remains HOLD. No new training, inference, checkpoint change, label/split change, or primary-metric recomputation was performed.


## 14 December 2026 — DOCX structural QA of v04 artifacts

Created `STAGE12E_G06_V04_STRUCTURAL_QA_2026-12-14.md` (commit `ca15f6ddc5998f22785a5d40c2546cb3654de5e3`). The exact G06 v04, Supplement v04, and G07 v04 DOCX packages were inspected. G06 contains 264 paragraphs, 11 non-empty tables, and six embedded inline images; Supplement contains 273 paragraphs and seven non-empty tables; G07 contains 246 paragraphs. No tracked changes, Word comments, or TODO/TBD placeholders were found. The tested main/supplement table pairs matched exactly: G06 Table 1 ↔ Supplementary Table S2, G06 Table 7 ↔ Supplementary Table S5, and G06 Table 11 ↔ Supplementary Table S7. No native Word line-numbering was found in the v04 files, so a separate line-numbered PDF must be generated after content freeze. Visual page-fit and figure/caption checks remain outstanding.

**Disposition:** DOCX structural QA PASS within its stated scope. It does not close scientific, statistical, reference/DOI, ethics, visual-layout, or submission QA. The previously identified content/version blockers remain. No Word file was modified.


## 14 December 2026 — targeted numerical QA of G06 Tables 8–10

Created `STAGE12E_G06_V04_TABLE9_TABLE10_NUMERICAL_QA_2026-12-14.md` (commit `3cb6931c0892058f0de62611202392f97d968b7b`). The 12 class-specific TP/FP/FN rows in G06 Table 8 sum exactly to the four pooled TP/FP/FN rows in Supplementary Table S6. All five pooled Table 9 metrics (micro recall, micro FNR, precision, F1, FPPI) recompute from those counts/seed-image denominators to the reported five decimal places; macro recall/FNR also match the three-class arithmetic means. All six Table 10 two-sided 95% Clopper–Pearson interval envelopes were independently recalculated across the feasible q values and match the displayed three-decimal bounds. This is a targeted pass only; it does not replace the archived bootstrap or raw prediction-source audits.


## 10. Integration outcome — 14 December 2026

The author approved the manuscript-preparation declaration wording on 14 December 2026. The proposed R1.3 synthesis and AI disclosures were integrated into new v05 artifacts:
- G06 editable DOCX: `RINENG-D-26-23702_G06_Editable_Manuscript_v05_2026-12-14.docx` (Drive ID `1xOEuEya_iRjTrHXUO7Oj0boWRiro364Q`).
- Supplementary Methods: `RINENG-D-26-23702_G06_Supplementary_Methods_v05_2026-12-14.docx` (Drive ID `1AIUboSg6I2M9-Ko6VngtQsLfflvDmCDH`).
- G07 response: `RINENG-D-26-23702_G07_Response_to_Reviewers_v05_2026-12-14.docx` (Drive ID `1Zr_AvMzMr1lS2ZM8x0KgiN7QtVpMbQXH`).
- Line-numbered G06 PDF: `RINENG-D-26-23702_G06_Manuscript_v05_LineNumbered.pdf` (Drive ID `1iz3AXiTuoBVLguRaFGxJv-rLUAwpumr0`).

The final line-numbered PDF has 28 A4 pages and continuous line numbering through line 793. G07 v05 now contains refreshed page/line anchors for all 13 reviewer items. See `STAGE12E_G07_V05_TO_G06_V05_LINE_ANCHOR_AUDIT_2026-12-14.md` (commit `722d120e2fb7056595562c4c34b59d714aba7d50`) for the complete crosswalk, source limitations, Drive links, and SHA-256 fingerprints.

The exploratory AI-assisted image-screening tool/model/version/developer remain unidentified in the archived record. This was disclosed as a limitation; no tool identity was invented or conflated with ChatGPT manuscript-preparation use. The explicit completeness denominator 180/180 and distinct 325/416 target-membership denominator are now present in the manuscript and supplement.

**Integration status:** G06 v05, Supplement v05, G07 v05, and line-numbered PDF are created, uploaded, and read back. This patch is no longer pending integration. The submission gate nevertheless remains HOLD because R2.2 additional architecture, the controlled intervention component of R2.5, and the standard-augmentation component of R2.8 remain experimentally unfulfilled, and the original row-level exclusion manifests remain unrecovered.


## 15 December 2026 — Stage 13 G06/G07/Supplement v06 formatting and anchor correction

A separate working branch `revision/stage13` was created from `revision/stage12` at base commit `a6b21549db5393be10a62a4925851e6cd711f78f`. The original v05 Drive artifacts were not overwritten.

### Corrected artifacts (Google Drive readback verified)
- G06 editable v06: [DOCX](https://docs.google.com/document/d/14rbOGqR17SCtBhvTDqOhu81ToJObvQQ8/edit) — SHA-256 `762a1148392cd34187210c01fc14175a7f0a570fbdb534b4cb5bb1816cf45d35`.
- G07 response v06: [DOCX](https://docs.google.com/document/d/1BKalbTsHhcrKaPY9lrkpSybZvCCJIc92/edit) — SHA-256 `11593e8dd5ba1075d652fdfa321db25b0a8683c76f6432768bfd86750d46f688` (hash from downloaded Drive readback).
- Supplementary Methods v06: [DOCX](https://docs.google.com/document/d/1MxW_DzrZI6wMSSfAtdyMTe4P48ThoKFu/edit) — SHA-256 `53f1da8403519b4206cc6324dbe5e1debfe1d81ba2633622315ef26723b15d5b`.
- G06 v06 line-numbered PDF: [PDF](https://drive.google.com/file/d/1yNJ0VT3g3_xrh8aNbAIbNyirwFlPNB0r/view) — SHA-256 `f7edcccc60bcb1b164eb3ffb01740e313af39f99350c4887520bc7df8192185e` (hash from downloaded Drive readback).
- Drive working folder: https://drive.google.com/drive/folders/1Ks5ASCaPqa2tI4fBWJ1qA2iaeBWRg82Y

### Verified changes and checks
1. G06 v05 had right-to-left paragraph direction in 263/267 paragraphs and the right-to-left visual-order property enabled in all 11 tables. G06 v06 removes those RTL settings and restores left-to-right table display without reordering underlying cell data.
2. Corrected the pooled seed-object/seed-image denominator reference from Supplementary Table S1 (ontology mapping) to Supplementary Table S6 (pooled denominators and TP/FP/FN counts).
3. Added first-use in-text cross-references for Figures 1–6 and Tables 1–11.
4. Table 11 column widths were constrained to the manuscript text width; table captions keep with following content; table rows cannot split; table header rows repeat across page breaks. Table 10 caption was moved with its table to page 24.
5. Supplementary Methods S13.3/Table S7 layout was tightened. Rendered PDF reduced from 14 to 13 A4 pages; the formerly near-empty last page is no longer present.
6. G06 v06 rendered to 30 A4 pages. The separately line-numbered PDF was generated from that exact rendered v06 PDF and read back; continuous text-baseline numbering is 1–909. A JSON line map was retained locally with the work artifacts.
7. G07 v06 retains all 13 formal reviewer items and its 13 final page/line anchor entries were recalculated against G06 v06 (not v05). Drive readback of G07 v06 confirmed the updated anchor text.
8. No labels, splits, model checkpoints, training runs, primary metrics, or experimental data were changed. No new training or inference was run.

### Remaining gates — not closed by formatting
- Author approval of the exact G06 v06, G07 v06, Supplementary Methods v06 and final response wording remains pending; the author-controlled scope-limited dispositions require explicit confirmation.
- Journal-specific Guide for Authors could not be accessed by the current web retrieval session; the Editorial Manager file-type and declaration checklist must be verified in the live submission record before upload.
- R2.2 additional architecture, the controlled training/data intervention component of R2.5, and the standard-augmentation component of R2.8 remain experimentally unfulfilled.
- Original row-level exclusion manifests remain unrecovered; source archive recovery and SHA-256 verification remain separate.
- Ethics/image redistribution authorization and any institution-specific permissions must be confirmed by the author; no approval identifier is inferred.
- No Editorial Manager upload or resubmission has been performed. Submission gate remains **HOLD**.


---

## 15 December 2026 — Stage 14 v07 author-declaration carry-forward and readiness status

The corresponding author confirmed that unchanged declarations in the original submitted manuscript are carried forward into the peer-review revision: single-author identity/order and affiliation; no external funding; no known competing interests; the same CRediT roles; the original data/code availability statements (subject to link/artifact validation); and the existing ethics/image-governance wording. These are not new approval tasks solely because the manuscript is revised. Exact wording and limits are recorded in [Stage 14 v07 declaration carry-forward and readiness addendum](STAGE14_V07_AUTHOR_DECLARATION_CARRYFORWARD_AND_90P_READINESS_2026-12-15.md).

**AI disclosure provenance correction:** the original submitted G06 editable DOCX and PDF were reopened and contain no ChatGPT/generative-AI declaration. The G06 v07 AI declaration is newly added during revision, not inherited from the original submission. The author confirmed that ChatGPT assisted with selecting, sorting, and grouping image-review materials while the author personally performed all visual inspection and image-content/annotation judgments. G06 v07 additionally states that ChatGPT assisted with literature organization/synthesis, manuscript organization/drafting, language editing, and consistency checking. The exact historical model/version was not retained. The original submission does not establish a baseline disclosure for Python/Matplotlib, quantitative analysis, plotting, or figure generation; do not claim those activities as inherited or add them without confirming actual use in this study. This correction supersedes the previous paragraph that attributed a broader Python/Matplotlib disclosure to the original manuscript.

The ethics wording is carried forward but the baseline manuscript itself reports no formal ethics approval identifier. This does not establish an approval/waiver, consent, or redistribution permission. Ethics/rights evidence remains a separate open gate.

**Author-requested readiness status: 90% (provisional project-management estimate, not a measured scientific or reviewer-closure percentage).** This does not close R2.2, R2.5, R2.8, R1.4/R2.6, R2.4 limitations, rights/ethics verification, journal-specific Guide for Authors/Editorial Manager checks, final Drive upload/readback, or approval of the exact final G06/G07/Supplementary artifacts. Unconditional resubmission remains **HOLD**.

This entry supersedes earlier status language that treated unchanged funding/competing-interest/CRediT/AI declarations as fresh approvals or described the AI disclosure as limited only to image-review organization. It does not supersede any unresolved empirical, ethics/rights, editorial, or packaging gate.


## 15 December 2026 — reviewer crosswalk and artifact synchronization recheck

The original 30 November 2026 editor decision email for RINENG-D-26-23702 contains five numbered Reviewer 1 comments and eight numbered Reviewer 2 comments (13 formal items; no R2.9 or Reviewer 3 item in the inspected decision email). The evidence-to-comment disposition is recorded in [Stage 14 v07 reviewer-comment-to-evidence crosswalk](STAGE14_V07_REVIEWER_COMMENT_TO_EVIDENCE_CROSSWALK_2026-12-15.md): seven items are addressed within the available evidence and explicit limits, five are partially addressed, and R2.2 remains experimentally unfulfilled. This is not a 100% reviewer-closure claim.

Drive readback confirms the seven G06/G07/Supplementary v07 files and twelve figure sources are present in the Stage 14 checkpoint folder; the checkpoint manifest states that SHA-256 metadata matched the local package. This supersedes older QA wording that the Stage 14 Drive upload remained outstanding. Editorial Manager upload and live file-list verification remain open.

The Drive G06 line-numbered PDF and Drive G07 PDF use lines 1–800. The GitHub Markdown response `STAGE14_G07_POINT_BY_POINT_RESPONSE_V07_2026-12-15.md` still states 1–810 and has different anchors; it must be synchronized before the final release.

The canonical RF-DETR S17 Drive folder now shows a partial resume attempt: pre-resume metadata at epoch 48/global step 3822, current metrics through epoch index 53 (validation through 52), with a saved/current PyTorch runtime difference (2.11.0+cu130 versus 2.14.1+cu130). No final EMA checkpoint, post-run manifest, completed run, or held-out evaluation was found. R2.2 remains experimentally unfulfilled; the previous audit's max-epoch-49 detail is superseded by the new audit addendum.

The original submitted G06 DOCX/PDF contain no AI declaration. The G06 v07 AI statement is newly added in revision; the corrected provenance and limits are recorded in the author-declaration addendum. The earlier claim that Python/Matplotlib disclosure existed in the original submission is withdrawn.
