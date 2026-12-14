# V43-05B — Preliminary rendered package and novelty review
Date: 2026-12-14. Scope: SEER-PPE manuscript “Cross-Resolution Consistency of Target-Matched Perturbation Sensitivity Maps for Personal Protective Equipment Detection” transferred from Results in Engineering to Array only.
Status: **PARTIAL — initial rendered review completed; release and final QA remain OPEN.** This record does not close V43-05B or authorize submission.

## Exact package and execution evidence
- GitHub Actions run 48433048735 completed successfully: https://github.com/EZZALDEEN049/Y-PPE-Detection-RFDETR/actions/runs/48433048735
- Artifact ID 16348096524, ARRAY_V43_05A_AUTHOR_REVIEW, 12,126,724 bytes; retained in research/seer-ppe/exports/ARRAY_V43_05A_AUTHOR_REVIEW.zip.
- Build-result SHA-256 for inner author-review ZIP: 06f72244a73244cc5d665e27e4deed9228d0a1d36dfd2005b9f8ce38c1521f58.
- Generated 8 DOCX and 8 corresponding PDFs; 4 main and 10 supplementary vector PDF artwork files; 33 entries in the inner ZIP.
- Manuscript PDF 18 pages; S1 14; S2 9; cover letter 2; title page 1; declarations 2; competing interests 1; highlights 1.
- Automated checks preserved six main tables, two S1 tables, seven S2 tables, seven display equations, 20 reference entries and all 14 artwork source hashes. Text-span out-of-page count was zero for all PDFs. These are structural checks only.
- Inspected the actual downloaded artifact, not only the source Markdown. Contact-sheet visual review of all 18 manuscript pages; visual inspection of cover letter and title page; S1 opening and final pages. S1 middle pages and S2 require full page-by-page inspection. No source data, model or figures changed.

## Defects observed in the generated review package
1. Main manuscript Figure 4 is on page 13 while its caption begins on page 14. Keep the caption with its figure.
2. Cover letter signature is stranded on page 2 with almost no other content; reflow to one page.
3. Main manuscript page 18 contains only the final few bibliography entries; reflow after the journal's reference style is confirmed.
4. Supplement S1 page 14 contains internal publication-artwork and archive/release notes, including outstanding Zenodo and journal-guide checks. Remove these internal notes from the journal-facing supplement; retain appropriate reproducibility material only.
5. S1 includes repository-path and internal audit pointers in S1.5; review which are appropriate for the public supplement and which belong only in the private research record.
6. The review-only header “Array | V43-05A | AUTHOR REVIEW — NOT FOR SUBMISSION” appears on all documents. Remove it from final files.
7. Declarations.docx and Competing_Interests.docx are explicitly labeled “review copy”; the latter says it is not a signed or publisher-generated declaration. They are internal worksheets, not upload-ready publisher forms.
8. The current Word template is copied from the previous Results in Engineering export. It is not evidence of Array-specific formatting.
9. The title-page mailing address remains incomplete/provisional; the V40 source address was deliberately omitted rather than guessed.
10. The separate AI declaration accurately lists broad assistance, but still states that the author reviewed only part of the AI-assisted material. The final human review and responsibility confirmation remain outstanding.
11. Current in-text citations and bibliography use author–year formatting. V43-04A records the Array-specific secondary guide summary as reporting numbered citations in order of first appearance; the official Array Guide for Authors was inaccessible during the prior check. Confirm against the actual transferred portal/official guide and convert to numbered style if confirmed. Elsevier general reference guidance describes numbered in-text citations and reference lists.
12. The transfer inventory in Editorial Manager has not been inspected or compared byte-for-byte with the V43 working source. No portal edits have been performed.

## Journal fit and article-type evidence
Array's stated scope includes AI/ML, computer vision, speech and pattern recognition, industrial engineering and interdisciplinary applications. Array has published an XAI review (Array 31, 2026, 101133) and a 2026 paper on temporal explanation stability (Array 32, 2026, 101359). This supports topical scope fit, not acceptance likelihood.
A secondary journal-guide index reports regular research papers and technical notes, with a 10-page maximum for technical notes. At 18 main-manuscript pages, the work should be treated provisionally as a regular research paper, not a technical note; confirm the actual portal article type and current Guide for Authors.
The 5 December 2026 Array transfer email previously read in V43-04B has an empty technical-comments field and asks the author to complete the transferred submission. It is not a reviewer major-revision report and does not establish acceptance or peer-review clearance. The existing transferred record, not a parallel new submission, is the route to complete.

## Independent novelty and significance assessment
The defensible contribution is a **narrow empirical diagnostic**: target-matched signed detector-response maps are compared after exact pixel registration between 8×8 and 4×4 perturbation grids, with rank/overlap statistics, ambiguous matches retained as undefined, and an additional gray-versus-blur fill comparison. It is not a new explainer, detector, architecture, general robustness guarantee, human-grounded faithfulness test or PPE compliance system.
The reported evidence (48 selected detections in 24 development-exposed Validation images, 45 estimable pairs; mean Spearman 0.6490, Kendall tau-b 0.5197, top-four overlap 66.7%; 14 paired operator cases; deletion-AUC floor saturation in 10/11 targets) supports a useful methodological caution but is conditional and descriptive.
Limits materially constrain significance: one frozen RF-DETR Small checkpoint; purposively selected, development-exposed images and qualifying detections; 24 image clusters; no independent site cohort, no human/expert saliency ground truth, no independent explanation-fidelity measure, no direct D-RISE/D-MFPP/BODEM comparator, and no worker-level safety outcome. The AUC comparison uses related perturbations for ranking and assessment, and deletion floor saturation limits discrimination.
The current related-work discussion includes D-MFPP and D-RISE but does not cite BODEM (Moradi et al., 2024, hierarchical coarse-to-fine random masking for object detection; DOI 10.1016/j.engappai.2024.109183), a directly relevant method. The literature positioning should also consider recent detector-explanation and explanation-robustness work, including D-CRISP (2026) and IntegraXAI (2026), without implying they estimate the same endpoint. Add a concise comparison that explicitly distinguishes input-image resolution, explanation-mask/grid resolution and semantic attribution. Avoid a “first-ever” claim.
Overall originality is **bounded and defensible but not very strong in the broad XAI field**. Array scope fit is good; scientific significance is moderate/narrow as currently evidenced. A well-positioned regular research paper may be considered, but acceptance cannot be inferred from scope fit.

## Remaining closure order (respect author instruction)
- V43-05B: remove internal notes, fix page breaks/caption/signature, check every page of manuscript/S1/S2/other files at full resolution, and render clean final Word/PDF. No changes to results.
- V43-06A: confirm Array article type, numbered citation style and file slots from the actual portal/official guide; compare transferred files; complete author proof, AI review, correct title-page postal details, and applicable rights/ethics evidence. L1 ethics narrative remains closed by author direction; no institutional approval/waiver is asserted. Rights and evidence-level requirements remain separate.
- V43-06B: only at the final pre-release stage, verify Zenodo DOI access, exact deposited files, identity/checksums, privacy and per-file licenses, as directed by the author.
- V44: approve and complete the existing transferred submission after all applicable gates and explicit author approval. No new parallel submission.

No experiments, inference, model, source data, original figure files or numerical results were changed during this audit.
