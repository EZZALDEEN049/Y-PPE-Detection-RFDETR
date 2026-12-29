# SRAC-PPE cumulative execution register — 29 December 2026

**Purpose:** operational control record for completing the manuscript without repeating previously accepted work.  
**Baseline:** CP-04; registered Stage 03 protocol v1.0 remains immutable.  
**Current state:** IN PROGRESS — NOT SUBMISSION READY.

## 1. Mandatory no-repeat execution rule

Treat a prior task as closed for reuse only when its artifact, scope, date/version, and exit evidence are recorded. Do not repeat it merely to create a new activity record. Reopen only the specific subtask if:
- the underlying artifact/version changes;
- an inconsistency or failed check is found;
- the original evidence did not meet the stated exit criterion;
- a new journal or reviewer requirement requires additional evidence.

A task with partial evidence is continued from its first unmet criterion. A planned or blocked task is not described as completed. Synthetic tests, exploratory probes, metadata reads and draft prose cannot substitute for empirical target-site evidence.

## 2. Accepted evidence to reuse without repeating

| Work item | Accepted evidence | Scope boundary |
|---|---|---|
| Governance and repository tracking | CP-02/03/04, roadmap Stages 00–13, Issue #20 | Ongoing version maintenance; do not recreate roadmap. |
| Protocol design | Stage 03 v1.0 and registration commit `9bb8a2e70eb6eb30fe4b0cc4659cece25971807d` | Verified for design registration only; not site permission or field results. |
| Historical RF v2 split audit | CP-04 and `stage01/2026-12-29/result.json` | One exact train–test pair identified; historical corpus and derivatives excluded. No new-site overlap inference. |
| Prior exploratory inference | 48-image probe record, 22/24 positive-stratum image hits and 1/24 comparison-stratum discordance | Image-level, exploratory, non-adjudicated; never present as worker-level accuracy or risk. |
| Research decision bridge | `stage01/2026-12-29/policy_bridge.py` and its synthetic tests | Normalized proposal/policy decision logic only; no end-to-end detector/worker association validation. |
| Roboflow v2 model identity | Model/version `altayyar-0oflt-lafos-qqauz/2`; completed RF-DETR Small training `CznUs9fXTpbyRFbcRZDR/2/training/0` | Model ID corroborated; weights digest, numeric class map and exact inference response still open. |
| Literature screening | `LITERATURE_SCREENING_LOG_2026-12-28.md`, `RELATED_WORK_AND_RESEARCH_GAP_v1.0_2026-12-28.md`, competitor addendum | Targeted screening, not systematic Scopus/WoS review. |
| Sentry–Judge correction | Publisher correction DOI `10.3389/fbuil.2026.2099389` exists and is linked to original DOI `10.3389/fbuil.2026.1976288` | The correction page states final formatted version will be published soon; substantive change text not yet verified. |

## 3. Live stage ledger and next unmet criteria

| Stage | State | Continue from |
|---|---|---|
| 00 Governance | VERIFIED / ongoing | Maintain immutable evidence, privacy and checkpoint rules. |
| 01 Provenance | PARTIAL | Numeric class mapping; model/inference artifact provenance; complete author census and P08 metadata; future site source overlap; canonical software package integration. |
| 02 Related Work | DRAFT / PARTIAL | Targeted publisher review includes 2025–2026 competitors and CIC; B5/CIC relation documented. Reproducible Scopus/WoS query and screening protocol is now committed. Still obtain authenticated database exports, final Sentry–Judge correction text and Feng S1–S4 supplement; complete screening before freezing novelty. |
| 03 Protocol | VERIFIED for registered design | Keep v1.0 unchanged; prospective amendment only if justified before confirmatory test access. |
| 04 Independent target data | BLOCKED | Permissioned site, ethics determination/exemption, target frame, source inventory, overlap screen, independent component map and quota feasibility. |
| 05 Worker ground truth | BLOCKED | Complete worker inventory; blinded independent annotation; task/zone PPE mandate evidence; wearing/visibility/association labels; adjudication and missed-worker accounting. |
| 06 Integrated pipeline | PARTIAL | Migrate reviewed patches into a versioned copy of the actual intended package; validate detector parsing, numeric classes, image transforms, pixel geometry, person–PPE matching, policy/GT separation and failure routes. |
| 07 Calibration and baselines | NOT STARTED / BLOCKED | Implement/freeze baselines and matched-review policies on permitted development data; fit score only after F partition exists. |
| 08 Confirmatory evaluation | BLOCKED | Run once on sealed T after gates 01, 02, 04, 05, 06 and 07. |
| 09 Statistical analysis | NOT STARTED | Execute preregistered analysis, assumptions, confidence bounds, robustness, ablations and failure taxonomy. |
| 10 Manuscript integration | PARTIAL / DRAFT | Reconcile working manuscript version; write methods/results only from frozen evidence; remove unsupported claims and empty placeholders. |
| 11 Independent review | NOT STARTED | Independent scientific/statistical review and table/figure reproduction. |
| 12 Journal compliance | NOT STARTED | Select journal; verify current aims, article type, formatting, ethics, declarations and quartile/year/category evidence. |
| 13 Submission gate | NOT READY | Final source-to-claim audit, complete files, similarity/integrity checks, cover letter and submission checklist. |

