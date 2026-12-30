# Manuscript development and evidence checklist

**Current controlling audit [CP-05](AUDIT_CP-05_2026-12-30.md), with the subsequent private Drive synchronization recorded in [DRIVE_SYNC_ADDENDUM_2026-12-30.md](DRIVE_SYNC_ADDENDUM_2026-12-30.md).** See the [provenance audit](stage01/2026-12-29/README.md) and [publication and competitor checks](stage01/2026-12-29/sources.md). The [registered protocol v1.0](stage03/v1.0/PROTOCOL.md) limits inference to one authorized site. The earlier broad title and cross-site questions are historical; use the registered RQ1–RQ4. Stage 10 remains partial.

**As-of:** 2026-12-29. This document is a public **outline/status**, not the full unpublished manuscript.

## Current working title (provisional; registered single-site scope)
*Worker-Level Risk Calibration for Selective Safety-Helmet Decisions with a Frozen RF-DETR Small Detector: A Single-Site Evaluation Protocol*

**Historical title:** *Trustworthy and Risk-Aware Vision Transformers for PPE Compliance Monitoring Under Domain Shift and Limited Data*. This wording is not the active manuscript title because the registered design uses one frozen RF-DETR Small detector and one authorized site.

## Structured manuscript progress

| Manuscript element | Current status | Acceptance condition before submission |
|---|---|---|
| Title, motivation, abstract | Proposed / draft | Rewrite abstract once actual empirical estimates exist |
| Introduction and contribution hypotheses | Drafted | Verify narrow novelty claims against closest papers |
| Critical related work | Preliminary | Complete citation/source/DOI checks and journal quartile evidence by year/category |
| Formal problem: CLEAR/ALERT/REVIEW, FC/UC | Drafted | Validate label ontology, risk definitions, and independence assumptions |
| Frozen RF-DETR pipeline and score mapping | Hosted 17-class inference exercised on 48 public cross-dataset images; worker association remains a geometry-only diagnostic | Independent worker-level matching, duplicate handling, training-source overlap audit, and calibrated worker score |
| Visibility/shift-aware evidence gate | Proposed | Independent gate validation and ablations |
| Scarce-target-label calibration | Prototype, unit-tested | Real calibration, fixed thresholds, proper confidence correction |
| Data provenance and split design | Partial audit | Independent site/acquisition grouping, leakage and permission review |
| Baseline comparisons | Planned | Fair matched-review and matched-site experiments |
| Results | Exploratory image-level probe only (22/24 positive-stratum hits; 1/24 comparison-stratum label discordance at base cutoff) | Independent worker-level FC/UC risk, representative accepted-CLEAR risk, target-site calibration/test, and matched baselines |
| Discussion and limitations | Interpretive draft | Rewrite from actual results and failure cases |
| Conclusion | Prospective draft | No empirical superiority claims before results |
| Reproducibility / declarations | Partial | Code, exact model/dataset versions, checkpoints, ethics and permissions |

## Earlier research questions, superseded at CP-03
- RQ1: What happens to detection, decision calibration, and false-clearance risk under cross-dataset and independently verified cross-site shift?
- RQ2: At matched human-review budgets, does the proposed selective policy reduce false clearance compared with strong baselines?
- RQ3: What target-site violation-label budget supports prespecified risk thresholds, and when is the statistically justified action to abstain?
- RQ4: Which components contribute under occlusion, low image quality, and rare violation classes?

## Important scope distinction
The existing Roboflow RF-DETR Small model has **17 original categories**. The checked Y-PPE-h9 archive has **nine harmonized categories** from a separate previous experimental track. The two are not equivalent to one newly trained nine-class RF-DETR system.

