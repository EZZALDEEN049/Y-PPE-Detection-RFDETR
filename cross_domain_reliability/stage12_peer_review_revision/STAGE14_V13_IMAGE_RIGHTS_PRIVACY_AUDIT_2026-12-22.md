# Stage 14 V13 — Image Rights and Privacy Documentary Audit
**Date:** 22 December 2026 (UTC+3)  
**Manuscript:** *Cross-Domain Reliability of YOLO11m for Safety-Critical PPE Monitoring: A Multi-Seed Bidirectional Evaluation*  
**Submission:** RINENG-D-26-23702 — Results in Engineering  
**Repository:** EZZALDEEN049/Y-PPE-Detection-RFDETR  
**Audit branch:** revision/stage14  
**Disposition:** PARTIAL DOCUMENTARY CLOSURE; PUBLIC IMAGE RELEASE / UNCONDITIONAL SUBMISSION HOLD

## 1. Scope and non-destructive method
This is a read-only documentary audit of the existing GitHub project records. It does not alter source images, labels, splits, model checkpoints, metrics, or the manuscript's experimental results. It distinguishes permission to analyse data, permission to process/store data, permission to publish aggregate findings, and permission to redistribute source photographs. These are not interchangeable.

The adopted manuscript identity and title were verified in `paper_draft/MANUSCRIPT_STAGE14_G06_V07_2026-12-15.md`. The V12 reference branch and Stage 14 closeout records were also inspected. No independent legal opinion, institutional determination, or new consent record was created.

## 2. Evidence reviewed
1. `paper_draft/MANUSCRIPT_STAGE14_G06_V07_2026-12-15.md` — Sections 2.2 and Declarations; source descriptions, image governance, dataset licenses, and publication limitations.
2. `cross_domain_reliability/stage12_peer_review_revision/STAGE14_V07_AUTHOR_DECLARATION_CARRYFORWARD_AND_90P_READINESS_2026-12-15.md` — author-approved carry-forward of baseline declarations and explicit statement that ethics/consent and image redistribution rights remain documentary gates.
3. `cross_domain_reliability/stage12_peer_review_revision/STAGE14_SUBMISSION_QA_GATE_ASSESSMENT_2026-12-16.md` — ethics, consent, image rights, and licensing gate marked OPEN.
4. `cross_domain_reliability/stage12_peer_review_revision/STAGE14_V12_PRIOR_CLOSURE_RECONCILIATION_2026-12-17.md` — confirms the distinction between prior work and missing documentary proof.
5. `cross_domain_reliability/stage12_peer_review_revision/STAGE12DR2_SOURCE_VERIFICATION.md` and `STAGE12DR2_PUBLIC_IMPORT_ATTRIBUTION.md` — Y-PPE source-platform CC BY 4.0 marker, author confirmation recorded for a public staging import, and the express limitation that a license marker does not independently prove all underlying image rights or privacy permissions.
6. `cross_domain_reliability/stage12_peer_review_revision/stage14_v08/DATA_USE_NOTE.md` — explicitly says that the project license notice or staging decision alone cannot establish redistribution rights or consent of identifiable people; no photographs are released by that revision package.
7. `cross_domain_reliability/stage4_5_label_completeness/Stage4_5_conservative_adjudication_decision_2026-09-20.md` — final image-level conservative filter and the critical unmatched source annotation relationship `Child` vs `Persons`.
8. `cross_domain_reliability/stage2_data_audit/results/Construction-PPE_source_record_2026-09-19.md` — official Ultralytics source metadata, version 1.0.0 and AGPL-3.0; this is a source record, not a recovered copy of the original archive's embedded license notice.

## 3. Source-by-source rights assessment

### 3.1 Y-PPE-h9-v2
**Documented facts**
- The manuscript describes the primary Y-PPE images as routine field-monitoring material from Yemeni development-project environments, obtained in the researcher's professional safety-monitoring context and coordinated with the Social Fund for Development and partner civil-society organizations.
- The public Roboflow Universe project declares CC BY 4.0.
- The Stage 12D-R2 public-import record states that the author confirmed redistribution rights for the specific public staging import and records source attribution and changes.
- The manuscript and author declaration explicitly do not identify a separate institutional approval identifier specifically authorizing public redistribution of the original primary field photographs.
- The source-platform license marker is not independent proof of chain of title for every photograph or third-party contributor.

**Disposition**
- Analysis and reporting of the existing study are supported by the author's recorded source-use account and project history, subject to applicable institutional and privacy obligations.
- The public platform's CC BY 4.0 declaration and the author's recorded confirmation are relevant evidence, but they do not establish independent documentary authorization from every project/data owner or photographer.
- **Redistribution of original Y-PPE photographs: NOT CLEARED by the records reviewed.**
- **Publication of aggregate, non-identifying numerical results and original plots/diagrams:** no source photographs are embedded in the six-figure manuscript package; this is materially lower-risk than photo redistribution, but residual disclosure risk and institutional requirements still require author confirmation.

### 3.2 Construction-PPE v1.0.0
**Documented facts**
- The source record identifies Ultralytics Construction-PPE v1.0.0 and AGPL-3.0.
- The manuscript states that the original byte-identical archive is currently unavailable for rechecking its embedded notice and that separate third-party rights cannot be independently rechecked.
- The mutable upstream archive was not accepted as a substitute for the historical frozen archive.

