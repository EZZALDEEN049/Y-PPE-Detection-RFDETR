# Stage 14 v07 — reviewer-comment-to-evidence crosswalk

**Date:** 15 December 2026  
**Manuscript:** RINENG-D-26-23702  
**Decision source:** Editor email “Your Submission”, received 30 November 2026 at 04:51 UTC.  
**Audited working package:** G06 v07, G07 v07, Supplementary Methods v07 in the Stage 14 Drive checkpoint folder.  
**Status:** Evidence crosswalk; not an author-approved final release and not authorization to resubmit.

## 1. Scope and audit rule

The original editor decision email contains five numbered Reviewer 1 comments (R1.1–R1.5) and eight numbered Reviewer 2 comments (R2.1–R2.8): **13 formal reviewer items**. No R2.9 or Reviewer 3 item appears in the inspected decision email.

The audit compared the original decision email with:
- G06 v07 editable DOCX and PDF;
- G06 v07 line-numbered PDF;
- G07 v07 editable DOCX and PDF;
- Supplementary Methods v07 editable DOCX and PDF;
- the Stage 14 Drive checkpoint index and SHA-256 manifest;
- the Stage 12E independent audits and relevant archived evidence.

Status meanings:
- **Addressed within available evidence:** the requested response/action is incorporated and its limits are explicit; this does not mean all scientific limitations have disappeared.
- **Partially addressed:** additional analyses or clarification exist, but a substantive requested experiment, causal identification, or support limitation remains.
- **Experimentally unfulfilled:** the requested comparative experiment has not been completed.

## 2. Reviewer 1

| Item | Disposition | What is present in G06/G07/Supplement | What remains or limits the claim |
|---|---|---|---|
| **R1.1 — Research gap and scientific contribution** | **Addressed** | The contribution is reframed as a bounded reliability evaluation: bidirectional in-domain/cross-domain mAP50:95 gaps, three fixed seeds per source, separation of low in-domain negative-state recall from transfer loss, three-seed consensus misses, and checkpoint/source-dependence sensitivity. | No new detector or domain-adaptation method is claimed. Findings remain specific to YOLO11m and the two filtered datasets. |
| **R1.2 — Dataset harmonization, annotation consistency, filtering** | **Addressed within available evidence; limitations explicit** | Nine-class ontology and exclusions; 108-panel historical semantic audit; author-attested single-curator visual review and iterative correction; structural audit of 3,094 images and 18,985 retained objects; 486-image revision packet; 325/416 selected image–class memberships assessed; 180/180 planned image-level completeness screen; unequal filtering quantified. The author confirmed that visual inspection and annotation judgments were personally performed; ChatGPT assistance for this image-review workflow was selection, sorting, and grouping only. | Contextual equivalence remains partial; no independent second-rater agreement; 91 memberships were not assessed in the 325/416 table; one duplicate-image boots-box geometry discrepancy remains disclosed; original row-level exclusion manifests remain unrecovered; source/scene independence is not established. These limits are stated rather than presented as resolved. |
| **R1.3 — Recent PPE literature and two suggested studies** | **Addressed with source limitation** | Both suggested studies are included as References [30]–[31] and critically discussed in §1.1 in relation to camera viewpoint, architecture/backbones, class coverage, external-benchmark design, and limits of cross-study comparison. The manuscript does not equate “non-shoes” with dataset-defined `no_boots`. | The available source for reference [30] was the publisher abstract and metadata, not its full text; G07 explicitly discloses this. |
| **R1.4 — Safety-critical false negatives and possible mechanisms** | **Partially addressed** | Class-specific precision/recall/FNR/F1/FPPI, pooled micro/macro metrics, archived confidence diagnostics, focused `no_boots` geometry diagnostics, 640-vs-960 inference-resolution sensitivity, and finite-cohort source-mask FNR bounds are reported. Low in-domain recall is separated from additional transfer loss. | No controlled training/data/annotation/visibility intervention or causal error decomposition was completed. Support and scale are plausible correlates, not established causes. The confidence diagnostic filters archived AP-match flags and is not a replacement for primary raw-box rematching. |
| **R1.5 — Boundary-aware uncertainty for sparse/clustered outcomes** | **Addressed within stated conditional estimands** | Degenerate all-miss object-level bootstrap intervals are marked non-informative. A distinct complete-image consensus-failure endpoint uses exact Clopper–Pearson intervals/envelopes; `no_boots` examples are 5/5 and 15/15 positive images. The separate 2,000-replicate image-level mAP50:95 bootstrap is supported by archived outputs. | Intervals are conditional on fixed models and observed images. Image-level exact intervals assume independent/exchangeable positive images and do not resolve site/scene dependence or architecture uncertainty. The image-level endpoint is not an object-level FNR interval. |