## Subsequent methods change to incorporate into the manuscript
- The formal **UC risk** definition is expanded to include an erroneous **NOT_REQUIRED** routing of a true required-helmet violation, alongside CLEAR and UNDETECTED. This prevents false comfort from wrong site-policy assumptions.
- A versioned [research patch](software/patches/0002-separate-runtime-policy-and-ground-truth.patch) separates runtime site/task policy from independent GT labels and achieved **24/24 local tests** after patch 0001.
- A local working DOCX named `SRAC_PPE_Research_Manuscript_Working_v5_2026-11-10.docx` has been inspected. Its document metadata says v5, but its visible title page says Manuscript v4.0; its title-page status still mentions six smoke tests while Section 6.1 documents a 48-image probe. Reconcile these labels before freezing a revision. The full unpublished DOCX remains outside the public repository.

## Dataset scene overlap and protocol status update
- Follow-up pHash+manual review confirmed related train/test and train/validation images in the separately packaged nine-class ZIP, so the independence gate is **OPEN**. Quarantine is documented; full source-family re-freezing is still pending.
- [Split integrity gate](tools/group_independence_gate.py) and eight local synthetic tests have been added; no final field-site empirical tests have been completed.
- Local corrected risk integration package passes 19/19 tests; the [public patch](software/patches/0001-fix-coverage-denominator.patch) is documented but not merged into the archived original ZIP.

## 2026-10-29 methodological audit
- Strong 2026 overlaps established in [novelty audit](NOVELTY_AUDIT.md). Revise related-work comparison before empirical claims.
- Exact sample feasibility and a strict matched-review baseline protocol drafted in [experiment protocol](EXPERIMENT_PROTOCOL.md); neither constitutes an empirical result.
- [Data archive audit](DATA_AUDIT_2026-10-29.md) and [coverage metric bug reproduction](CODE_AUDIT_2026-10-29.md) added; the **v3 manuscript DOCX itself has not been revised by this GitHub-only update**.
- Before results are entered, patch the canonical risk evaluation code and freeze a context-adjudicated independent worker-level dataset.

## 2026-11-15 exploratory evidence and manuscript status

- Completed 48 hosted RF-DETR inferences on the public Construction-PPE test partition using the frozen 17-class model at confidence 0.25 / overlap 0.50. The sample was stratified by image-level labels (24 `Person + no_helmet`; 24 deterministic controls sampled from 103 `Person + helmet` images without `no_helmet`).
- Image-level `No Hard Hat` presence: 22/24 positive-stratum images at 0.25 (91.7%; nominal exact 95% CI 73.0–99.0%); 1/24 comparison images (4.2%; nominal exact CI 0.1–21.1%). The latter is label discordance, not a validated false-positive rate.
- Post-hoc filtering of the original 0.25 boxes: 20/24 positive images at 0.50 and 15/24 at 0.75; comparison stratum 1/24 at both. These values are descriptive only.
- Machine-assisted review suggested two positive examples were non-construction scenes and the discordant control may omit a bareheaded second person. No expert human adjudication was performed.
- Three crowded images: 10 predicted head-equipment boxes; 9 uniquely contained by one predicted-person box, 1 ambiguous, 0 unmatched under a top-40% geometry heuristic. Not a validated worker-association score.
- Cross-dataset only; no proof of independent construction sites or no training-source overlap. No worker-level PPE-required ground truth, calibration, FC/UC risk result, representative R_AC estimate, or matched baseline comparison exists.
- Public-safe detail: [15 November progress report](PROGRESS_UPDATE_2026-11-15.md) and [aggregate summary CSV](EXTERNAL_IMAGE_LEVEL_PROBE_SUMMARY_2026-11-15.csv).
- The local working manuscript is not uploaded to the public repository. Its filename/metadata/title-page version mismatch must be reconciled before freezing.

The public manuscript state is: **methods substantially drafted; exploratory image-level feasibility evidence recorded; worker-level risk-control evidence pending**. Full draft, confidential materials and unpublished detailed wording are intentionally omitted from this public repository.