## 4. Ordered execution policy

1. Continue Stage 01/06 from the existing records; do not rerun the historical split audit or the 48-image probe.
2. Authenticate model response mapping and inference settings; preserve unavailable provider fields as limitations rather than infer them.
3. Complete Stage 02 with authenticated bibliographic database exports. If Scopus/WoS access is unavailable, label the review targeted and do not claim systematic coverage.
4. Obtain the site/ethics permission and feasibility evidence before acquisition. No model predictions may select target workers or sampling units.
5. Complete independent worker-level reference labels and adjudication.
6. Freeze the integrated software, model, baselines and partitions before score fitting/calibration; keep T sealed.
7. Execute confirmatory test once, then statistical analysis and robustness.
8. Complete manuscript, independent review, journal selection and submission package.

## 5. Scientific stop rules

- No field risk estimate without independent, adjudicated worker-level truth and valid independent sampling units.
- No safety claim from detector mAP, image-level class presence, synthetic tests or a small exploratory probe.
- No automatic CLEAR if protocol constraints cannot be certified; record NO FEASIBLE THRESHOLD.
- No population accepted-CLEAR violation proportion unless representative all-worker test sampling supports it.
- No arbitrary unseen-site or domain-shift guarantee from a one-site design.
- No novelty priority claim based solely on the absence of a result in a targeted search.
- No CP-05 or SUBMISSION-READY status until corresponding exit criteria are met.

## 6. Checkpoint policy

Append a dated record after each material verified milestone. Record exact branch/commit, source artifact/version, tests or provider operation actually executed, outputs, limitations, and next unmet criterion. Keep the original CP checkpoints immutable. PR #21 remains a draft evidence-audit proposal until reviewed and merged; its presence is not equivalent to main-branch acceptance.


## 7. New literature collision requiring explicit resolution

On 29 December 2026, full publisher text for Feng, Wang and Chen (2026), *Auditable Worker-Centered PPE Compliance for Industrial Vision: Ownership-Margin Calibration and Safety-Constrained Selective Decision-Making*, Applied Sciences 16(22), 11324, DOI 10.3390/app162211324, was inspected. It already covers worker-level PPE decisions, one-owner PPE association, ownership margins, independent annotators/adjudicator, missed-worker accounting, selective review at a 20% detected-worker quota, calibrated correctness ranking, safety-constrained decisions and an external evaluation. The previous novelty boundary is therefore narrowed and reopened for direct comparison.

The working Related Work file was updated on this branch with this collision and mandatory follow-up analysis. Stage 02 remains PARTIAL until the supplementary material, exact risk estimands, cluster-level upper-bound construction and overlap with SRAC-PPE's registered FC/UC procedure are compared. Do not claim that prior PPE work lacks worker-level risk control, ownership-aware association or safety-constrained review.


## 8. Stage 02 execution update — 29 December 2026