## 3. Reviewer 2

| Item | Disposition | What is present in G06/G07/Supplement | What remains or limits the claim |
|---|---|---|---|
| **R2.1 — Innovation and analytical contribution** | **Addressed** | The Introduction defines the analytical contribution as separating aggregate bidirectional transfer gaps from low in-domain safety-class recall, with seed persistence and checkpoint/source sensitivity. The manuscript explicitly avoids claiming a new detector or adaptation algorithm. | It is an evaluation-oriented empirical design under the stated YOLO11m protocol, not a universal framework validated across architectures. |
| **R2.2 — Additional detector architecture** | **Experimentally unfulfilled** | G06 §§2.1/4.1 and G07 state that only YOLO11m was completed for the held-out comparison; architecture-independent degradation is not established. | A partial RF-DETR S17 resume attempt exists, but it is not a completed comparison: pre-resume metadata records checkpoint epoch 48/global step 3822; current metrics extend to epoch index 53 with validation through 52; saved/current PyTorch versions differ (2.11.0+cu130 vs 2.14.1+cu130); no final `last_ema.pth`, post-run manifest, completed 100-epoch run, or held-out RF-DETR evaluation was found. Five other RF-DETR seeds were pending in the last accessible Stage5 orchestrator snapshot. R2.2 remains unfulfilled. |
| **R2.3 — Dataset category mapping and labeling consistency** | **Addressed within available evidence; limitations explicit** | The response maps the ontology, semantic review, single-curator human review, structural audit, image-level completeness screen, image–class screening, and filtering effects to the manuscript and supplement. | Full contextual/policy equivalence, independent inter-rater reliability, and a dataset-wide annotation-error rate are not established. The response does not claim otherwise. |
| **R2.4 — Small test samples and sparse class support** | **Partially addressed** | Class-positive image denominators are reported alongside object counts; a separate image-level endpoint and exact interval envelopes are added. | No new independent test sites or images were added. `no_boots` support remains sparse (five Construction-PPE-positive images and 15 Y-PPE-positive images); scene/site dependence remains unmeasured. |
| **R2.5 — Targeted experiments to identify performance-drop factors** | **Partially addressed** | Focused geometry, archived confidence-threshold diagnostics, 640-vs-960 fixed-checkpoint inference-resolution sensitivity, and finite-cohort source-mask bounds are added. | No controlled training/data intervention, matched sampling, reweighting/oversampling, annotation intervention, or standard-augmentation control was completed. The 640-vs-960 comparison is inference-only and does not isolate causal training/data effects. |
| **R2.6 — Near-zero recall and learning-failure interpretation** | **Partially addressed** | Low in-domain recall is separated from additional transfer loss; `best.pt` sensitivity and confidence/geometry/resolution diagnostics are reported. Persistent cross-domain `no_boots` misses are documented across the three fixed seeds. | No direct feature/embedding probe, representation analysis, controlled training intervention, or independent visibility/occlusion experiment was completed. Low recall alone is not treated as proof of absent feature learning. |
| **R2.7 — Safety-oriented evaluation metrics** | **Addressed at object-detection evaluation level** | Class-specific and pooled precision, recall, FNR, F1, and FPPI are reported at the frozen operating point; main-text Table 9 and Supplementary Table S6 provide pooled counts and denominators; three-seed consensus misses are included. | FPPI is not an operational alert rate. Worker-level compliance, operational false-alarm burden, alert latency, incident reduction, and prospective field performance were not measured and are not claimed. |
| **R2.8 — Standard training controls and last.pt vs best.pt** | **Partially addressed** | Six YOLO11m run configurations/logs and 100-epoch completion were checked; `best.pt` sensitivity covers all 12 held-out cells and aggregate cross-domain gaps remain positive. G06 explains `last.pt` as the common final-epoch endpoint. | No standard-augmentation control run was completed. The historical contemporaneous reason for choosing `last.pt` was not preserved; the current explanation is methodological, not a recovered historical rationale. |