## 2026-12-28 author-publication audit and related-work boundary
- Added the initial [author publication audit](AUTHOR_PUBLICATION_AUDIT_2026-12-28.md), [publication register](AUTHOR_PUBLICATION_REGISTER_2026-12-28.csv), and [author-overlap matrix](AUTHOR_OVERLAP_MATRIX_2026-12-28.md).
- Core author self-citations should be limited to the directly relevant RF-DETR decision system, X-RF-DETR, YOLOv11m-vs-RF-DETR comparison, BIM-integrated explainable PPE work, and the ScienceDirect cross-domain YOLO11m paper. Cite adjacent BIM/digital-twin/risk works only where a specific contextual claim requires them.
- The new cross-domain article's ScienceDirect screenshot shows DOI 10.1016/j.rineng.2026.114954, *Results in Engineering*, Volume 33, Article 114954, issue date March 2027. The full author panel and online-first date, and independent DOI/Crossref metadata, remain to be verified; treat the reference as provisional until then.
- Explicitly exclude claims of novelty for PPE detection with RF-DETR, detector–XAI integration, YOLOv11m/RF-DETR comparison on Y-PPE, BIM-XAI PPE integration, multi-seed PPE evaluation and cross-domain PPE evaluation. SRAC-PPE must demonstrate a distinct worker-level risk-calibration contribution.
- Do not infer journal quartile from venue name. Conference papers are not Q-ranked journals; Results in Engineering quartile requires year/category-specific Scopus/SJR/JCR verification.
- Bibliographic audit does not close data, annotation, calibration, independent-test or baseline gates. The manuscript remains not submission-ready.


## 2026-12-28 — critical Related Work and Research Gap revision