The full updated MDPI publisher HTML for Feng et al. was reviewed, including methods, results, discussion, tables and publisher version notes. The publisher notes show the article HTML/PDF/XML updated on 23 November 2026 and the supplementary file uploaded on 15 November 2026. The publisher page lists a 10,679 KB ZIP and directs paired image-cluster intervals to Supplementary S4; however, its direct download anchor was not exposed by the accessible page and attempts to retrieve the archive were unsuccessful. The supplement is explicitly NOT reviewed.

The following project artifacts were updated on this branch:
- `CLAIM_EVIDENCE_MATRIX_v1.0_2026-12-28.csv`: C03, C05 and C08 now explicitly include Feng et al.; broad novelty claims for worker-level decision-making, missed-worker accounting, ownership and selective review are disallowed.
- `LITERATURE_SCREENING_LOG_2026-12-28.md`: records the full-main-article review, exact denominator distinction, inference limitations and unresolved supplementary ZIP.

**Interpretation:** the SRAC conditional FC/UC estimands and exact finite-family binomial bounds remain a candidate distinction, not a demonstrated novel method or superiority claim. The article's false-compliance fraction among automatic decisions is not the same denominator as SRAC's conditional risk among true violations. A valid SRAC contribution still depends on actual independent violation-level sampling, calibration/test exchangeability, policy-source provenance and complete worker inventory. If those conditions cannot be implemented, reposition the work as a target-site evaluation/replication study or withdraw the novelty claim.

**Next Stage 02 gate:** retrieve and inspect Supplementary S1–S4; compare the actual cluster-robust bound formula and paired intervals with the registered SRAC procedure; then complete the authenticated database search. No protocol change or CP-05 is authorized.


## 9. Exact SC-SRR inferential comparison recorded

The Related Work draft now records the exact publisher equation for Feng et al.'s SC-SRR image-cluster-robust bound and the selection procedure: seven λ values, review fractions searched from 0% to 60% in one-point increments, five sequence-grouped inner-validation folds, and selection of the smallest review fraction whose internal bound passes. The bound uses (\hat r=\sum F_g/\sum A_g), where (A_g) is all automatic decisions and (F_g) false-compliance decisions. The authors explicitly disclaim post-selection 95% coverage and distribution-free/cross-site guarantees.

The article's own primary manual results report 3–4 false approvals among 155–179 automatic decisions with definite labels at its illustrative 4% calibration target, plus one missed non-compliant worker per run; most paired false-compliance intervals include zero. The article explicitly says the 4% target is not a bound on the fraction of non-compliant workers incorrectly approved.

The revised Related Work file includes a dimension-by-dimension comparison with SRAC's conditional FC/UC denominators, missed-worker and erroneous-exemption treatment, fixed threshold family, exact binomial/Bonferroni procedure and distinct assumptions. The conclusion is deliberately non-hierarchical: this is a difference in estimand and inferential construction, not proof that SRAC is superior or novel. SRAC's binomial coverage depends on independent violation-level units and calibration/test exchangeability.

The main-article methods comparison is now recorded; Supplementary S1–S4 remains uninspected because the publisher download endpoint could not be retrieved. Stage 02 remains PARTIAL.


## 10. Supplementary-material retrieval re-attempt — 29 December 2026

The live publisher article page was re-inspected. It confirms a listed ZIP-Document of 10,679 KB and the version-notes page records upload on 15 November 2026. The visible supplementary anchor does not expose a direct download URL in the accessible page representation; the /s1 route and a candidate static MDPI-res endpoint could not be opened. No ZIP was downloaded, and S1–S4 remain uninspected. The updated screening log records this exact limitation. Closure requires the actual publisher download through a browser or a user-provided ZIP; S4 paired image-cluster intervals are the priority.


## 11. Statistical assumption audit of registered sampling design

A read-through of Stage 03 v1.0 Sections 2–7 confirms the intended independent unit is the transitive acquisition component, not the frame or individual PPE box. The protocol selects one frame and then one worker per component, allocates components to F/C/T in seven-component blocks, and samples qualifying index violations in rank order. This is materially stronger than treating multiple workers or frames from one scene as independent.

