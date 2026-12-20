# V36-D — Executed manuscript correction log
Date: 2026-12-21
Branch: `research/v30-progressive-xai-2026-11-22`

## Source documents reconciled
1. Canonical SEER-PPE Markdown manuscript: `research/seer-ppe/MANUSCRIPT_MASTER.md`.
2. Google Drive document: `Automation in Construction - Manuscript - FINAL` (native Google Doc, modified 2026-10-09), Declarations paragraph "Ethics and image governance".
3. Google Drive source import: `PPE Stage12 manuscript and submission sources - editorial source import 2026-10-21`, ethics/image governance sections.
4. Stage12E archive: `Stage12E_PRIVATE_full_dataset_split_similarity_2026-12-09_v02.zip` and its report/status files.

## Corrections committed to canonical manuscript

### D-01 — Ethics and image-governance disclosure
Replaced the stale instruction "author confirmation required before submission" with a bounded disclosure consistent with the earlier *Automation in Construction* manuscript:
- routine field-monitoring image context and subsequent curation;
- professional safety-monitoring context;
- removal of geographic and personal metadata before analysis;
- decision-support rather than punitive-surveillance framing;
- reported alignment with Taiz University responsible-research guidance;
- explicit absence of a formal ethics approval identifier and separate participant-consent record in available materials;
- no claim of approval, exemption, waiver or documented informed consent;
- CC BY 4.0 platform declaration not treated as independent third-party redistribution authorization;
- public redistribution of identifiable or rights-unresolved images restricted pending a valid consent/permission/anonymization basis.

**Verification:** fetched the file after commit and confirmed the new paragraph exists and the old "author confirmation required before submission" wording is absent from the ethics paragraph.

### D-02 — Title aligned with measured study
Changed title to:
`SEER-PPE: Perturbation-Based Sensitivity and Cross-Resolution Analysis of a Fixed RF-DETR PPE Detector`

This retains the project acronym while foregrounding the empirically measured endpoints rather than suggesting a validated routing intervention.

### D-03 — Abstract corrected
The abstract now explicitly:
- distinguishes image-level detections from worker-level compliance;
- reports the ten target instances as drawn from eight development-exposed images;
- describes A5/A6 as exploratory target-selection configurations;
- states that random ordering frequently matched or exceeded saliency;
- explicitly rejects routing-policy superiority;
- frames the cross-resolution result as moderate and target-dependent spatial agreement.

### D-04 — Introduction contribution boundary corrected
The introduction now identifies two primary empirical components (current-reference image-level detector evaluation and target-specific perturbation/cross-resolution analysis). A5/A6 target selection is explicitly secondary and exploratory, not a validated policy or evidence of human-review efficacy.

## Stage12E determination
The Stage12E archive is not crosswalked to the SEER-PPE manuscript's 2,327 original / 2,288 Clean17 / 459 Validation image lineage. Stage12E's Y-PPE-h9-v2 comprises 1,778 images. No stable image-ID/hash crosswalk was found. Stage12E findings remain a separate audit and are not inserted into the paper as cohort contamination evidence.

## Current gate status
| Gate | Status | Evidence / remaining condition |
|---|---|---|
| Ethics disclosure wording | **CLOSED — disclosure text only** | Reconciled with prior paper; no formal approval or consent is claimed |
| Individual consent / image release rights | **OPEN** | Must establish if identifiable imagery will be redistributed and confirm applicable permissions |
| Stage12E cohort relevance | **NOT ESTABLISHED** | Requires stable ID/hash crosswalk; no manuscript contamination claim |
| Scientific claim boundary | **CORRECTED IN TITLE/ABSTRACT/INTRODUCTION** | Full-body terminology sweep still required |
| eSmarTA primary metadata | **OPEN** | Need IEEE Xplore final record or final published PDFs |
| Supplementary package | **OPEN** | Need canonical manifest and cross-reference/figure audit |
| Array detailed Guide for Authors | **OPEN** | Current official detailed guide not directly retrieved in this pass |
| Final DOCX/PDF rendering | **NOT STARTED** | Must follow content freeze and journal guide reconciliation |

## Commits
- Ethics disclosure: `74c68a1a1344796c31b796597664414a77864387`
- Title and abstract: `11d6f70a101188f7384ea9cb8e611e5a5a00b2c9`
- Introduction contribution boundary: `fdb4df5502b21efd4367496b62a8797f44cdf084`

## Decision
V36-B is partially closed by evidence recovery and controlled edits. The manuscript is improved but **not submission-ready**. No scientific data, model, annotations, images, metrics or experimental results were changed. No new model calls were made.
