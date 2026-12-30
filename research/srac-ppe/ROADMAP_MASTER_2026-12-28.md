# SRAC-PPE Master Execution Roadmap — from current checkpoint to submission readiness

**Latest audit:** [CP-06 cross-repository closure audit, 31 December 2026](AUDIT_CP-06_2026-12-31.md). Use CP-06 for current stage states; CP-05 and CP-04 remain immutable historical checkpoints.

**Roadmap ID:** SRAC-PPE-RM-01  
**Current checkpoint:** [CP-06 audit](AUDIT_CP-06_2026-12-31.md), following immutable CP-05 and CP-04 — workspace capacity and duplicate-candidate audit  
**Roadmap date:** 28 December 2026  
**Repository:** `EZZALDEEN049/Y-PPE-Detection-RFDETR`  
**Canonical project status:** [PROJECT.md](PROJECT.md)  
**Status:** Active execution plan. This is a gated plan, not a claim that the experiments or manuscript are complete.

---

## 1. Final objective

Bring the manuscript *Trustworthy and Risk-Aware Vision Transformers for PPE Compliance Monitoring Under Domain Shift and Limited Data* to a state where it is scientifically defensible, reproducible, internally reviewed, compliant with the selected journal's current requirements, and **ready for submission**.

“Submission-ready” means the complete manuscript and submission package have passed every gate in Stage 13. It does not mean acceptance by a journal, nor does it permit unsupported claims of Q1 status or scientific novelty.

## 2. Current checkpoint — CP-04

The [provenance audit](stage01/2026-12-29/README.md) records one exact historical train–test overlap. Historical sources are excluded. The [publication and competitor checks](stage01/2026-12-29/sources.md) and [decision module](stage01/2026-12-29/policy_bridge.py) advance Stages 01 and 02 without closing them. Stage 03 remains registered. Stages 04–05 remain blocked. The target test remains sealed.

### Historical checkpoint — CP-03

