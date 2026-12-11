# G06 — manuscript integration changelog
Date: 11 December 2026
Status: **FINAL FORMATTED G06 MANUSCRIPT AND SUPPLEMENTARY FILES PRODUCED; FINAL QA READBACK COMPLETE; AUTHOR APPROVAL GATES OPEN**

## Source and output identity
- Repository: `EZZALDEEN049/Y-PPE-Detection-RFDETR`
- Branch: `revision/stage12`
- Preserved source manuscript: `paper_draft/MANUSCRIPT_STAGE12_Q1_COMMITTEE_FINAL.md`
- Source manuscript blob SHA-1: `ec2f28ce657d438bf402417ace8889b71aad554e`
- Integrated working manuscript: `paper_draft/MANUSCRIPT_STAGE12_Q1_COMMITTEE_G06_INTEGRATED_2026-12-11.md`
- Integrated manuscript blob SHA-1 at readback: `7de524487b5e78dfd67ee80e5dcd40ce5e10f999`
- Integrated draft length at readback: 503 lines; approximately 9,328 whitespace-delimited words; 31 sequential references.
- The source manuscript was not overwritten. The integrated version is a new working artifact, not a final formatted DOCX or journal-ready package.

## Integrated evidence and manuscript locations

### Abstract and Introduction
- Reframed the study as a YOLO11m-only bidirectional reliability evaluation, not an architecture contribution or operational safety validation.
- Added conditional image-level mAP50:95 bootstrap intervals: Y-source gap 0.169971 (95% percentile interval 0.135033–0.212810); C-source gap 0.169680 (0.136881–0.205328).
- Added a bounded summary of the six archived similarity-mask results: positive mean gaps under all six masks, but magnitude-sensitive.
- Reworked the research gap and added the two reviewer-suggested studies as references [30] and [31].
- Reference [30] metadata was checked against the ASCE publisher record and bibliographic index; full text was not available in the source check, so the manuscript does not make claims requiring full-text review.
- Reference [31] metadata and abstract/full publisher HTML were checked through Nature/UCL discovery.

### Methods
- §2.2 now distinguishes author-attested original single-curator image review from the optional independent second-rater exercise; no inter-rater agreement is claimed.
- Added the historical 108-panel pre-training review: object/state and localization-region matching were supported, while contextual equivalence remained partial.
- Added the structured AI-assisted supplementary target-membership scope (325/416 assessed; 213 compatible, 56 uncertain, 56 possible localization; 91 unassessed within that table) and the 31 candidate label-absence records across 25 images. These are explicitly not confirmed annotation errors or prevalence estimates.
- Corrected the test-pixel exposure statement: selected held-out images were examined in post-training semantic/source-integrity audits; the test sets are not described as blind or untouched. Frozen labels, split membership, model selection, and primary metrics were not changed.
- Added the both-domain structural audit scope: 1,778 Y-PPE images/9,471 objects and 1,316 Construction-PPE images/9,514 objects; no exact duplicate annotation rows or opposite-state overlaps meeting IoU ≥ 0.50; one byte-identical pair within Y-PPE training had differing boots-box geometry (IoU 0.857 and 0.711).
- §2.3 explains `last.pt` as the common terminal checkpoint after the fixed 100-epoch schedule and `best.pt` as a separate validation-selected sensitivity policy. This is written as a methodological distinction, not as a claim about the author's undocumented original motivation.
- Explicitly states that no separate standard-augmentation control was completed.
- §2.5 defines micro/macro recall and FNR, precision, F1, and FPPI; FPPI is described as annotation-relative, not an operational alarm rate.
- §2.9 adds the separate 2,000-replicate image-level mAP bootstrap and the exact/partially identified complete-image consensus-failure endpoint.
- §2.10 distinguishes the earlier exact-hash/source-prefix audit from the broader perceptual/geometric similarity screen. Candidate components are not treated as confirmed leakage or authenticated source families.

### Results
- §3.1 adds the G04 mAP bootstrap estimates and their conditional scope.
- §3.3–§3.4 bound the learnability-versus-transfer interpretation and mark degenerate no_boots bootstrap intervals as non-informative rather than certainty.
- §3.5 adds the structural/semantic audit observations without presenting them as dataset-wide annotation error rates.
- §3.6 integrates the 27 within-domain and nine cross-domain candidate components, the six-mask AP sensitivity, and the finite-cohort source-mask FNR bounds. It explicitly notes that direction persisted while gap magnitude varied.
- §3.7 retains the completed `best.pt` sensitivity results and distinguishes checkpoint policy from training recipe.
- New §3.8 adds:
  - Table 5: class-specific Stage 6 fixed-point TP/FP/FN, recall, FNR, precision, F1, and FPPI;
  - Table 6: pooled negative-state micro/macro measures and denominators;
  - Table 7: complete-image consensus-failure ranges and exact interval envelopes;
  - Table 8: 640-vs-960 `no_boots` inference-resolution sensitivity.
