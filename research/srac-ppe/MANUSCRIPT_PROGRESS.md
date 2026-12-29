# Manuscript development and evidence checklist

**Current [CP-04](CHECKPOINT_CP-04_2026-12-29.md).** See the [provenance audit](stage01/2026-12-29/README.md) and [publication and competitor checks](stage01/2026-12-29/sources.md). The [registered protocol v1.0](stage03/v1.0/PROTOCOL.md) limits inference to one authorized site. The broader working title and earlier cross-site questions below are historical. Use the RQ1–RQ4 in the registration for the next draft. Title and prose reconciliation belongs to Stage 10.

**As-of:** 2026-12-29. This document is a public **outline/status**, not the full unpublished manuscript.

## Proposed title
*Trustworthy and Risk-Aware Vision Transformers for PPE Compliance Monitoring Under Domain Shift and Limited Data*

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


## 2026-12-29 — expanded competitor audit and reproducibility gate

- The targeted Related Work update now includes Akhazhanov et al. (2026, Buildings 16(17), 3536; DOI 10.3390/buildings16173536), Zhang (2026, TCSS-Net, Frontiers in Earth Science 14, 1878141; DOI 10.3389/feart.2026.1878141), Akhtamov et al. (2026, Scientific Reports 16, 30945; DOI 10.1038/s41598-026-66580-4), and Zhang et al. (2025, Automation in Construction 171, 105987; DOI 10.1016/j.autcon.2025.105987).
- These studies establish prior work on PPE probability calibration/ECE, multi-seed reproducibility, video-level splits, operational-condition stratification, anatomical worker-level risk decisions, visibility/degradation/epistemic uncertainty, manual review, pose-guided helmet matching, cross-dataset evaluation and temporal tracking. The manuscript must not claim these elements as novel in isolation.
- The candidate contribution remains restricted to the registered conditional FC/UC estimands and simultaneous finite-family exact-bound decision rule for required-helmet violations, with missed index workers and erroneous NOT_REQUIRED included in UC. This is a narrow, conditional hypothesis, not yet verified novelty or superiority.
- Expanded GitHub Actions quality gate now verifies Stage 03 v1.0 SHA256SUMS and executes Stage 03 statistical/protocol tests, Stage 01 provenance bridge tests and source-group independence regressions. Push run 52525081783 passed all steps on commit e77dfe795e435548cc9d3a8afc5f4c042d8b9fd8. The later PR-triggered run on the current branch was queued/in progress at last inspection.
- These tests validate registered mathematical/software fixtures only. They do not validate the detector's actual pixel-level output, numeric hosted class-ID mapping, person–PPE geometry, independent site data, worker ground truth or confirmatory FC/UC performance.
- The registered sampling design still needs an explicit inferential interpretation: Clopper–Pearson coverage is not automatically design-exact for a fixed finite site frame sampled without replacement. The superpopulation/exchangeability assumptions and acquisition-component independence must be justified before claiming risk certification.
- The manuscript's prior local DOCX v5/v4 title-page mismatch remains unresolved. Do not treat this public progress file as the full manuscript; do not freeze the title, abstract, results or conclusion before the actual working DOCX is reconciled and empirical gates are met.


### 2026-12-29 — finite-sample selective-risk methods boundary

- Added Dong, Hao & Shinnou (2026), *Fixed-Sequence Confidence-Interval Calibration for Finite-Sample Selective Risk Control*, Stats 9(5), 109, DOI 10.3390/stats9050109. It establishes that fixed-sequence selective threshold certification with one-sided Hoeffding/Clopper–Pearson bounds is already a general statistical method under iid calibration/deployment assumptions.
- The manuscript must not claim novelty for generic finite-sample selective-risk control, exact CP threshold screening, or no-feasible-threshold abstention. SRAC's remaining candidate distinction is its PPE-specific dual conditional FC/UC estimands, explicit missed/erroneous-exemption outcomes, and validated component/worker sampling and runtime-policy separation. This is not a new theorem and remains conditional on empirical validity.
- Added the inferential limitation: a finite one-site component frame sampled without replacement is not automatically an iid superpopulation sample. The calibration/test exchangeability and binomial assumptions must be justified, or claims must be qualified.
- Stage 02 remains a targeted publisher review, not a systematic Scopus/WoS search. Supplementary S1–S4 for Feng et al. and the final Sentry–Judge correction text remain open.


## 2026-12-29 — CIC comparator mapping and latest CI verification

- Verified Dong, Hao & Shinnou (2026) directly against the publisher record: Stats 9(5), 109, DOI 10.3390/stats9050109, published 2 October 2026. The publisher describes fixed-sequence certification of acceptance-conditioned risk using one-sided Hoeffding or exact Clopper–Pearson bounds under iid calibration and deployment samples.
- Mapped this method to the already registered Stage 03 B5 comparator. B5 is a prespecified fixed-sequence test of the joint FC/UC union null across the threshold grid; B4 remains the Bonferroni simultaneous two-risk procedure and B6 the FC-only expected-loss comparator. The fixed-sequence principle is established and is not an SRAC novelty claim. Stage 03 v1.0 remains unchanged.
- Verified the PR-triggered GitHub Actions run 52525578740 on branch head 6828fa3a67c21a0361be2ef94d4b5236f13c55c8: pinned dependency installation, Stage 03 SHA256SUMS, Stage 03 tests, Stage 01 bridge tests and source-group regression tests all completed SUCCESS.
- This closes the CI execution check for the current PR head only. It does not close detector integration, numeric class-ID mapping, worker association, target-site provenance/permissions, independent worker labels, calibration, locked test, matched baselines or field performance.
- Current research lifecycle remains CP-04 / PARTIAL; PR #21 remains draft and unmerged; no CP-05 and no submission-ready status.