**Assumption requiring explicit confirmation before data collection and before any CP interpretation:** the one-sided Clopper–Pearson limits are exact for independent Bernoulli violation-level outcomes under the stated target-population/superpopulation interpretation. Because the actual operational frame is a finite list of acquisition components ranked and partitioned without replacement, the paper must not silently describe the intervals as design-exact finite-population bounds. The analysis needs to state whether inference is to a superpopulation of independently generated acquisition components (with exchangeability/stationarity across the frozen period), or to the finite enumerated site frame. If the latter is the intended estimand, a finite-population sampling argument or appropriate hypergeometric/design-based interval is needed. This is an interpretation and assumptions gate, not a protocol amendment.

Additional checks before opening T:
- Confirm that component construction captures all repeated workers, continuous episodes, cross-camera overlaps and shared scene families; otherwise independence is not credible.
- Confirm the F/C/T rank and block allocation is generated from identifiers assigned without outcome/model information and preserved in a signed manifest.
- Confirm the violation-conditioned C and T samples remain independent under the component allocation and that no component, worker, source clip or derivative crosses partitions.
- State the group-weighted index-worker estimand prominently; do not relabel it as uniform worker-level, worker-hour or site-wide prevalence.
- Keep representative accepted-CLEAR risk (AC) separate; only the representative utility prefix supports its denominator.

The protocol itself remains immutable. These items are interpretation/implementation verification gates; no field data, confirmatory analysis or CP-05 is authorized by this audit.


## 12. Additional competitor review and automated quality gate — 29 December 2026

The targeted publisher review now includes Akhazhanov et al. (2026), Buildings 16(17), 3536 (temperature scaling/ECE, three seeds, video-level splits, camera distance/density/exposure); Zhang (2026), Frontiers in Earth Science 14, 1878141 / TCSS-Net (worker-level topology, visibility/degradation/epistemic uncertainty, calibration and manual review); Akhtamov et al. (2026), Scientific Reports 16, 30945 (pose-guided helmet matching, SHWD/SHEL5K cross-dataset evaluation and Jetson deployment); and Zhang et al. (2025), Automation in Construction 171, 105987 (helmet-head association and temporal tracking). The screening log and claim-evidence matrix have been updated; the Related Work draft now explicitly narrows the contribution to conditional FC/UC estimands and the registered joint finite-family decision criterion, conditional on sampling assumptions. These are targeted publisher checks, not Scopus/WoS systematic searches.

### GitHub Actions reproducibility test

Expanded `.github/workflows/srac-ppe-static-checks.yml` to run:
1. Stage 03 v1.0 SHA256SUMS verification;
2. Stage 03 statistical/protocol unit tests;
3. Stage 01 provenance/policy-bridge unit tests;
4. source-group independence-gate regression tests.

GitHub Actions push run `52525081783` on commit `e77dfe795e435548cc9d3a8afc5f4c042d8b9fd8` completed with conclusion **success**. All listed steps (pinned dependencies, Stage 03 digests, Stage 03 tests, Stage 01 tests and source-group tests) passed. This is reproducible synthetic/statistical/software evidence only; it does not validate model inference, pixel-level person–PPE matching, field data, worker labels or confirmatory risk performance.

The PR-triggered run was queued at last inspection; do not infer its conclusion from the push run. Record exact status separately if needed.


## 13. Statistical-method competitor update — Dong et al. (2026)

Added Dong, Hao & Shinnou (2026), *Fixed-Sequence Confidence-Interval Calibration for Finite-Sample Selective Risk Control*, Stats 9(5), 109, DOI 10.3390/stats9050109, to the screening log and claim-evidence matrix. The full publisher statistical methodology was inspected. CIC uses a pre-specified ordered threshold sequence, one-sided Hoeffding or exact Clopper–Pearson bounds, and stops at the first uncertified candidate; under iid calibration/deployment samples it claims finite-sample high-probability selective-risk control without monotonic risk. Its application is LLM QA, but the statistical concept is directly relevant.

Consequently, SRAC must not claim novelty for generic finite-sample selective-risk control, CP threshold certification, or no-threshold abstention. Its candidate contribution is restricted to the PPE-specific dual conditional FC/UC estimands, their joint two-risk decision rule, and empirically validated acquisition/worker sampling and runtime-policy separation. The statistical method itself is established. CIC's iid assumptions reinforce the unresolved need to justify SRAC's superpopulation/exchangeability interpretation rather than treating finite-frame sampling without replacement as automatically iid.