- The separate archived AP-match confidence diagnostic and CPU geometry diagnostic are explicitly distinguished from the primary Stage 6 fixed-point matching protocol.

### Discussion, limitations, conclusion, and availability
- Discussion now distinguishes aggregate transfer findings, low in-domain negative-state performance, annotation uncertainty, and unresolved source/scene dependence.
- Limitations explicitly state that R2.2 (additional architecture), R2.5 (controlled training/data intervention), and R2.8 (standard-augmentation control) were not experimentally fulfilled. The resolution analysis is an inference-only diagnostic, not a substitute for those interventions.
- Added limitations on source/video/site/session identifiers, post-training test-pixel exposure, no independent second rater, no causal isolation, and no worker-level or operational safety validation.
- Conclusion narrowed to the evaluated YOLO11m protocol.
- Data/code availability now points to the active reviewer-revision branch; the immutable final commit/tag is deferred until package approval.

## Reviewer mapping in this draft
| Reviewer item | G06 manuscript treatment | Remaining disposition |
|---|---|---|
| R1.1 / R2.1 | Novelty and contribution narrowed to evaluation/reliability estimands | Verify actual response and final anchors in G07 |
| R1.2 / R2.3 | Single-curator review, historical 108 panels, structured AI-assisted audit, structural checks, and semantic limits disclosed | Partial; contextual equivalence and independent agreement not established |
| R1.3 | Two suggested references [30], [31] added with bounded comparison | Bibliography/format QA remains |
| R1.4 / R2.6 | Support, scale, geometry, confidence, resolution, and source-mask diagnostics integrated | Partial; no causal mechanism established |
| R1.5 / R2.4 | AP bootstrap and boundary-aware complete-image endpoint integrated with conditional interpretation | Verify final table and interval wording |
| R2.2 | Single-architecture scope stated; RF-DETR not completed for final comparison | Experiment unfulfilled |
| R2.5 | Inference-resolution and finite-cohort diagnostics integrated | Controlled training/data intervention unfulfilled |
| R2.7 | Object-level class and pooled safety measures integrated in Tables 5–6 | No operational/worker-level validation |
| R2.8 | `last.pt`/`best.pt` policies distinguished | Standard-augmentation control unfulfilled |

## Verification performed
- Read back the integrated manuscript from GitHub after each update.
- Verified that the original source manuscript blob SHA remains `ec2f28ce657d438bf402417ace8889b71aad554e`.
- Verified 31 references in a sequential 1–31 bibliography; every reference is cited in text and every numeric in-text citation maps to the bibliography.
- Cross-checked all 12 rows in Table 5 against `evidence/G04_stage6_fixed_safety_metrics.csv`; no numerical mismatches at the displayed precision.
- Cross-checked Table 6 pooled counts/metrics against the same G04 CSV.
- Verified mAP bootstrap, six-mask AP gaps, source-mask FNR bounds, and 640/960 paired bootstrap values against the G04 lock and source audit reports.
- Verified that degenerate no_boots object-level bootstrap intervals are marked non-informative and kept separate from Table 7's complete-image endpoint.
- Verified that no unsupported statement remains that test pixels were never reviewed, and removed the old claim that mAP bootstrap intervals were unavailable.
- No new training, inference, threshold selection, label edit, split change, or primary metric recomputation was performed during this integration.

## Open G06 work
1. Final line-by-line scientific reconciliation against the original reviewer decision and G04 evidence lock.
2. Verify all equations, table labels, units, denominators, terminology, and table cross-references.
3. Decide which detailed tables remain in the main paper versus supplementary material under the journal's current author instructions.
4. Confirm all supplementary files cited by the manuscript actually exist and are included in the final package.
5. Generate and inspect the formatted editable Word manuscript and a rendered PDF; the current artifact is Markdown.
6. Reconcile figure files/captions and the journal's required reference style.
7. Only after the final formatted manuscript is stable, assign revised page/line anchors and proceed to G07 point-by-point response.

## Explicit non-claims
- G06 is not complete merely because this integrated Markdown draft exists.
- No independent source-disjoint test set, second-rater agreement, causal training intervention, additional architecture comparison, standard-augmentation control, or operational safety validation is claimed.
- The manuscript is not yet approved by the author, formatted for final submission, or uploaded to Editorial Manager.


## Additional G06 progress — figures, supplementary methods, and G07 handoff