The [registered protocol v1.0](stage03/v1.0/PROTOCOL.md) and [record and checks](stage03/v1.0/) are frozen in commit [9bb8a2e70eb6eb30fe4b0cc4659cece25971807d](https://github.com/EZZALDEEN049/Y-PPE-Detection-RFDETR/commit/9bb8a2e70eb6eb30fe4b0cc4659cece25971807d). Stage 03 is VERIFIED for the timestamped design. Assess one-site feasibility before acquisition. Stages 01 and 02 remain open. Stage 04 is blocked on permission, provenance, independence and sample support. The historical status labels below refer to CP-02.

### Historical checkpoint — CP-02

**Checkpoint title:** Literature and novelty boundary recorded; empirical validation remains open.  
**Checkpoint date:** 28 December 2026.  
**Previous main-branch HEAD:** `d8c4472a476b651247e033ff00c5e3e114e7bd93`.

### Completed or recorded by CP-02
- Public research hub, canonical project status, research log, manuscript status and synchronization/privacy rules exist.
- Frozen starting detector is identified as RF-DETR Small, original 17-class model; its identity is not interchangeable with the separate harmonized nine-class Y-PPE archive.
- A 48-image hosted-inference probe was completed at image level. It is exploratory and is not worker-level risk validation.
- Y-PPE archive structural audit recorded 1,778 images; the nine-class test partition contains 14 no-helmet object annotations in 12 images. These are not independent, adjudicated worker violations.
- Dataset/split and code audits, local prototype patches and synthetic unit tests have been recorded. The original distributed prototype archive and data producers have not all been migrated to the research patches; end-to-end validation remains open.
- Initial author-publication and overlap audit is recorded. The Results in Engineering record remains provisional pending complete byline, online-first date and independent DOI metadata verification.
- A targeted 2024–2026 literature synthesis, Related Work/Research Gap v1.0, claim-evidence matrix and literature screening log have been added.
- Close competitors include Sentry–Judge, TCSS-Net, person-crop PPE calibration/reproducibility work, cross-site construction/PPE detection, context-aware PPE reasoning and established finite-sample risk-control methods.
- The candidate gap has been narrowed to PPE-specific operationalization and empirical evaluation of finite-sample worker-level false-clearance and uncontained-violation risk, with missed-worker accounting, runtime-policy/ground-truth separation, independent target-domain violation sampling and explicit infeasibility/abstention.

### Explicitly not completed at CP-02
- No independent worker-level target-site ground-truth collection has been completed.
- No verified training-source overlap audit against the target evaluation collection has closed.
- No final independent worker-level risk-calibration or test set exists.
- No empirical SRAC-PPE false-clearance bound, uncontained-violation bound, representative accepted-CLEAR risk or matched-baseline result exists.
- The experimental protocol is a draft and is not preregistered.
- The literature review is targeted, not an exhaustive Scopus/Web of Science systematic review.
- The manuscript is **NOT submission-ready**.

The detailed frozen snapshot is [CHECKPOINT_CP-02_2026-12-28.md](CHECKPOINT_CP-02_2026-12-28.md).

---

## 3. Status vocabulary and change control

Use only these states:

- **VERIFIED / COMPLETE:** deliverable exists, was checked, and all exit criteria are met.
- **PARTIAL:** some components are verified, but one or more exit criteria remain open.
- **DRAFT:** written or implemented provisionally; not frozen or independently validated.
- **PLANNED:** not started.
- **BLOCKED:** cannot proceed until a named dependency is resolved.
- **REJECTED:** failed a prespecified gate; preserve the failure record and revise only under documented change control.

A stage may be marked COMPLETE only when its exit criteria are evidenced in the repository or a controlled research record. A plan, code stub, synthetic test, abstract, screenshot or exploratory probe does not count as empirical validation unless the stage explicitly calls for that evidence.

Do not silently rewrite historical checkpoints. Create a new dated checkpoint when the research state changes materially. Record commit SHA, evidence source, data/model version, code/run identity, limitations and remaining blockers.

---

## 4. Numbered execution stages

### Stage 00 — Project governance, versioning and research integrity
**Status at CP-05: VERIFIED / ongoing maintenance**

**Tasks**
1. Maintain this roadmap as the single execution sequence.
2. Keep `PROJECT.md` as canonical current status and `RESEARCH_LOG.md` append-only.
3. Preserve immutable data/model identifiers and separate public metadata from private research assets.
4. Never commit credentials, private site imagery, worker identities, restricted annotations, unpublished full manuscript text or unlicensed data.
5. Record each material change with a dated checkpoint and a Git commit.

**Deliverables:** roadmap, checkpoint ledger, canonical status, synchronization policy.  
**Exit criteria:** every subsequent stage has a traceable evidence record and no sensitive material is exposed.

### Stage 01 — Author prior-work, dataset, model and software provenance audit
**Status at CP-05: PARTIAL.** See the [provenance audit](stage01/2026-12-29/README.md). Prior-work metadata, hosted map, source overlap for the target and full software integration remain open.

**Tasks**
1. Verify the complete author publication record against ORCID, IEEE Xplore, Scopus/Web of Science profiles and publisher records where accessible.
2. Resolve the provisional Results in Engineering record: final author list, DOI resolver/Crossref metadata and available-online date.
3. Record prior-work overlap and explicitly separate reused detector/data/code from new SRAC-PPE experiments.
4. Freeze RF-DETR Small model ID, original 17-class mapping, hosted inference configuration, model version and prediction provenance.
5. Audit target-data source, licence/permission, detector training-source overlap, exact/near duplicates and acquisition-scene relationships.
6. Migrate the research-only policy/ground-truth and risk-metric corrections into the canonical executable package; do not imply the archived ZIP has been patched if it has not.
7. Run unit, integration and regression tests on the exact package intended for experiments.

**Deliverables:** verified publication register, author-overlap matrix, data/model provenance ledger, immutable software version and test report.  
**Exit criteria:** prior-work citations are accurate; all data/model reuse is disclosed; source overlap and unresolved provenance are either resolved or explicitly excluded; canonical code passes reproducible tests.

### Stage 02 — Related Work, competitor analysis and Research Gap
**Status at CP-05: DRAFT / PARTIAL.** See the [publication and competitor checks](stage01/2026-12-29/sources.md). Verify the correction and execute the outstanding database searches.

**Tasks**
1. Use [RELATED_WORK_AND_RESEARCH_GAP_v1.0](RELATED_WORK_AND_RESEARCH_GAP_v1.0_2026-12-28.md) as the working manuscript section.
2. Verify exact author lists, titles, DOI metadata, corrections/retractions and publication status against primary publisher records.
3. Recheck the Sentry–Judge correction notice and update any affected descriptions or metrics.
4. Expand the targeted screening into reproducible Scopus and Web of Science searches; retain exact query strings, search dates, filters, inclusion/exclusion decisions and duplicate handling.
5. Compare the nearest competitors on task, sampling unit, worker-level truth, missed-worker accounting, calibration, risk estimand, shift assumption, abstention and test design.
6. Reconcile all author self-citations with the author-publication and overlap audits.
7. Freeze the novelty boundary only after the structured search and evidence table are complete.

**Deliverables:** final Related Work, PRISMA-style flow only if a true systematic review is conducted, updated competitor table, verified references and final novelty statement.  
**Exit criteria:** no priority claim is broader than the search supports; every citation is verified; closest work is directly compared; novelty is narrow, falsifiable and distinct from prior author publications.

### Stage 03 — Research question, estimands, hypotheses and preregistered protocol
**Status at CP-05: VERIFIED / COMPLETE for prospective design registration only.** The [registered protocol v1.0](stage03/v1.0/PROTOCOL.md) is prospective. Its statistical checks do not count as field testing. The earlier CP-02 status was DRAFT.

**Tasks**
1. Freeze the primary research question and contribution statement based on Stage 02.
2. Freeze operational definitions for worker, violation, PPE-required context, visibility, association, CLEAR, ALERT, REVIEW, UNDETECTED and erroneous NOT_REQUIRED.
3. Freeze distinct estimands:
   - False-clearance risk is the probability of CLEAR conditional on a true required-helmet violation.
   - Uncontained-violation risk: probability that a true required-PPE violation is CLEAR, UNDETECTED or routed by an erroneous NOT_REQUIRED decision, under the exact protocol definition.
   - Accepted-CLEAR violation proportion only when a representative complete all-worker test sample supports it.
4. Define primary/secondary outcomes, risk tolerances, family-wise error control, threshold grid, label-budget grid and multiplicity correction before inspecting final-test labels.
5. Define the independent sampling unit. Do not treat correlated frames, repeated workers or images from one acquisition cluster as independent Bernoulli trials.
6. Separate score-fitting, target risk-calibration and final-test groups by acquisition group; use site-disjoint test data if claiming unseen-site generalization.
7. State source-to-target shift separately from target-calibration-to-test exchangeability.
8. Use Clopper–Pearson/Bonferroni only under their stated independent-binomial and exchangeability assumptions. If calibration-to-test covariate shift is claimed, specify and justify a shift-aware alternative, including density-ratio and support-overlap assumptions.
9. Predefine the NO FEASIBLE THRESHOLD action: no automatic CLEAR when the prespecified risk constraints cannot be certified.
10. Register the protocol and analysis plan in a time-stamped repository record or an appropriate public registry before confirmatory test-label access.

**Deliverables:** protocol v1.0, hypotheses, analysis plan, data dictionary, split plan, preregistration record and change-control log.  
**Exit criteria:** all endpoints, thresholds, baselines, exclusions, sampling units, assumptions and analysis choices are frozen before final-test evaluation.

**Planning caution:** the current two-risk/nine-threshold/family-wise (delta=0.05) calculator requires 115 independent violation units for zero observed FC errors or 159 for one observed FC error at an FC target of 0.05. These are conditional planning counts, not a universal sample-size guarantee, not image counts, and not empirical results.

### Stage 04 — Target-domain data acquisition and provenance
**Status at CP-05: BLOCKED — no verified authorized site, ethics determination, complete acquisition frame or source-overlap clearance.** See [Stage 04 access and feasibility gate](stage04/README.md) and [intake schema](stage04/INTAKE_SCHEMA.csv).

**Tasks**
1. Obtain a permissioned, safety-relevant target-domain dataset with site, camera, session, video and acquisition-group metadata.
2. Define the target population and intended deployment context before collecting labels.
3. Document ethics approval/exemption, site permission, worker privacy, data retention and permitted research use.
4. Audit overlap with RF-DETR training data and all development/calibration sources.
5. Establish acquisition-group independence and quarantine duplicates/related scenes without silently changing the original archive.
6. Confirm sufficient independent violation support for the prespecified risk tolerances and multiplicity family; if infeasible, revise the study scope before confirmatory testing.
7. Preserve a data manifest, version, hashes, provenance and access controls.

**Deliverables:** permission record, target-data card, source-overlap report, immutable manifest and independent group map.  
**Exit criteria:** target population, permissions, provenance, independence and sample feasibility are documented and accepted. If no suitable data can be obtained, stop claims of external/site-level risk validation and re-scope transparently.

### Stage 05 — Worker-level ground truth and independent adjudication
**Status at CP-05: BLOCKED — no independent dual-reviewed worker-level ground truth or adjudication exists.**
**Status at CP-02: BLOCKED**

**Tasks**
1. Build a complete worker inventory from the selected images/video units, including workers missed by the detector.
2. Annotate worker visibility/occlusion, PPE presence, worn/attached state, person–PPE association and confidence/indeterminate state.
3. Adjudicate whether PPE is required using task/site policy evidence independent of visual absence.
4. Keep prospective runtime policy inputs separate from retrospective evaluator ground truth.
5. Use at least two independent annotators for safety-critical labels, blinded to model decisions where feasible; resolve disagreements through a documented adjudicator.
6. Record inter-annotator agreement and class-specific ambiguity; do not force uncertain cases into compliant/noncompliant labels.
7. Validate annotation completeness and sampling-group assignment.

**Deliverables:** versioned annotation codebook, complete worker-level reference dataset, adjudication log and quality report.  
**Exit criteria:** every evaluation unit has traceable worker-level truth, mandate evidence, uncertainty handling and independent adjudication; missed workers are represented.

### Stage 06 — Canonical inference, worker association and decision pipeline
**Status at CP-05: PARTIAL.** Synthetic tests pass on the [decision module](stage01/2026-12-29/policy_bridge.py). End-to-end validation remains open.

**Tasks**
1. Freeze the detector and inference configuration; no unreported retraining or test-driven model changes.
2. Implement deterministic person–PPE association and visibility/ambiguity handling with explicit failure states.
3. Ensure runtime policy REQUIRED / NOT_REQUIRED / UNKNOWN is sourced prospectively and never read from retrospective labels.
4. Ensure UNKNOWN/conflicting policy cannot silently produce CLEAR.
5. Account for undetected ground-truth workers and erroneous NOT_REQUIRED in the prespecified UC endpoint.
6. Record model outputs, class mapping, thresholds, software versions, timestamps and prediction provenance.
7. Test end-to-end behaviour on synthetic cases and a development dataset, then freeze the executable pipeline before confirmatory calibration/test.

**Deliverables:** versioned pipeline, configuration, data/model interface, integration tests and inference provenance.  
**Exit criteria:** reproducible end-to-end predictions and worker-level decisions are generated without policy/GT leakage; all failure routes are logged.

### Stage 07 — Calibration, selective policies and competitive baselines
**Status at CP-05: PLANNED**

**Tasks**
1. Implement fixed detector-confidence and fixed-threshold baselines.
2. Implement calibrated worker-score baselines using only score-fit/calibration partitions (e.g., temperature, Platt or isotonic where statistically justified).
3. Implement selective-review baselines at matched human-review budgets.
4. Implement established LTT/Conformal Risk Control baselines; evaluate weighted risk control only if covariate-shift assumptions and support conditions are defensible.
5. Apply the candidate SRAC risk-bounded policy to the same frozen detections and worker matching.
6. Tune only on permitted development/calibration data; do not use final-test outcomes to select thresholds or review budgets.
7. Produce label-budget feasibility curves and report no-feasible-threshold outcomes.

**Deliverables:** baseline implementations, calibration diagnostics, frozen threshold selection record and matched-review protocol.  
**Exit criteria:** all baselines are reproducible, fairly tuned, use identical test inputs and are frozen before final test.

### Stage 08 — Confirmatory independent evaluation
**Status at CP-05: BLOCKED / NOT STARTED — requires Stages 04–07 and a sealed independent test.**
**Status at CP-02: BLOCKED**

**Tasks**
1. Run the frozen model and all frozen policies once on the held-out test set according to the preregistered plan.
2. Keep final-test labels inaccessible to threshold selection and model/policy tuning.
3. Report worker-level confusion and risk counts, FC/UC estimates and valid uncertainty bounds.
4. Report CLEAR coverage, REVIEW rate, detector-missed workers, policy disagreements and per-site/per-condition breakdowns.
5. Estimate accepted-CLEAR violation proportion only if the test design is representative and the full worker denominator is known.
6. Report all exclusions, failures, indeterminate cases and protocol deviations.
7. Preserve run logs, code commit, model ID, data manifest, seed and output hashes.

**Deliverables:** sealed test report, immutable run artefacts, analysis dataset and protocol-deviation record.  
**Exit criteria:** confirmatory results are independent of model/policy tuning and support every stated inference under the preregistered assumptions.

### Stage 09 — Statistical analysis, robustness, ablations and failure analysis
**Status at CP-05: PLANNED — registered analysis exists; no target empirical results exist.**
**Status at CP-02: PLANNED**

**Tasks**
1. Quantify uncertainty using the prespecified valid sampling/cluster method.
2. Compare proposed policy and baselines with paired comparisons where appropriate and matched review burden.
3. Evaluate risk–coverage and risk–review curves, target-label budget sensitivity and statistical feasibility.
4. Conduct prespecified ablations: worker association, visibility gate, missed-worker term, policy uncertainty, calibration, shift-aware weighting and threshold-grid choices.
5. Analyse site, camera, distance, occlusion, density, lighting and relevant PPE subgroups where sample support permits.
6. Check calibration with appropriate worker-level probabilities; ECE alone is insufficient.
7. Conduct sensitivity analyses for ambiguous annotations, source overlap, shift assumptions and risk thresholds.
8. Distinguish confirmatory analyses from exploratory post-hoc analyses.

**Deliverables:** reproducible analysis scripts, tables, figures, sensitivity report and failure taxonomy.  
**Exit criteria:** results are statistically coherent, robust claims are bounded by sample support, and negative/null findings are reported.

### Stage 10 — Full manuscript integration
**Status at CP-05: PARTIAL — sections and working drafts exist; canonical full SRAC-PPE manuscript source not identified in Drive**

**Tasks**
1. Integrate final Introduction, Related Work, Research Gap, Contributions, Methodology, Experimental Setup, Results, Discussion, Limitations and Conclusion.
2. Rebuild abstract and conclusion only after confirmatory results are frozen.
3. Ensure every contribution statement maps to a measured result and every result maps to a reproducible method.
4. Reconcile title-page version, document metadata, figures, tables, equations, notation, units and appendices.
5. Add data/code availability, ethics, funding, conflicts, author contributions, acknowledgements and AI-use disclosures as required.
6. Verify all citations, DOI links, reference metadata and prior-work attribution.
7. Remove unsupported novelty, superiority, safety-certification and generalization claims.

**Deliverables:** complete manuscript source and journal-neutral PDF/DOCX, tables, figures, supplement and declarations.  
**Exit criteria:** no empty results placeholders, no unexplained numerical values, no unresolved citation or cross-section inconsistency, and all statements trace to evidence.

### Stage 11 — Independent internal peer review and reproducibility audit
**Status at CP-05: PLANNED — no final independent review evidence.**
**Status at CP-02: PLANNED**

**Tasks**
1. Conduct a blinded-style critical review by an independent domain/methodology reviewer where possible.
2. Review novelty against the closest 2025–2026 competitors and the author's prior work.
3. Reproduce all primary tables/figures from the committed data and scripts.
4. Audit equations, statistical assumptions, sample units, multiplicity, confidence bounds, leakage and test isolation.
5. Audit code, environment, model/checkpoint identifiers, dataset version and run provenance.
6. Resolve every Critical and Major issue; document any unresolved limitation.
7. Perform a final integrity and similarity check using institutionally approved tools.

**Deliverables:** review report, issue-response matrix, reproducibility checklist and corrected manuscript.  
**Exit criteria:** no unresolved Critical/Major scientific, statistical, ethical or reproducibility issue remains.

### Stage 12 — Journal selection and submission compliance
**Status at CP-05: PLANNED — no target journal compliance audit completed.**
**Status at CP-02: PLANNED**

**Tasks**
1. Shortlist journals by aims/scope, audience, article type, methodological fit and recent comparable papers.
2. Verify current indexing and quartile using the chosen source (Scopus/SJR or Web of Science/JCR), subject category and year; do not infer Q1 from publisher or journal name.
3. Check article limits, template, reference style, figure resolution, supplementary files, data/code policies, ethics and reporting checklists.
4. Check publication fees, open-access requirements, copyright/licence and institutional constraints.
5. Confirm the selected journal has not published a near-duplicate or a directly conflicting version of the same results.
6. Prepare cover letter, highlights/graphical abstract where required, declarations, suggested/excluded reviewers only where requested, and all metadata.

**Deliverables:** journal decision memo with dated evidence, compliant manuscript files and complete submission forms.  
**Exit criteria:** every current author guideline and submission requirement is met; quartile/indexing claims are documented and accurately dated.

### Stage 13 — Final submission-readiness gate
**Status at CP-05: NOT STARTED**

The paper may be labelled **READY FOR SUBMISSION** only when every item below is checked and evidenced:

- [ ] Stages 01–12 are COMPLETE or have explicitly accepted, non-blocking limitations.
- [ ] Final research question, estimands, hypotheses and novelty boundary are stable.
- [ ] All primary claims are supported by independent experiments and valid statistical inference.
- [ ] Worker-level ground truth, missed-worker accounting and runtime-policy/GT separation are verified.
- [ ] Calibration/test independence, target population and distribution-shift assumptions are stated and justified.
- [ ] Baselines and matched-review comparisons are complete and reproducible.
- [ ] All results, tables and figures regenerate from committed scripts and identified data/model versions.
- [ ] Related-work references, DOIs, corrections and prior-author publications are verified.
- [ ] No unresolved Critical/Major scientific, statistical, ethical, privacy or reproducibility issue remains.
- [ ] Full manuscript, supplement, figures, declarations, cover letter and metadata are complete.
- [ ] Target journal's current scope and author instructions are satisfied.
- [ ] Quartile/indexing statements, if made, are verified by database/category/year.
- [ ] Final author approval and authorship/contribution declarations are recorded.
- [ ] Final submission package is archived with a version tag/checkpoint and checksum.

**Final output:** a versioned, journal-compliant submission package and a signed-off readiness checklist. Only then update the project lifecycle to **READY FOR SUBMISSION**.

---

## 5. Immediate actions after CP-04

1. Stage 03 is already VERIFIED for its prospective design registration; do not repeat it or silently edit v1.0.
2. Stage 04 is the next critical-path gate. Use the [site access and feasibility gate](stage04/README.md) and [intake schema](stage04/INTAKE_SCHEMA.csv). Obtain written site permission and institutional ethics determination, then freeze the authorized capture frame and source inventory before any outcome-based sampling.
3. In parallel, continue Stage 01: authenticate the numeric class map and training-time source inventory, finish the model/API provenance record, and migrate the tested decision module into the canonical detector-to-worker pipeline.
4. Continue Stage 02: retrieve the final formatted Sentry–Judge correction when published, verify P08 publisher/Crossref metadata, and run the documented Scopus/WoS queries only where authenticated access is available. Do not label a targeted web search as a database search.
5. Do not start score fitting, target calibration, final-test inference or field claims until the site, provenance, independence and privacy gates pass. Keep automatic CLEAR disabled.

### Historical actions after CP-03

1. Complete Stage 01 provenance and software migration and Stage 02 publisher and database checks.
2. Establish a permissioned single-site frame and assess independent group capacity. If it cannot support the fixed plan, record infeasibility or prospectively register a revised scope before testing.
3. Keep Stage 05 annotation, calibration, comparative evaluation and access to T gated on the required evidence. No score fitting or detector training occurred at this checkpoint.

### Historical actions after CP-02

The next active work is **Stage 03**, not a new round of model training.

1. Reconcile the definitions of FC and UC and the independent sampling unit across the protocol, code and manuscript.
2. Freeze the target population, risk tolerances, threshold grid, multiplicity procedure and baseline list.
3. Specify the source-to-target and calibration-to-test assumptions, including whether weighted risk control is required.
4. Complete a preregistration-ready analysis plan without opening final-test labels.
5. In parallel, progress Stage 01 metadata/code migration and Stage 02 publisher/citation verification.
6. Do not start confirmatory model comparisons until the data, annotation and split-independence gates in Stages 04–05 are satisfied.

## 6. Research-state rule

This roadmap is a controlled execution sequence. A stage is not advanced because time has passed or prose has been drafted. It advances only when its deliverables and exit criteria are verified. If data or sample feasibility fails, revise the scope and claims rather than weakening risk tolerances after seeing results.

**Current lifecycle at CP-04: EXPERIMENTAL VALIDATION PREPARATION — NOT SUBMISSION-READY.**

**Master tracker:** [GitHub Issue #20](https://github.com/EZZALDEEN049/Y-PPE-Detection-RFDETR/issues/20)


## 2026-12-30 — Stage 04 preparation (no site evidence yet)

- Confirmed from CP-04 and the current main-branch records that Stage 03 protocol v1.0 is already registered and frozen. No need to repeat or revise it for this step.
- Created [Stage 04 site access and feasibility gate](stage04/README.md) and [privacy-aware intake schema](stage04/INTAKE_SCHEMA.csv). These are planning artifacts only; they do not establish permission, ethics approval, site access, independence or quota feasibility.
- Stage 04 remains BLOCKED pending a permissioned single-site capture frame, institutional ethics determination, prospective policy source, acquisition-component map, overlap audit and feasibility evidence for the registered F/C/T quotas.
- The registered design requires 500 score-fit groups, 400 calibration violations and 300 independent test violations under its fixed CCCCTTT allocation. At a hypothetical 10% independent index-violation yield, the registered calculation gives 8,095 components for a 90% joint quota probability; this is not an observed yield or a guaranteed sample requirement.
- Next action requiring researcher/site cooperation: identify whether an authorized candidate site and controlled access to original recording/session metadata and task/zone helmet rules can be obtained. Do not upload identifiable footage or permission/ethics documents to public GitHub.
- No new worker labels, inference, score fitting, calibration, confirmatory results or manuscript performance claims were produced. Project remains NOT SUBMISSION-READY.


## 2026-12-30 — Stage 04 and live model provenance updates

- Stage 04 checklist and intake schema are now recorded; Stage 04 remains blocked pending site permission, institutional ethics determination, a complete acquisition frame, independence/source-overlap audit and registered-quota feasibility evidence.
- A live Roboflow metadata cross-check confirms the exact registered RF-DETR Small v2 model remains finished. Newer dataset versions 3/4 exist but are not substituted. Numeric class IDs and raw prediction response mapping remain unverified.
- No new inference, training, annotation, calibration or confirmatory evaluation occurred. No empirical claim is advanced. Current status remains NOT SUBMISSION-READY.


## 2026-12-30 — CP-05 cross-repository closure audit

See [AUDIT_CP-05_2026-12-30.md](AUDIT_CP-05_2026-12-30.md) for the evidence-backed closure matrix. Stage 00 and Stage 03 are closed for their defined deliverables only. Stage 01/02/06/10 remain partial; Stage 04/05 are blocked; Stage 07–09 and 11–12 are planned; Stage 13 is not started. Drive search identified a separate SEER-PPE manuscript, not the SRAC-PPE full manuscript; no Drive file was modified. The registered protocol remains frozen. Title/scope reconciliation is required because the working title implies domain shift more broadly than the one-site registered design can establish. Project remains NOT SUBMISSION-READY.


## 2026-12-31 — CP-06 and Alternative C acquisition blocker

The original worker-level Stage 04 remains BLOCKED on permissioned site access, ethics determination, capture-frame provenance and quota feasibility. The registered Stage 03 v1.0 remains frozen and unchanged.

Alternative C is a separate image/object-level calibration and selective-prediction study. Its Stage 04-R candidate-source metadata and export readiness are verified, but import into the connected Roboflow workspace is BLOCKED by the 10,000-image hard limit. The [workspace capacity audit](stage04/WORKSPACE_CAPACITY_AUDIT_2026-12-31.md) found 11,461 searchable Source records and metadata-level duplicate candidates among ALTAYYAR copies. The copies have distinct Source IDs; exact pixel/byte identity is not established. No deletion is authorized or performed.

**Preferred next action for Alternative C:** connect a separate Roboflow workspace with adequate quota, then import the two pinned versions and complete archive-level integrity, annotation and source-overlap checks. Do not begin confirmatory inference or calibration until a prospective Alternative C protocol is frozen. Alternative C does not close or amend the original worker-level Stage 04.