- Completed a targeted publisher-led literature update through 28 December 2026 and created [RELATED_WORK_AND_RESEARCH_GAP_v1.0_2026-12-28.md](RELATED_WORK_AND_RESEARCH_GAP_v1.0_2026-12-28.md), a manuscript-ready English draft plus a qualified research-gap statement.
- Created [CLAIM_EVIDENCE_MATRIX_v1.0_2026-12-28.csv](CLAIM_EVIDENCE_MATRIX_v1.0_2026-12-28.csv) to map each proposed claim to closest prior evidence, prohibited wording, required experiments, and current status.
- The most consequential new competitors are Vaghani (2026) Sentry–Judge and Zhang (2026) TCSS-Net. They already cover worker-level PPE decisions, uncertainty/review, and related contextual/visibility reasoning. Akhazhanov et al. (2026) cover video-group splits, repeated runs, temperature scaling, and operational-stratum analysis; Seong et al. (2026) and Wang et al. (2026) cover cross-site construction/PPE detection.
- The revised gap is restricted to PPE-specific finite-sample certification and feasibility analysis of conditional false-clearance and uncontained-violation risks, explicitly including missed workers and erroneous NOT_REQUIRED decisions, with runtime-policy/ground-truth separation and independent target-domain violation sampling. This is an application/evaluation hypothesis, not a new general-purpose risk-control theorem.
- Added an explicit statistical warning: Clopper–Pearson/Bonferroni bounds require the stated independent-unit model and target calibration/test exchangeability. They do not automatically guarantee risk under arbitrary unseen-site or calibration-to-test shift. Weighted LTT/risk control is an established comparator, not a novelty claim.
- Current evidence remains insufficient: 14 no_helmet object annotations in 12 Y-PPE test images are not adjudicated worker-level violations; the 48-image external probe is image-level only. No new SRAC-PPE worker-level risk results were generated.
- Vaghani's original Frontiers page now links to a correction notice (DOI 10.3389/fbuil.2026.2099389; accepted 18 December 2026). The accessible correction page did not expose the corrected text; recheck the final corrected version before citing exact metrics.
- Related Work is a targeted literature synthesis, not a systematic review. SRAC-PPE remains NOT submission-ready; independent target data, worker-level ground truth, source overlap, risk calibration, final test, and matched baselines remain OPEN.

 
## 2026-12-28 — checkpoint CP-02 and gated submission roadmap
- Current state frozen in [CHECKPOINT_CP-02_2026-12-28.md](CHECKPOINT_CP-02_2026-12-28.md).
- The execution sequence and stage exit criteria are defined in [ROADMAP_MASTER_2026-12-28.md](ROADMAP_MASTER_2026-12-28.md), Stages 00–13.
- [GitHub tracking issue #20](https://github.com/EZZALDEEN049/Y-PPE-Detection-RFDETR/issues/20) is the central issue tracker.
- Stage 03 is the next active stage: freeze research questions, risk estimands, independent sampling unit, target-population/shift assumptions, threshold grid, multiplicity and preregistered analysis plan.
- No manuscript readiness status has been upgraded. Independent target data, worker-level ground truth, risk calibration, baselines and final test remain open.


## 2026-12-28 — Stage 03 design freeze

Methods are specified in [9bb8a2e70eb6eb30fe4b0cc4659cece25971807d](https://github.com/EZZALDEEN049/Y-PPE-Detection-RFDETR/commit/9bb8a2e70eb6eb30fe4b0cc4659cece25971807d). Report FC and UC among confirmed index violations. Estimate AC only from representative, fully resolved cleared index workers. Separate the 400-positive calibration analysis from the locked 300-positive test. The primary matched comparator is selective review. The registration contains no new field measurements. Keep Results, Abstract and Conclusion open. Do not infer cross-site robustness, deployment safety or comparative superiority from this checkpoint.

## 2026-12-29 — CP-04 scope for the next manuscript revision

- **Methods and data.** Describe the original 17-label detector separately from the harmonized archive. Disclose one exact historical train–test overlap and exclude the old evaluation from the independent study. Treat unreviewed near matches as candidates. Report no estimate of performance inflation.
- **Prior work.** Use the [publication and competitor checks](stage01/2026-12-29/sources.md). Eight title–DOI matches support identity, with remaining checks on full metadata. The original Sentry–Judge notice needs a correction comparison. Avoid priority claims for selective verification and worker-level uncertainty.
- **Software and Results.** The [decision module](stage01/2026-12-29/policy_bridge.py) was exercised on synthetic input. Keep its test counts in the reproducibility record. Historical panel values and fixture outputs cannot populate outcome tables. There is no field result for either risk, matched review, superiority or deployment.


## 2026-12-30 — Stage 04 preparation

- Confirmed the repository already contains the registered Stage 03 protocol v1.0 (CP-03); its design is not being repeated or silently modified.
- Added the Stage 04 site access/ethics/provenance/feasibility checklist and a blank privacy-aware intake schema.
- Stage 04 remains blocked. No verified permissioned site, institutional ethics determination, complete capture frame, training-source overlap clearance or feasibility report is available.
- No new inference, worker-level annotation, score fitting, calibration, final-test evaluation or empirical SRAC-PPE result was produced.
- Next dependency: researcher/site custodian must establish a candidate authorized site and controlled access to original source/session metadata and task/zone helmet rules. Do not place raw worker footage or restricted documents in public GitHub.

## 2026-12-30 — model provenance cross-check

A live metadata read of the connected Roboflow project confirmed the registered version-2 RF-DETR Small model remains available and its training status is finished. Current project versions 3 and 4 exist but were not substituted into the registered protocol. The 17 class names include the three operational names required by the protocol; numeric class IDs and exact prediction-response mapping remain unverified. Platform metrics are historical model metadata, not new SRAC-PPE results. No training, inference, weight download or project mutation occurred. Details: [ROBOFLOW_LIVE_PROVENANCE_CROSSCHECK.md](stage01/2026-12-30/ROBOFLOW_LIVE_PROVENANCE_CROSSCHECK.md).


## 2026-12-30 — CP-05 manuscript source reconciliation

A cross-repository audit confirmed that this public GitHub folder contains a manuscript outline/status record, not the full unpublished SRAC-PPE manuscript. The connected Drive search did not identify a canonical SRAC-PPE manuscript. It did identify SEER-PPE manuscript/protocol files; those belong to a separate study focused on XAI fidelity and measured energy and are explicitly excluded from SRAC-PPE. No Drive file was edited. A canonical SRAC-PPE source document must be identified before the manuscript can be reconciled or frozen.

The current working title's phrase “Under Domain Shift” is broader than the registered single-site v1.0 protocol. Stage 10 must narrow title/claims to the one-site population or use a prospective, separately registered multi-site design. Results, abstract and conclusion remain open pending real worker-level calibration/test results.


## 2026-12-30 — Expanded Google Drive cross-track match

A second search across both connected Google Drive accounts, including document-content and folder searches, found **no canonical SRAC-PPE/Trustworthy manuscript or folder**. The SRAC GitHub directory contains this progress outline but no full `MANUSCRIPT_MASTER`, DOCX or PDF.

Do not conflate the following separate tracks:
1. **SRAC-PPE (current project):** one-site risk-calibration protocol v1.0, FC/UC estimands and the CP-05 gated roadmap; no synchronized full manuscript in Drive.
2. **SEER-PPE:** Drive `SEER_PPE_Manuscript_Master_CURRENT.docx` is v0.6 (10 November); GitHub `research/seer-ppe/MANUSCRIPT_MASTER.md` is v0.27 (22 November), while the latest listed Word export is v0.26. This is a separate explainability/routing/energy study with unresolved worker-safety and energy endpoints, not SRAC.
3. **G06 / RINENG-D-26-23702:** YOLO11m bidirectional cross-domain manuscript across two nine-class datasets; its Stage 14 Drive QA assessment explicitly says HOLD and not approved for Editorial Manager upload. It is not SRAC.
4. **SAFE-RC:** separate perspective/architecture manuscript, not the SRAC empirical protocol.

No Drive file was edited, renamed or moved. The full file inventory and evidence are recorded in [CP-05 Section 9](AUDIT_CP-05_2026-12-30.md#9-expanded-google-drive-inventory-and-cross-track-version-matching--30-december-2026). The canonical SRAC manuscript must be explicitly identified or created in a later controlled synchronization step; never copy SEER, G06 or SAFE-RC content into it by filename similarity.


## 2026-12-30 — Private Drive master created and synchronized

Following the CP-05 Drive audit, a private Google Drive workspace was created in the authorized university account. A new editable manuscript master, **SRAC-PPE_Main_Manuscript_v0.1_2026-12-30**, was integrated from the current protocol, related-work/research-gap draft, project status and provenance records. A private Drive–GitHub synchronization register records the exact source blob SHAs and the private destination metadata. The private Drive URL and file IDs are deliberately not published in this public repository.

This is a new integrated protocol-stage derivative, not a recovered or byte-identical copy of the historical local v3 DOCX. The Results section is intentionally unpopulated; no worker-level FC/UC, AC, independent-test or matched-baseline result is claimed. The new working title narrows the study to one frozen RF-DETR Small detector and one site. This file-creation and synchronization event does not close Stage 10 or any empirical gate. See [the public-safe synchronization addendum](DRIVE_SYNC_ADDENDUM_2026-12-30.md). Project remains **NOT SUBMISSION-READY**.


## 2026-12-31 — CP-06 data-acquisition and workspace audit

The Alternative C image/object-level track remains separate from the frozen worker-level Stage 03 v1.0 protocol. A non-destructive Roboflow workspace audit found 11,461 searchable Sources across six projects and metadata-level duplicate candidates among ALTAYYAR copies. The full inventory and limits are recorded in [the workspace capacity audit](stage04/WORKSPACE_CAPACITY_AUDIT_2026-12-31.md).

No candidate external archive has been imported or downloaded. Construction Site Safety v30 and APD v2 exports are ready, but the connected workspace refuses the import because of its 10,000-image hard limit. The two ALTAYYAR copies have matching filename–dimension signature sets but distinct Source IDs; exact image-byte/perceptual equivalence remains unverified, so no cleanup is authorized or performed.

No new model inference, calibration, selective-prediction experiment or empirical result was generated. Results, Abstract and Conclusion remain unpopulated. The manuscript remains **NOT SUBMISSION-READY**.