## 4. Consolidated reviewer disposition

| Disposition | Items | Count |
|---|---|---:|
| Addressed within available evidence and explicit limits | R1.1, R1.2, R1.3, R1.5, R2.1, R2.3, R2.7 | **7** |
| Partially addressed | R1.4, R2.4, R2.5, R2.6, R2.8 | **5** |
| Experimentally unfulfilled | R2.2 | **1** |
| **Total** | R1.1–R1.5 and R2.1–R2.8 | **13** |

These counts are a disposition of the 13 reviewer items, not a percentage. “Addressed within available evidence” does not mean that contextual equivalence, source independence, site-level generalization, or operational safety validation has been established. The project’s administrative 90% readiness label must not be interpreted as 90% reviewer closure.

## 5. Cross-artifact and provenance issues found during this audit

### 5.1 G07 line-number synchronization

The actual Drive G06 v07 line-numbered PDF ends at line **800**. The Drive G07 v07 PDF explicitly says that its references use lines 1–800 and its anchors match that numbering (for example, References [30]–[31] at lines 796–800). The GitHub Markdown file `STAGE14_G07_POINT_BY_POINT_RESPONSE_V07_2026-12-15.md` instead says lines 1–810 and has different anchors (for example, References [30]–[31] at lines 806–810). That Markdown file is not synchronized with the Drive v07 package and must be reconciled before final release. Do not use its current line references for submission.

### 5.2 Drive package upload status

The Stage 14 Drive checkpoint folder contains the seven G06/G07/Supplementary v07 DOCX/PDF artifacts and twelve figure-source files. The checkpoint index and SHA-256 manifest state that the 19 document/figure artifacts were uploaded and that Drive metadata hashes matched the local package. This supersedes the older QA statement that these files still required Stage 14 Drive upload/readback. No live Editorial Manager upload or final file-list approval has been verified.

### 5.3 AI disclosure provenance

The original submitted G06 DOCX/PDF contain no ChatGPT/generative-AI declaration. The G06 v07 AI declaration is newly added during revision, not inherited. The author's confirmation that visual inspection and annotation judgments were personally performed, while ChatGPT assisted with selecting/sorting/grouping image-review materials, is retained. The current G06 v07 declaration also lists literature organization/synthesis, manuscript organization/drafting, language editing, and consistency checking. The historical model/version was not retained. The current statement does not explicitly list Python code, quantitative analysis, plotting, or figure generation; add those activities only if verified as actual use in this study. The earlier claim that such a disclosure existed in the original submitted manuscript was incorrect and is superseded by the corrected author-declaration addendum.

### 5.4 R2.2 audit correction

The previous R2.2 audit reported a maximum logged epoch index of 49. Fresh Drive readback shows a partial resume attempt through epoch index 53 (validation rows through 52). The run remains incomplete and is not a completed second-architecture evaluation. The detailed correction is appended to `STAGE12E_R2.2_INDEPENDENT_AUDIT_2026-12-14.md`.

## 6. Separate submission gates — not reviewer-comment closure

These remain separate from the 13 reviewer dispositions:
- author approval of the exact G06 v07, G07 v07, and Supplementary Methods v07 artifacts;
- documentary confirmation of ethics/consent and source-image redistribution rights;
- current journal-specific Guide for Authors and live Editorial Manager item-type/file-list verification;
- final package/manifest synchronization, final release/tag, and author-controlled resubmission.

The editor's decision email sets **20 December 2026** as the revision deadline. No Editorial Manager revision upload or resubmission is recorded in this audit.

**Decision:** The reviewer response is substantially developed, but it is not a 100%-closed revision. R2.2 remains experimentally unfulfilled; five items remain partial; and the G07 Markdown/Drive anchor mismatch must be resolved before a final synchronized release.