### Figures 1–6
- Reconstructed all six figures from the verified manuscript/G04 summary values using Matplotlib.
- Generated six 600-dpi PNG files and six vector PDF files; PNG pixel dimensions and DPI metadata were checked.
- Visually inspected all six figures. Figures 2 and 4 were refined to improve table fit and seed-axis readability.
- Uploaded all 12 assets to the connected Google Drive folder: https://drive.google.com/drive/folders/1p4y6HDH6eU_VzPQj5Kr4JukqDVNyHvqr
- The current Results in Engineering figure manifest records captions, placements, file links, and verification status: `submission/results_in_engineering/FIGURE_MANIFEST_G06_2026-12-11.md`.
- Figures are not yet embedded in a formatted Word manuscript; final placement/layout QA remains open.

### Supplementary methods
- Created `submission/results_in_engineering/SUPPLEMENTARY_METHODS_G06_2026-12-11.md` (blob SHA-1 `7c68ecc63817246347f530eb8708ecd73b681bdc`).
- Updated the former stale supplementary methods to reflect post-training selected test-pixel review, the G03 semantic audit, broader similarity screen, six-mask AP sensitivity, mAP bootstrap, complete-image endpoint, safety metrics, and inference-resolution diagnostics.
- Replaced outdated claims that mAP bootstrap uncertainty was unavailable and that test-image pixels were never examined.

### G07 point-by-point response
- Created `cross_domain_reliability/stage12_peer_review_revision/STAGE12E_G07_POINT_BY_POINT_RESPONSE_2026-12-11.md` (blob SHA-1 `82ef8c8b8830ae10f67ce8e1f7e16b19ff9f2fde`).
- It includes all five detailed Reviewer 1 comments and all eight detailed Reviewer 2 comments from the 30 November 2026 decision email, with responses mapped to the integrated manuscript.
- It explicitly identifies R2.2, the controlled training/data intervention component of R2.5, and the standard-augmentation component of R2.8 as experimentally unfulfilled. It also retains partial dispositions for semantic equivalence, sparse support, and causal failure mechanisms.
- Final page/line anchors remain pending until the Word manuscript layout is stable.

### Updated G06 verification
- The main manuscript table captions are now consecutively numbered Tables 1–11; the former Methods table M1 is Table 1.
- The two G04 fixed-point tables were renumbered as Tables 8 and 9 after the sequential numbering change; the numeric values are unchanged from the previously verified tables and still match the G04 CSV.
- The manuscript source SHA is now `7de524487b5e78dfd67ee80e5dcd40ce5e10f999`.
- The original source manuscript remains unchanged.
- The integrated manuscript remains Markdown. No editable Word/PDF manuscript has yet been generated or inspected.


### Editable manuscript and Word export — 11 December 2026
- Created a native editable Google Doc: https://docs.google.com/document/d/1BJRt79C5qgkv9s4MFM0mfwd86x4TRcPn2YHRugwqov8/edit
- Embedded all six figures in the native document and inserted the eleven Markdown tables as editable Google Docs tables.
- Exported the native document to DOCX, then re-saved/read back the DOCX using `python-docx`:
  `/mnt/data/RINENG-D-26-23702_G06_Editable_Manuscript_2026-12-11.docx`
- Drive copy: https://docs.google.com/document/d/1oMpHj5b20S_vNGqHOJswrQgnBi9iw_Gf/edit?usp=drivesdk&ouid=105368177576267275146&rtpof=true&sd=true
- Readback checks: 262 paragraphs, 11 editable tables, six inline figures, one A4 section, and a page-number footer. Table dimensions were verified: 7×5, 5×8, 5×4, 7×5, 7×5, 7×4, 5×8, 13×10, 5×13, 7×7, 4×5.
- Word file size: 1,358,304 bytes. It is an editable working revision, not yet the final journal-upload version.
- Remaining layout QA: inspect wide 13-column Table 9, table/figure page breaks, repeated headers, caption placement, and reference formatting. Do not assign final page/line anchors until this QA is complete.


### G06 table-width correction and current v03 package — 11 December 2026
- QA identified that the original 13-column main-text Table 9 was too compressed in portrait layout.
- Main-text Table 9 was reduced to eight derived pooled metrics (micro/macro recall and FNR, precision, F1, FPPI). Full seed-object/seed-image denominators and TP/FP/FN counts were moved to six-column Supplementary Table S6.
- The integrated Markdown source was updated; current blob SHA-1: `060816ada4660acee733fce584d8ec94c189b59a`.
- Supplementary Methods updated with the six-column Supplementary Table S6; current blob SHA-1: `1a594691a76030d78492845b5145056d57462b02`.
- The native Google Doc was updated accordingly. Current Word manuscript v03 was exported and re-saved/read back with `python-docx`: https://docs.google.com/document/d/1nIPGYKIA9I_OtNLA-EtQuSLVxum-sQaW/edit?usp=drivesdk&ouid=105368177576267275146&rtpof=true&sd=true
- Earlier Word versions v01 and v02 are superseded by v03.
- Supplementary Methods Word file created/read back with `python-docx`: https://docs.google.com/document/d/1x1jiZFDUB2H3FK5xlCTwKrd4LGwHENJE/edit?usp=drivesdk&ouid=105368177576267275146&rtpof=true&sd=true. It is A4 landscape and contains seven editable tables.
- ReportLab QA previews were created and visually inspected. Main manuscript: 19-page approximation; Table 9 is now legible, Tables 1–11 and Figures 1–6 render. Supplementary Methods: 12-page landscape approximation with seven tables. These are internal QA previews, not journal submission PDFs.
- Current G07 response draft was updated to reference Supplementary Table S6; blob SHA-1: `08315f2c87d18c7f273ab6eaf098c9f2fd9a77be`.

