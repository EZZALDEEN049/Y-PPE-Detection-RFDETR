# V43-05B — Final corrective editing and document QA record
Date: 2026-12-14. Scope: SEER-PPE manuscript transferred from Results in Engineering to Array. This is an author-review package, not a submission authorization.

## Build and provenance
- GitHub Actions workflow: [V43-05B Array author-review package](https://github.com/EZZALDEEN049/Y-PPE-Detection-RFDETR/actions/runs/49189553230), completed successfully.
- Build source commit: \`3b56e76b4982b167f23b6d01f0a806e9f306af15\`.
- Workflow archive commit: \`310388c9837cd9fea3fa6100b063a9a9b6c848fe\`.
- Artifact: \`ARRAY_V43_05B_AUTHOR_REVIEW\`, ID \`16707488818\`, 12,754,814 bytes.
- Inner ZIP SHA-256: \`c1f2e78ab066248d6fb936ccfe5bd4a588b8a3fc72d6a388f92090b5b4a9d075\`.
- Exported archive retained at \`research/seer-ppe/exports/ARRAY_V43_05B_AUTHOR_REVIEW.zip\`; build manifest at \`V43_05B_BUILD_RESULT.json\`.
- All six source document blobs are pinned in the build manifest. Fourteen R5 vector artwork PDFs retain their original Git blobs and independently recorded SHA-256 values.

## Corrective edits actually made
1. Rewrote the related-work positioning and expanded Table 1 to distinguish the present diagnostic endpoint from:
   - BODEM (Moradi et al., 2024; DOI 10.1016/j.engappai.2024.109183): hierarchical coarse-to-fine random masking.
   - D-CRISP (Andres & Del Ser, 2025; DOI 10.3233/FAIA250809): hybrid randomized and segmentation-derived perturbations.
   - IntegraXAI (Khalid et al., 2026; DOI 10.1016/j.ins.2026.123133): instance heatmaps, semantic NMF concepts and Sobol sensitivity.
   - Zieni et al. (Springer xAI 2026 chapter; DOI 10.1007/978-3-032-45476-8_10): detection-loss-based perturbation importance and discussion of masking-parameter/upsampling sensitivity.
2. Explicitly narrowed the novelty claim: this paper measures signed target-matched region-rank agreement between fixed 8×8 and 4×4 occlusion grids and its dependence on fill operator. It does not claim a new explainer, explanation faithfulness, superior performance, or a first-ever robustness study. No direct implementation benchmark against the cited methods is claimed.
3. Retained all 20 pre-existing references and added four verified references (24 total); retained all seven display-equation blocks and all scientific result tables other than the expanded literature-comparison table.
4. Removed internal artwork-production, archive-release and journal-formatting notes from S1.5. The supplement now contains only the public-facing data-provenance and missing-data explanation.
5. Corrected the cover letter's target accounting: 48 selected targets, 45 estimable cross-grid coefficients, three undefined due to ambiguous same-class matching. Reflowed the letter to one page.
6. Corrected Highlights to distinguish 48 selected targets from 45 estimable targets and to describe the 459-image cohort as development-exposed.
7. Kept Figure 4 and its caption together on one page (page 15 in the 19-page manuscript).
8. Applied a provisional 9-point hanging-indent bibliography layout to avoid a sparse third reference page. This is a review-layout choice only; it is not claimed as Array's required final citation style.

## Automated integrity and layout results
| Document | Pages | Tables | Embedded figures | Out-of-page text spans |
|---|---:|---:|---:|---:|
| Main manuscript | 19 | 6 | 4 | 0 |
| Supplement S1 | 13 | 2 | 10 | 0 |
| Supplement S2 | 9 | 7 | 0 | 0 |
| Cover letter | 1 | 0 | 0 | 0 |
| Highlights | 1 | 0 | 0 | 0 |
| Title page | 1 | 0 | 0 | 0 |
| Declarations review copy | 2 | 0 | 0 | 0 |
| Competing-interests review copy | 1 | 0 | 0 | 0 |

Additional automated checks:
- Figure 4 image and caption occur on the same PDF page.
- Cover letter is one page and the signature is not orphaned.
- S1 no longer contains the identified internal production/release notes.
- All 14 artwork files match the pinned source hashes.
- Seven display equations are preserved; all pre-existing numerical tables and supplementary tables are unchanged.
- 24 bibliography entries; all 20 pre-existing entries preserved; four additions present.
- No new model inference, training, raw-photo transfer, Test access, or Zenodo operation.

## Manual visual QA performed
- Reviewed contact sheets covering every page of the manuscript, S1, S2, cover letter, title page, highlights, declarations and competing-interests copy.
- Full-size spot-checks included the manuscript opening, literature-comparison table continuation, Figure 4/caption page, declarations/AI disclosure, both bibliography pages, S1 table/figure transition and final page, S2 table/cluster-analysis pages and final deletion-floor audit, plus the cover and title pages.
- The previously split Figure 4/caption is now together. The cover letter fits on one page. The final bibliography is two pages rather than a third page containing only three references. S1.5 is clean of internal editorial notes. No visible text clipping or displaced figures was observed in the inspected pages.
- Minor layout observation: S1 page 3 and S2 page 9 contain substantial white space because of the separation of figure/table and audit subsections. The content is readable and not clipped; this is not a scientific defect. S2.12 is retained as a separate retrospective limitation audit.
- This visual review used all-page contact sheets plus high-resolution inspection of representative/high-risk pages. It is not a line-by-line human proofread of every character and does not replace the author's final proof.

## Remaining gates — explicitly NOT closed
1. **Author proof:** the author must review the entire revised manuscript, all AI-assisted text, the conceptual Figure 4, tables, captions, references and declarations, and confirm responsibility for the final version. The current AI declaration still records only partial author review.
2. **Array-specific requirements:** the official Array Guide for Authors and actual Editorial Manager transfer record have not been inspected successfully. Confirm article type, exact reference style, required file slots, highlights/graphical-abstract requirements, declarations and portal fields before final export. Current author–year style and 9-point references are provisional.
3. **Transferred-file identity:** the exact file inventory currently stored in the live transferred submission has not been compared byte-for-byte with V43-05B. Complete the existing transfer record; do not create a parallel submission.
4. **Rights and applicable ethics evidence:** L1 ethics narrative remains closed by the author's direction, but no formal institutional approval, waiver or exemption is claimed. Source-specific image permissions, identifiable-person/minor publication risks, third-party licenses and applicable processing rights remain separate evidence gates.
5. **Declarations and metadata:** current declaration and competing-interest files are unsigned review worksheets, not publisher-generated forms. Confirm full author metadata/address and exclusive-consideration declarations in the live portal.
6. **Zenodo last:** as explicitly directed, defer final DOI access, exact deposited-byte correspondence, archive identity, privacy and file-specific license verification until the final pre-release step. No claim of independent byte-level archive verification is made here.
7. **Final release:** only after items 1–6 and explicit author approval, prepare clean upload files without the V43-05B author-review header and complete the existing Array transfer record.

## Disposition
**V43-05B document correction and preliminary full-package QA: COMPLETE.**
**Scientific results and source data: UNCHANGED.**
**Array submission readiness: NOT YET CLOSED.**
**Submission or publisher portal action: NOT PERFORMED.**


## Post-review bibliography crosswalk
A source-level author–year check was run after the final build: **24/24 bibliography entries have a matching author/year key in the manuscript body or comparison table**. The four new works are all cited: Moradi et al. (2024), Andres & Del Ser (2025), Khalid et al. (2026), and Zieni et al. (2027). This is a citation-key consistency check, not a full independent DOI-resolution or full-text literature audit.
