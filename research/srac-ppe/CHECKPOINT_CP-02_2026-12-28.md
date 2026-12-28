# SRAC-PPE — Checkpoint CP-02

**Checkpoint date:** 28 December 2026  
**Checkpoint label:** Related Work / Research Gap v1.0 recorded; empirical validation remains open  
**Roadmap:** [ROADMAP_MASTER_2026-12-28.md](ROADMAP_MASTER_2026-12-28.md)  
**Previous main-branch HEAD before checkpoint files:** `d8c4472a476b651247e033ff00c5e3e114e7bd93`  
**Repository:** `EZZALDEEN049/Y-PPE-Detection-RFDETR`

## 1. Purpose of this checkpoint

This checkpoint preserves the research state reached before beginning the next execution stage. It is a stable reference for future sessions and collaborators. It does not certify the paper as empirically validated or ready for submission.

## 2. Work recorded by this checkpoint

### Project, model and data
- The SRAC-PPE project hub and canonical status records are maintained in the repository.
- Frozen starting model: RF-DETR Small, original 17-class model. It must not be conflated with the separate harmonized nine-class Y-PPE archive.
- A 48-image hosted-inference probe was completed on a public cross-dataset sample. It is image-level exploratory evidence only.
- The inspected Y-PPE archive contains 1,778 images across train/validation/test. The harmonized nine-class test partition contains 14 no-helmet object annotations in 12 images; these are not independent, adjudicated worker-level violations.
- Dataset scene-overlap, source provenance and code audits have been documented. The original archive remains immutable; local research patches must not be described as having modified the distributed archive unless that migration is verified.
- Local prototype tests and synthetic smoke tests have been reported in project records. They do not establish model accuracy, field validity or risk-control performance.

### Author prior-work audit
- An initial audit of author-associated publications and an author-overlap matrix are recorded.
- The provisional Results in Engineering record still requires independent DOI/Crossref verification, full byline and online-first date.
- No journal quartile is inferred for conference proceedings or from a journal name alone.

### Literature and novelty
- Added the manuscript-oriented Related Work / Research Gap draft v1.0.
- Added the claim-to-evidence matrix and dated literature screening log.
- The review identifies substantial overlap with worker-level uncertainty-aware PPE assessment (TCSS-Net), selective verification (Sentry–Judge), calibrated person-crop PPE classification, cross-site construction/PPE detection, context-aware PPE reasoning and general finite-sample risk control.
- The novelty boundary is narrowed to a potential PPE-specific application/evaluation of finite-sample worker-level false-clearance and uncontained-violation risk, with missed-worker accounting, runtime-policy/ground-truth separation, independent target-domain violation sampling and explicit no-feasible-threshold handling.
- This is a provisional application/evaluation gap, not a new general-purpose risk-control theorem.
- The literature search is targeted, not a PRISMA review or exhaustive Scopus/Web of Science search. The Sentry–Judge correction notice must be checked against the corrected article before relying on its numerical metrics.

### Statistical protocol
- The protocol is a draft and has not been preregistered.
- Standard Clopper–Pearson/Bonferroni bounds require the stated independent-binomial sampling assumptions and target calibration/test exchangeability. They do not guarantee arbitrary unseen-site risk.
- The current planning setup uses two risk families, nine fixed thresholds and family-wise delta 0.05. At an FC target of 0.05, the calculator gives 115 independent violation units for zero observed FC errors or 159 for one observed FC error. These are conditional planning counts, not image counts or empirical results.

## 3. Current stage position

| Stage | Name | CP-02 status |
|---|---|---|
| 00 | Project governance and versioning | VERIFIED; maintenance ongoing |
| 01 | Prior-work, data/model and software provenance audit | PARTIAL |
| 02 | Related Work, competitor analysis and Research Gap | DRAFT COMPLETE; final verification pending |
| 03 | Research questions, estimands and preregistered protocol | DRAFT; NOT PREREGISTERED — NEXT |
| 04 | Target-domain data acquisition and provenance | BLOCKED |
| 05 | Worker-level ground truth and adjudication | BLOCKED |
| 06 | Canonical inference and worker-level pipeline | PARTIAL; end-to-end validation pending |
| 07 | Calibration and competitive baselines | PLANNED |
| 08 | Confirmatory independent evaluation | BLOCKED |
| 09 | Statistical analysis, robustness and ablations | PLANNED |
| 10 | Full manuscript integration | PARTIAL |
| 11 | Independent internal peer review | PLANNED |
| 12 | Journal selection and compliance | PLANNED |
| 13 | Final submission-readiness gate | NOT STARTED |

## 4. Open blockers that must not be hidden

1. Permissioned independent target-domain/site data with verified acquisition-group provenance.
2. Training-source overlap audit and target-domain independence.
3. Complete worker inventory, including missed workers, with independently adjudicated PPE wearing state and mandate context.
4. Canonical migration and end-to-end testing of policy/ground-truth separation and revised risk definitions.
5. Preregistered risk protocol and valid calibration/test design.
6. Sufficient independent violation units for the prespecified risk tolerances.
7. Frozen, fair baselines and an independent final test.
8. Full manuscript, independent review, journal-specific compliance and final submission package.

## 5. Immediate next step

Begin **Stage 03 — Research question, estimands, hypotheses and preregistered protocol** using the current [EXPERIMENT_PROTOCOL.md](EXPERIMENT_PROTOCOL.md), [RELATED_WORK_AND_RESEARCH_GAP_v1.0_2026-12-28.md](RELATED_WORK_AND_RESEARCH_GAP_v1.0_2026-12-28.md), and [CLAIM_EVIDENCE_MATRIX_v1.0_2026-12-28.csv](CLAIM_EVIDENCE_MATRIX_v1.0_2026-12-28.csv).

The first deliverable should be a frozen protocol/analysis-plan draft that resolves the independent sampling unit, primary estimands, risk tolerances, target population, threshold grid, multiplicity, shift assumptions, baselines and final-test isolation. Do not use final-test labels to choose any of these.

## 6. Integrity statement

At CP-02, no independent worker-level SRAC-PPE risk result has been produced. The project lifecycle remains:

**EXPERIMENTAL VALIDATION PREPARATION — NOT SUBMISSION-READY.**

**Master tracker:** [GitHub Issue #20](https://github.com/EZZALDEEN049/Y-PPE-Detection-RFDETR/issues/20)