## 14. CIC comparator mapping and latest branch CI — 29 December 2026

The publisher record for Dong, Hao and Shinnou (2026), Fixed-Sequence Confidence-Interval Calibration for Finite-Sample Selective Risk Control, Stats 9(5), 109, DOI 10.3390/stats9050109, was checked directly. It specifies fixed-sequence certification of acceptance-conditioned risk using one-sided Hoeffding or exact Clopper–Pearson bounds under iid calibration/deployment samples.

The immutable Stage 03 v1.0 protocol already includes B5: a fixed-sequence test of the joint FC/UC union null, using the maximum of the two exact lower-tail binomial probabilities at each threshold and stopping at the first failure. The method boundary is:
- B4: Bonferroni simultaneous upper limits for two risks across the full threshold family;
- B5: fixed-sequence testing for the joint two-risk null;
- B6: FC-only expected-loss comparator.

CIC establishes that fixed-sequence selective-risk certification is not novel in general. B5 is a prespecified comparator, not an SRAC contribution. Do not amend the registered protocol post hoc. Report native operating points and assumptions; do not presume uniform superiority.

### Current pull-request CI

PR-triggered GitHub Actions run 52525578740, commit 6828fa3a67c21a0361be2ef94d4b5236f13c55c8, completed SUCCESS. The pinned dependency installation, Stage 03 SHA256SUMS verification, Stage 03 tests, Stage 01 bridge tests and source-group independence regressions all passed. This closes the CI execution check for that branch head only; it does not validate detector/worker integration, target data, field labels, calibration or confirmatory performance.

PR #21 remains draft and unmerged. CP-04 remains the current checkpoint. No CP-05 or submission-ready claim is authorized.


## 15. Latest verification of the updated evidence branch — 29 December 2026

After the CIC/B5 mapping and manuscript-progress updates, PR #21 advanced to commit dba62d7a742eadc131087e5202e3905ef8977dc1. GitHub Actions run 52526651121 completed **SUCCESS**. All steps passed: pinned dependency installation, Stage 03 v1.0 SHA256SUMS verification, Stage 03 statistical/protocol tests, Stage 01 provenance-bridge tests and source-group independence regressions.

The branch remains a draft evidence-audit PR. The run confirms the code/test suite on this branch head; it does not verify the new prose, authenticate systematic database coverage, retrieve unavailable supplements, validate real images or close any empirical gate. Current PR #21 remains open, draft and unmerged; CP-04 remains current. No CP-05 or submission-ready status.


## 16. Stage 02 search protocol prepared — 29 December 2026

Added STAGE02_DATABASE_SEARCH_PROTOCOL_2026-12-29.md with separate high-recall Scopus and Web of Science Core Collection searches for PPE computer vision, worker-level association, uncertainty/review, calibration/risk, domain shift and transferable finite-sample risk control, plus author-identity searches. The protocol defines inclusion/exclusion, screening/extraction fields, exact risk-estimand coding and the required query/export audit trail. The search range intentionally captures records assigned to 2027 issues if their online-first publication date is on or before 29 December 2026.

This is a reproducible search plan only. No authenticated Scopus/WoS query has been executed, no record counts are available, and no PRISMA flow may be reported. Stage 02 remains PARTIAL pending the original database exports and full-text/supplement screening.


## 17. Author-publication audit update — 29 December 2026

Added a second public metadata pass to AUTHOR_PUBLICATION_AUDIT_2026-12-28.md and refined verification labels in AUTHOR_PUBLICATION_REGISTER_2026-12-28.csv. P02 is corroborated by IEEE Xplore plus J-GLOBAL; P03 by the KFUPM institutional record; P06/P07 by IEEE Xplore plus J-GLOBAL; P04/P05 by secondary library/proceedings indexes pending direct IEEE PDF verification; P01 by a secondary proceedings index pending direct IEEE verification; P08 remains publisher-screenshot-only pending DOI resolver/Crossref/ScienceDirect online-first date and complete byline. This is not an exhaustive author census. ORCID, IEEE Author Profile and authenticated Scopus/WoS exports remain outstanding.


