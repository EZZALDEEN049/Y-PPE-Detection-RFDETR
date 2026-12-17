# Stage 14 — V12 current working status
Date: 17 December 2026 (UTC+3)
Manuscript: RINENG-D-26-23702
Journal: Results in Engineering
Branch: `revision/stage14`
Branch HEAD is the latest commit on `revision/stage14`; verify the live ref before resuming.

## Controlling objective
Complete the reviewer revision and prepare a defensible resubmission package using the accumulated project evidence. Do not repeat work packages already closed. Do not reopen the previously handled SFD/project-coordination matter. Do not upgrade partial or unperformed experiments to complete.

## Current candidate artifacts
| Component | Current candidate | Drive file |
|---|---|---|
| Manuscript | G06 V12 clean DOCX/PDF, 32 pages, 863 line labels | [DOCX](https://docs.google.com/document/d/19TcvpjgwaTBjj0wG70WCZ665VyyuZfOZ/edit) · [PDF](https://drive.google.com/file/d/1guAW37vUojHiLTo3cR6BtsRxz4KbmUCm/view) |
| Reviewer response | G07 V08.1 corrected DOCX/PDF, 12 pages | [DOCX](https://docs.google.com/document/d/13FfqUa6a3-FEtdWXS0tAjkC5gAM3IauN/edit) · [PDF](https://drive.google.com/file/d/1bhQFMlgpzsC2TpNCFVC0LJSNswR3Z_iH/view) |
| Supplement | G06 Supplementary Methods V08.1 clean DOCX/PDF, 15 pages | [DOCX](https://docs.google.com/document/d/1EwdoHYMdRCPjc5txScHrjhTi23M3yfck/edit) · [PDF](https://drive.google.com/file/d/1DBfkWEjrqiHNE7aNICCaFZjifR72Cx2I/view) |
| Candidate folder | V12 candidate artifacts | [Drive folder](https://drive.google.com/drive/folders/19DRqLfrzxAT4OYM4OzajM6PcQ_VAwAqR) |

## Verified work — preserve; do not repeat
- S14/S15: independent reproduction CLOSED. Twelve original NPZ archives and original validation inputs were recovered; all twelve validator macro AP50:95 values reconstructed within 1e-10; 500 paired draws regenerated; Tables S14/S15 and Matched_draws.csv reproduced.
- Frozen h9-v2 archive integrity: CLOSED in the earlier audit; 6,193 archive entries passed CRC and dataset manifests, images, labels, annotations, and 54 dataset/split/class counts were verified. Do not rerun absent a concrete contradiction.
- V12 manuscript integration: S14/S15 methods/results and limitations integrated into §3.6.1 and Discussion/Limitations.
- Supplement integration: S14, Table S14, S15, and Table S15 present in V08.1.
- Reviewer response: all 13 formal IDs R1.1–R1.5 and R2.1–R2.8 present.
- Numeric anchors: 50 page/line ranges checked against the rendered V12 PDF; known page-span errors corrected in V08.1.
- Semantic response crosswalk: all 13 comments compared with the actual V12 manuscript and V08.1 supplement; no material contradiction identified within the audit scope.
- Clean candidate checksums: 21 files (six manuscript/response/supplement files, 12 figure PNG/PDF assets, and three S14/S15 outputs) recorded from Google Drive metadata in `STAGE14_V12_CLEAN_CANDIDATE_SHA256SUMS_2026-12-17.txt`.
- V12 manuscript structural QA: six embedded figures matched to source PNGs (SSIM 0.9971–0.9992); captions and callouts found; references sequential 1–31; no tracked insertions/deletions or comments in clean derivatives.

## Reviewer dispositions — do not inflate
| Disposition | Reviewer items |
|---|---|
| Closed within evidence limits | R1.1, R1.2, R1.3, R1.5, R2.1, R2.3, R2.7 |
| Partial / experimentally unfulfilled | R1.4, R2.2, R2.4, R2.5, R2.6, R2.8 |

R2.2 remains experimentally unfulfilled: no protocol-matched RF-DETR Small comparison. R2.5 lacks a controlled training/data intervention. R2.8 lacks a separate standard-augmentation training control. R1.4/R2.6 do not establish causal mechanisms. R2.4 retains sparse external support. These dispositions are explicit in both manuscript and response.

## Author-controlled scope
- The previously handled SFD/project-coordination matter is CLOSED BY PRIOR PROJECT DECISION and must not be reopened.
- Carry forward the original ethics/image-governance declaration unchanged.
- No new SFD contact, permission request, ethics application, or institutional follow-up is authorized for this revision.
- Do not invent ethics approval, exemption, consent, permission, ownership, or license scope.
- This scope decision does not retrospectively certify a new legal instrument.

## Remaining release gates
1. **Figure PDF/PNG visual equivalence:** hashes for both formats are recorded, but separate PDF-to-PNG visual equivalence is still OPEN. Do not infer it from checksums.
2. **Journal-specific instructions:** official Results in Engineering journal page and Editorial Manager portal located, but the current Guide for Authors content and account-specific revision file inventory were not retrieved. Exact item types, required declarations/forms, and any tracked-changes requirement remain unverified.
3. **Exact package approval:** author approval of this precise V12/V08.1 clean artifact set is not recorded.
4. **Editorial Manager:** no revision upload, file designation, compiled PDF generation, or post-upload verification has been performed.
5. **Final release:** no immutable final tag/release or final approved submission checksum manifest has been created. The existing clean manifest is explicitly a candidate integrity manifest.

## Immediate next actions
1. Finish the remaining non-destructive figure PDF/PNG comparison if the stored formats can be rendered/read side by side; otherwise record it as unresolved rather than asserting equivalence.
2. Re-open the journal's current Guide for Authors from the journal homepage and, with the author controlling the login, inspect the live revision item-type list. Do not infer file types from generic Elsevier instructions.
3. Once the exact item types are known, assemble the final upload inventory from the current clean files and required declarations only; do not include stale candidate duplicates.
4. Obtain author approval of the exact clean manuscript, response, supplement, and figure set.
5. Only after approval, freeze the final file inventory, create the immutable release/tag and final SHA-256 manifest, then complete the Editorial Manager revision and approve the compiled PDF.

## Key project records
- `STAGE14_V12_RECOVERY_AND_S14_S15_REPRODUCTION_REPORT_2026-12-17.md`
- `STAGE14_V12_V08_LINE_ANCHOR_AUDIT_2026-12-17.md`
- `STAGE14_V12_V08_1_SEMANTIC_RESPONSE_CROSSWALK_2026-12-17.md`
- `STAGE14_V12_CLEAN_CANDIDATE_SHA256SUMS_2026-12-17.txt`
- `STAGE14_G06_FIGURE_COMMENT_AND_VISUAL_QA_REGISTER_2026-12-17.md`
- `STAGE14_AUTHOR_SCOPE_DECISION_ETHICS_2026-12-17.md`
- `STAGE14_PERMANENT_REVIEWER_CLOSURE_REGISTER_2026-12-16.md`

## Official journal workflow references checked
- Results in Engineering journal page: https://www.sciencedirectelsevier.com/journal/Results-in-Engineering
- Results in Engineering Editorial Manager: https://editorialmanager.sciencedirectelsevier.com/submit-paper/Results-in-Engineering
- Elsevier file upload/classification guidance (last updated 6 Dec 2026): https://www.elsevier.support/publishing/answer/how-do-i-upload-and-organize-my-submission-files-in-editorial-manager
- Elsevier file preparation guidance (last updated 9 Dec 2026): https://www.elsevier.support/publishing/answer/how-do-i-prepare-my-files-for-submission-in-editorial-manager

**Overall status: CANDIDATE PACKAGE ASSEMBLED AND CONTENT-CROSS-CHECKED; NOT YET AUTHOR-APPROVED OR SUBMISSION-RELEASED.**
## Drive staging folder assembled — 17 December 2026
A separate clean staging folder was created under the V12 candidate folder: [V12 clean submission staging](https://drive.google.com/drive/folders/1tI2l0NGuGvNRTo3nIEWfPO7A-IxNQXlf). It contains exactly 18 copied files: the six clean manuscript/response/supplement DOCX/PDF files and the twelve figure PNG/PDF assets. All 18 copies were read back through Google Drive metadata; their SHA-256 values match the source values in `STAGE14_V12_CLEAN_CANDIDATE_SHA256SUMS_2026-12-17.txt`. The copies did not alter the original source files. The three S14/S15 CSV outputs remain preserved in the broader V12 candidate folder and GitHub manifest, but are not included in this 18-file journal-upload staging folder.

This is a clean staging set only. It does not yet assign Editorial Manager item types, replace previous revision files in the portal, establish PDF/PNG visual equivalence, or constitute author approval/final release.
## Update — figure visual audit and journal portal verification (17 December 2026)
- Six standalone PDF figures were rendered and visually compared with their paired PNG assets. Each PDF is one page; all six expected figure contents are present with no gross clipping or missing component observed. The content-level PDF/PNG correspondence is recorded PASS. SSIM values ranged 0.9271–0.9663 after resizing PDF renders to PNG dimensions; these are not pixel-equivalence claims. Full metrics and method: `STAGE14_V12_FIGURE_PDF_PNG_VISUAL_AUDIT_2026-12-17.md`.
- The active journal portal URL previously recorded in the project (`https://editorialmanager.sciencedirectelsevier.com/submit-paper/Results-in-Engineering`) was opened and shows the Results in Engineering Editorial Manager login page with Author Login and ORCID login. No authenticated session or revision task was accessed.
- A different legacy portal URL (`https://www.editorialmanager.com/rineng/default.aspx`) displays a warning that the site is under development and not to use it for live manuscript submission. Do not use that legacy URL for the revision. Prefer the current portal link from the journal's own homepage or decision email.
- The official journal homepage links to a Guide for Authors, but the linked guide content could not be retrieved by the web reader. Therefore the exact journal-specific required file types, highlights/graphical abstract requirements, and revision checklist remain UNVERIFIED. Do not infer requirements from other Elsevier journals.
- Elsevier general Editorial Manager guidance (updated 6 Dec and 9 Dec 2026) says revision users must review carried-forward files, replace the prior manuscript, classify each file using the journal-configured Item Type list, complete required file metadata, and check the compiled PDF. It also states that tracked-changes files are journal/decision-letter dependent. These are general instructions, not RINENG-specific item-type evidence.
- Drive search did not locate a distinct V12 highlights file, graphical abstract, cover letter, or tracked-changes manuscript in the queried project materials. This is a search result, not proof that the journal requires or does not require those items.
- The current V12 manuscript text contains Funding, Competing interests, Author contributions, Ethics and image governance, Data and Code Availability, and a Declaration of generative AI section. The existing declaration must be preserved; no historical AI model/version should be invented.

### Updated remaining gates
1. Authenticated inspection of the actual RINENG revision task and its exact file/item-type checklist — OPEN.
2. Exact author-approved final package — OPEN.
3. Final immutable release/tag and final submission checksum manifest — OPEN.
4. Upload, item-type assignment, compiled Editorial Manager PDF inspection, and final approval — OPEN.
5. Ethics/SFD follow-up is not an active task under the author's later scope decision; carry forward the manuscript declaration unchanged and do not reopen that matter.

## Update — Zenodo V12 packages published (17 December 2026)

The supplied five-page Zenodo PDF was inspected. It confirms that the V12 numerical package is published as **v4 [Dataset]**, DOI https://doi.org/10.5281/zenodo.25349411, and the V12 code-support package is published as **v3 [Software]**, DOI https://doi.org/10.5281/zenodo.25345636. Both versions belong to the same Zenodo version history and share the all-versions Concept DOI https://doi.org/10.5281/zenodo.23550611. They are not separate Zenodo records with independent Concept DOIs.

### Manuscript DOI insertion map
- Data Availability → https://doi.org/10.5281/zenodo.25349411
- Code Availability → https://doi.org/10.5281/zenodo.25345636
- All-versions DOI (only where citation to the latest record version is intended) → https://doi.org/10.5281/zenodo.23550611

The uploaded PDF verifies publication metadata, resource types, creator display, licence display, and file names. It does not independently verify the public ZIP files' SHA-256 after publication. The package SHA-256 values in the pre-deposition audit remain recorded as staged-package digests pending a fresh public download/re-hash if binary identity is required.

**Manuscript/response editing status:** DOI values are now recorded for insertion. The official V12 manuscript, reviewer response, and supplementary files have NOT been edited by this update. After DOI insertion, regenerate the affected PDFs and recompute the candidate/final SHA-256 manifest. Do not carry forward old checksums as if they describe edited files.

**Zenodo status:** no further upload, version creation, or metadata edit is required for this DOI-recording task. Preserve the published v1–v4 history.
