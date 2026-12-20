# V36-G — Final Scientific Consistency Audit & Document Rebuild
Date: 2026-12-21
Branch: `research/v30-progressive-xai-2026-11-22`
Disposition: **AUDIT IN PROGRESS / NO-GO FOR SUBMISSION**

## 1. Controlling sources
- Main manuscript current blob: `d5ecdf27df6aed2222715d2596c4dd799bcd64b1`
- S2 current blob: `f58155e66b51d31e97626397eb8352120bf23b28`
- Official Array guide crosswalk: `36c220abb5f4bd87815c2aa1a05f7c1c8af9d03c`
- Previous build result: `011c93537f4b6ff1cfaedbbd7ef192c45b033b7e` (stale; source blobs predate the V42-C1 insertion)
- Supplement master index: `a4cbf2b5852399d8d732d5cb302466d0e8f6c10f` (stale after S2.13 insertion)

## 2. Completed audit actions
- Re-fetched current main manuscript and S2 from the research branch.
- Confirmed Results subsection 3.8 and Discussion integration paragraph exist in the current manuscript.
- Confirmed S2.13 exists in the current supplementary source.
- Confirmed the primary abstract still reports the 45/48 estimable-target cross-resolution result and the existing gray/blur rank comparison; it does not promote the post hoc residual to a primary endpoint.
- Confirmed the primary 48-target missingness accounting remains present, including T05, T30 and T47 as ambiguous/undefined.
- Confirmed the old build manifest predates the two updated source blobs and cannot certify the current package.
- Inspected the official Array guide crosswalk. It identifies further formatting/release requirements beyond the V42-C1 insertion.

## 3. Scientific consistency findings
| Item | Status | Finding |
|---|---|---|
| Primary cross-resolution endpoint | PASS | Retained; no changes to 45/48, mean rho, tau-b or top-four overlap |
| Historical 10-target cohort vs 48-target extension | PASS | Kept distinct; no pooling |
| V42-C1 secondary endpoint | PASS — integrated | Post hoc raw-score residual described as exploratory, not causal/additivity proof |
| V42-C1 denominators and paired analysis | PASS at source-record level | Manuscript and S2 use audit-record aggregate values; new build must preserve them |
| Abstract | PASS pending recount | Secondary residual intentionally not promoted to primary abstract result |
| Missing/ambiguous targets | PASS | Three undefined targets retained |
| AUC and deletion-floor caveat | PASS | Existing qualification retained |
| A5/A6 and comparative-method claims | PASS subject to full proof | No new superiority claims introduced |
| References [3]/[4] | OPEN | IEEE author-profile listing corroborates the titles but individual publisher records/DOI pagination remain unverified |
| S2.13 table cross-check | OPEN | Current insertion transcribed aggregate values from V42-C1 audit report; exact row-by-row independent JSON/script crosswalk not newly executed and must not be claimed |

## 4. Array format and document rebuild blockers
The official guide crosswalk requires:
1. Final single-column editable DOCX built from the current V43-06A source, not the old V43-05B author-year DOCX.
2. Re-check the 24-reference list against Array's exact style, including LTWA journal abbreviations, dataset marker and software citation.
3. Editable equations, variables, numbering and cross-references.
4. Editable tables, consecutive numbering, captions/notes, no prohibited vertical rules/shading.
5. Four separate main artwork PDFs and ten separate S1 artwork PDFs, with captions, order and font/legibility inspection.
6. Rebuild S1 and S2 from current source; update S2 page count, table count and index after adding S2.13.
7. Rebuild Highlights as a separate editable file and refresh title page/cover letter only where affected by final metadata.
8. Refresh build manifest with exact source blob SHAs and output hashes; old manifest and master index are stale.

No new DOCX/PDF is certified as generated in this audit. The old 19-page main PDF / 9-page S2 counts must not be reused as current values.

## 5. Critical release blockers that document formatting cannot close
- Institutional ethics determination/approval/exemption or documented non-applicability for the original collection and secondary analysis is not in the inspected evidence.
- Source-specific rights for external images, cloud processing, derivative maps, publication and any redistribution remain incompletely documented.
- Case C/PWP rights chain remains unresolved.
- Child-labelled annotations (31 boxes across 22 images) require privacy and consent-basis assessment; labels do not establish 31 distinct children or verified ages.
- Roboflow account-specific processing/retention/deletion terms have not been inspected.
- Zenodo deposited bytes, inventory, privacy and file-level licence scope remain unverified.
- Author final proof and declarations tool/portal approvals remain outstanding.

## 6. Build policy
No research experiment, model inference, retraining, Test access, image relabeling or source-data modification is authorized or required for V36-G. Rebuilding documents is a deterministic publication-formatting task only.

Do not remove internal release-gate warnings from the manuscript until the underlying ethics, rights and archive evidence has been resolved. Do not label a DOCX/PDF submission-ready while these critical gates remain open.

## 7. Current decision
- Scientific integration of V42-C1: **PASS**.
- Final scientific/document consistency audit: **IN PROGRESS**.
- Fresh editable DOCX/PDF rebuild: **NOT YET CERTIFIED**.
- Visual proof: **NOT DONE**.
- Submission: **NO-GO**.