## 18. Latest PR-head CI confirmation — 29 December 2026

GitHub Actions PR run 52527249471 on current branch head 2cf55bd9407b77965d3fdc41cd6f2d2c94359396 completed **SUCCESS**. All eight workflow stages completed successfully, including dependency installation, Stage 03 SHA256SUMS verification, Stage 03 statistical/protocol tests, Stage 01 bridge tests and source-group independence regressions. The run validates the code/test suite on the current PR head; it does not validate the updated manuscript prose, bibliographic completeness, inaccessible supplements, detector integration or any field/worker-level performance.


## 19. Expanded 2026 competitor screening — 29 December 2026

The literature log, claim-evidence matrix and Related Work draft were expanded with seven additional 2026 primary-publisher records: Wang (domain-adaptive Faster R-CNN), Liang et al. (gaze-guided task-specific PPE/ontology), Yi et al. (rule-aligned scene graphs), Bouguessa et al. (CA4PPE), Yao et al. (17-site harness-use compliance), Wang et al. (YOLOv10 multi-category non-compliance), and Liao et al. (HWD2024 helmet/edge benchmark).

The literature now establishes prior art for task-specific PPE requirements, ontology/scene-graph reasoning, domain adaptation, worker–equipment relations, multi-site compliance sensing and multi-category non-compliance detection. The only remaining SRAC candidate is the narrow dual conditional FC/UC risk-estimand and sampling/inference question, which is not yet proven novel or empirically validated. Copy-ready references [19]–[25] were added to the Related Work draft. This targeted search remains distinct from the unexecuted authenticated Scopus/WoS search protocol.


## 20. Novelty and P08 evidence reconciliation — 29 December 2026

The novelty audit now includes seven additional direct 2026 competitors. The permissible SRAC distinction is restricted to the registered joint conditional FC/UC estimand, missed-worker/false-exemption accounting, acquisition-component sampling and its finite-sample inference—only if the assumptions and experiment are valid. Domain adaptation, task-specific PPE rules, ontology reasoning, scene graphs, multi-site compliance, multi-class non-compliance and helmet benchmarks are established prior art. No novelty priority is claimed without authenticated Scopus/WoS searches.

P08 was reconciled with the CP-04 evidence: the publisher proof names Ezzaldeen Nabil Ghaleb Obadi Al-Tayar as sole author, records acceptance on 23 December 2026, and its DOI redirects to an Elsevier PII; OpenAlex matches title/DOI at year 2026. The exact online-first date and final ScienceDirect/Crossref metadata remain unresolved. The citation draft was corrected to preserve the distinction between acceptance, online-first year and March 2027 issue assignment.


## 21. Latest full CI on branch head 38959fa — 29 December 2026

GitHub Actions run 52528049768 completed **SUCCESS** on commit 38959fa8d03a61f5d9d3a2c07de04ef086e352f7. All workflow steps passed: pinned dependency installation, Stage 03 SHA256SUMS verification, Stage 03 statistical/protocol tests, Stage 01 bridge tests and source-group independence regressions. This is a code and reproducibility check only; it does not validate any real images, field labels, site independence, model performance or confirmatory risk guarantee.


## 22. Integrated Related Work prose — 29 December 2026

Added a manuscript-style synthesis to the Related Work draft with three thematic paragraphs: context-aware/relational PPE compliance, domain adaptation/detection robustness/edge deployment, and selective risk. New references [19]–[25] are integrated into the prose. The draft explicitly excludes established components from novelty claims and narrows the candidate contribution to the PPE-specific dual conditional FC/UC estimands plus acquisition-component sampling/inference. It remains a working draft until Scopus/WoS screening, full-text checks and experimental evidence are complete.


## 23. CI after integrated Related Work update — 29 December 2026

GitHub Actions run 52528523701 completed **SUCCESS** on commit 68936f80d8c312e15c030d8c15326dafbd1900bf. All workflow stages passed: pinned dependencies, Stage 03 SHA256SUMS, Stage 03 statistical/protocol tests, Stage 01 bridge tests and source-group independence regressions. The run validates the software/test suite and file digests only; it does not validate bibliographic completeness, manuscript novelty, field data or performance.