**Disposition**
- Preserve source attribution and the AGPL-3.0 source statement as documented.
- Do not infer that every image in the historical archive has identical rights solely from the source-level AGPL label.
- **Independent verification of the original embedded license notice and third-party image rights: OPEN.**
- No source photographs are included in the current manuscript figure package.

## 4. Privacy and the Child/PERSON issue

### 4.1 What the records establish
- The manuscript states that geographic and personal metadata were removed before analysis.
- The original Y-PPE ontology included a `Child` class, and the final Stage 4.5 structural audit identifies `Child` versus `Persons` as a critical unmatched annotation relationship.
- The final conservative Stage 4.5 rule excludes an entire image when a critical unmatched source annotation is detected; the final nine-class harmonized ontology does not retain `Child` as a model class.
- The revision's six manuscript figures are original plots/diagrams and do not reproduce source dataset photographs.
- The Stage 14 v08 data-use note states that no photographs are released in the revision package; private image records remain outside the public repository.

### 4.2 What the records do not establish
- The records inspected do not provide a complete per-image list/count of all source images containing a `Child` annotation, nor a person-level age determination.
- A `Child` annotation is a dataset label, not proof of a unique child, age, identity, or legal status.
- Removal of personal/geographic metadata does not prove that faces, uniforms, site context, signs, or other visual features cannot identify a person or location.
- The reviewed records do not contain a formal ethics approval, exemption, or institutional determination identifier.
- The reviewed records do not contain a complete consent/guardian-consent register or a documentary determination that such consent was unnecessary for this secondary research and intended dissemination.

### 4.3 Privacy disposition
- **No source photographs are to be included in the public manuscript/supplementary release or public code/data archive unless a separate rights and privacy review explicitly clears them.**
- Continue to exclude original photographs, face crops, raw image URLs, direct source identifiers, and person-level records from public supplements and Zenodo.
- The retained nine-class study ontology excludes the `Child` class; images flagged by the final critical-unmatched rule are excluded as whole images. Do not state that all images depicting minors are absent unless a complete image-level audit proves that stronger claim.
- The manuscript may accurately state metadata removal and non-release of photographs. It must not claim complete anonymization or confirmed absence of minors without supporting evidence.
- **Residual identifiability/ethics determination: OPEN.**

## 5. What can be closed now
The following documentary tasks can be marked closed within the exact evidence scope:
1. Correctly identify the current manuscript and source datasets.
2. Preserve the source attribution records for both datasets.
3. Carry forward the documented Y-PPE CC BY 4.0 platform declaration and Construction-PPE AGPL-3.0 source declaration without overextending their scope.
4. Confirm that the current manuscript figures are original plots/diagrams and do not reproduce source dataset photographs.
5. Confirm that the current Stage 14 public revision package does not release source photographs or private image records.
6. Confirm that `Child` is not a retained target class in the final nine-class harmonized ontology and that the Stage 4.5 conservative rule excludes images flagged for critical unmatched `Child` annotations.

These closures are documentary/scope controls only. They do not establish legal title, institutional ethics approval, participant consent, complete anonymization, or permission to redistribute source photographs.

## 6. Evidence still required for full clearance
1. A written source/data-owner or project-authority document defining permission to use the primary field images for research and publish aggregate findings; if original photographs are ever to be redistributed, the document must explicitly cover public redistribution.
2. A written institutional determination from the competent Taiz University research-ethics/research-governance authority stating whether the secondary analysis requires review, is exempt, or is otherwise permissible. Do not invent an approval number or retrospectively claim an exemption.
3. A privacy assessment confirming whether people are identifiable in retained source images and whether any image-level material will be disclosed. If consent/guardian consent is required, the appropriate documentary basis must be supplied; if not required, retain the formal determination.
4. For Construction-PPE, recover the exact historical source archive or authoritative license/notice evidence for the frozen v1.0.0 release and preserve all required attribution and notices.
5. A signed author confirmation that the current release contains no source photographs, direct identifiers, raw URLs, or person-level data, and that aggregate outputs have been reviewed for disclosure risk.

## 7. Final gate decision
| Gate | Status |
|---|---|
| Manuscript identity and source attribution | CLOSED |
| Dataset license statements carried forward accurately | CLOSED WITH SCOPE LIMITS |
| No photographs in current six-figure manuscript package | CLOSED |
| No photographs/person-level records in Stage 14 public revision package | CLOSED FOR THE AUDITED PACKAGE ONLY |
| Child not retained as a harmonized model class | CLOSED |
| Critical-unmatched Child image exclusion rule | CLOSED AS DOCUMENTED |
| Original-image redistribution rights | OPEN |
| Institutional ethics determination / consent basis | OPEN |
| Complete image identifiability assessment | OPEN |
| Construction-PPE historical embedded license / third-party rights | OPEN |

**Overall disposition: PARTIAL DOCUMENTARY CLOSURE — HOLD.** The current manuscript package can proceed through scientific/editorial revision without redistributing source photographs, but unconditional submission clearance is not granted until the institutional ethics/privacy determination and the source-rights basis for the actual use and publication of the underlying data are documented. Public redistribution of source images remains prohibited by this audit unless separately cleared.

No images, annotations, splits, model checkpoints, metrics, or manuscript results were changed. No training or inference was run.