## 2026-12-29 — Stage 02 database-search protocol prepared

- Added [STAGE02_DATABASE_SEARCH_PROTOCOL_2026-12-29.md](STAGE02_DATABASE_SEARCH_PROTOCOL_2026-12-29.md) with six Scopus query families and six Web of Science query families covering PPE vision/compliance, worker-level association, uncertainty/review, calibration/risk, domain shift, transferable selective-risk methods and author-publication identity.
- Specified inclusion/exclusion, two-reviewer screening/adjudication, extraction of risk denominators and sampling units, duplicate/correction handling, export hashes and PRISMA-style counts.
- The search plan includes 2027-assigned records only where the actual online-first date is on or before 29 December 2026. No authenticated database query has yet been executed; there are no record counts or PRISMA flow results. Stage 02 remains PARTIAL until Scopus/WoS exports and the remaining correction/supplement evidence are available.


## 2026-12-29 — author-publication metadata re-check

- Rechecked the eight listed 2025–2027 publication records against accessible IEEE Xplore, KFUPM, university-library, J-GLOBAL and proceedings-index records.
- P02 has an IEEE Xplore record and independent J-GLOBAL byline/page corroboration; P03 has full author order and publication metadata in the KFUPM institutional record; P06/P07 have IEEE Xplore records and J-GLOBAL byline corroboration.
- P01 remains dependent on a secondary proceedings index in this pass. P04/P05 have independent secondary library/index corroboration but still need the final IEEE PDFs for primary-source byline/pagination confirmation. P08 remains provisional: its publisher screenshot is not a substitute for independently retrieved DOI/Crossref/ScienceDirect metadata, online-first date and full author panel.
- The audit remains non-exhaustive until reconciled with ORCID, IEEE Author Profile and authenticated Scopus/WoS author records. Conference proceedings are not journal articles and receive no journal quartile designation.


## 2026-12-29 — second expanded competitor-screening pass

Added seven directly relevant 2026 studies to the literature screening log, claim-evidence matrix and Related Work draft: Wang (domain-adaptive Faster R-CNN for non-PPE identification); Liang et al. (gaze-guided task-specific PPE and ontology); Yi et al. (regulation-aligned scene graphs); Bouguessa et al. (CA4PPE context-aware fusion/reasoning); Yao et al. (multi-site safety-harness compliance); Wang et al. (YOLOv10 multi-category non-compliance); and Liao et al. (HWD2024 helmet dataset/edge inference).

The main scientific consequence is material: task-specific PPE rules, ontology reasoning, rule-aligned scene graphs, domain adaptation, worker–equipment relation analysis, multi-site PPE sensing and multi-category non-compliance detection are all established directions. The remaining candidate SRAC distinction is limited to the registered dual conditional FC/UC risk estimands and the validity of the acquisition-component sampling/inference. It is not a proven novelty claim. The new reference entries [19]–[25] are copy-ready bibliographic drafts; the manuscript must integrate and cite them in the main narrative before use.


## 2026-12-29 — novelty audit and P08 evidence reconciliation

- Added the seven-paper competitor review to NOVELTY_AUDIT.md and mapped the consequences for the claim boundary.
- The remaining candidate is only the dual conditional FC/UC estimand and acquisition-component sampling/inference; it is not a new statistical theorem or proven literature gap. Domain adaptation, task-aware rules, ontology reasoning, scene graphs, multi-site PPE field sensing, multi-category violations and helmet-wearing benchmarks are established prior art.
- Reconciled P08 against CP-04: the publisher proof names Ezzaldeen Nabil Ghaleb Obadi Al-Tayar as sole author, records acceptance on 23 December 2026, and the DOI redirects to the Elsevier PII; OpenAlex matches title/DOI at 2026. The exact online-first date and final Crossref/ScienceDirect metadata remain unresolved. The author reference draft now reflects this evidence without inferring an exact online date.


## 2026-12-29 — latest full branch CI

GitHub Actions run 52528049768 completed SUCCESS on branch head 38959fa8d03a61f5d9d3a2c07de04ef086e352f7. The eight workflow stages passed: pinned dependencies, Stage 03 SHA256SUMS, Stage 03 statistical/protocol tests, Stage 01 bridge tests and source-group regressions. This verifies the software/test suite and registered file digests on that branch head only. It does not establish model accuracy, real worker labels, risk calibration, site independence or field performance.


## 2026-12-29 — integrated Related Work synthesis

Added three manuscript-style synthesis paragraphs to the Related Work draft, integrating the new 2026 competitors into (i) context-aware and relation-aware PPE compliance, (ii) domain adaptation/detection robustness/edge deployment, and (iii) selective risk and the remaining dual conditional FC/UC question. The text explicitly avoids novelty claims for scene graphs, task-aware PPE rules, domain adaptation, multi-site sensing, multi-category detection, edge deployment and fixed-sequence risk control. It preserves the distinction between the candidate PPE-specific estimand and a new statistical theorem.


## 2026-12-29 — CI after Related Work integration

GitHub Actions run 52528523701 completed SUCCESS on commit 68936f80d8c312e15c030d8c15326dafbd1900bf. All eight workflow stages passed, including the Stage 03 digest check and Stage 03, Stage 01 and source-group tests. This run verifies the software suite and repository integrity checks, not the scientific validity or performance of the new literature synthesis.