### Remaining G06/G08 checks
- Inspect the actual Word rendering in Word/compatible software, since ReportLab QA is an approximation and cannot prove identical pagination.
- Verify table/figure page breaks, repeated table headers, the 10-column Table 8, the 8-column Table 9, and reference formatting.
- Verify the supplementary 12-column table remains legible in landscape.
- Confirm all journal-specific file-format and supplementary upload requirements in Editorial Manager.
- Only after those checks, freeze content, add continuous line numbering, and assign final page/line anchors for G07.


## Final document production and readback — 11 December 2026

### Final main manuscript
- Editable Word: https://drive.google.com/file/d/1AE6ZK5hVgRAE9yErpDTcERHfvr6xHGPX/view
- Rendered PDF: https://drive.google.com/file/d/1sE8Bkp2du7dDvdtlzT9BPwILZhv79JPH/view
- 29 pages, six embedded figures, 11 editable tables, 31 sequential references, 240-word abstract, six keywords.
- Continuous line numbering and page numbering enabled. All manuscript text and tables use left-to-right direction. Figure captions are separate paragraphs; all six figures have in-text callouts.
- Readback verification: six inline images, 11 tables, no tracked insertions/deletions, no residual RTL/bidi flags, Supplementary Table S6 cross-reference correct.
- PDF visually inspected at all six figure pages and the principal multi-column table pages. No clipped table columns or split table rows were observed in the final main manuscript.

### Final Supplementary Methods
- Editable Word: https://drive.google.com/file/d/1lKryyHByqaoINoAe2aUoUSKOhZxKfEtO/view
- Rendered PDF: https://drive.google.com/file/d/1M830lGD_MqUstYYyqtnGuTavUb18YvZb/view
- 12 pages; seven sequentially captioned supplementary tables (S1–S7). All tables were constrained to the A4 text width; previously clipped columns in wide tables are now visible.
- S12 distinguishes author-attested single-curator review from the AI-assisted post-hoc screens, records 180/180 completeness-screen completion and the 14 previously pending outcomes, and discloses that the AI tool/model/version/developer was not retained in the archive.
- The main manuscript now cites the pooled denominators as Supplementary Table S6.

### Final point-by-point response
- Editable Word: https://drive.google.com/file/d/1MT4j54FVRvpHgm5uriP0DtCSZHdkrtb0/view
- Rendered PDF: https://drive.google.com/file/d/11wA31bzodDYdF_ldOugMcbNubTZUBvr8/view
- 10 pages; all five Reviewer 1 and eight Reviewer 2 comments retained; 13 page/line anchors inserted against the 29-page line-numbered manuscript.
- R2.2, the controlled training/data intervention component of R2.5, and the standard-augmentation control component of R2.8 remain explicitly unfulfilled.

### Figure source files
- Six 600-dpi PNGs and six vector PDFs are stored and readback-verified in: https://drive.google.com/drive/folders/1p4y6HDH6eU_VzPQj5Kr4JukqDVNyHvqr
- The six figures are embedded in the final manuscript; the separate source assets are retained for Editorial Manager upload.

### Final QA checks
- 31 references are sequential; all numeric in-text citations map to the reference list, and all references are cited.
- Abstract: 240 words. Keywords: six.
- No tracked changes were found in the final Word manuscript. LTR/bidi flags were removed and checked.
- The GitHub repository is public; the manuscript's data/code statement points to the public `revision/stage12` branch. An immutable tag/commit identifier is deferred until author approval and final submission freeze.
- The Elsevier generative-AI disclosure statement is included for manuscript-preparation assistance. Author confirmation of the exact wording remains required.
- The archived AI-assisted screening record does not preserve the specific tool, model/version, or developer. This is disclosed as a reproducibility limitation; author must approve retaining the exploratory screen or choose to remove it from the submission.
- No new training, inference, threshold tuning, label modification, split modification, or primary metric recomputation was performed during document production.

## G06 disposition
G06 document integration, figure embedding, Word/PDF production, supplementary-table formatting, and rendered-layout QA are complete. G06 is not authorized for submission until the author approval gates in the G07 response and the master status are resolved.
