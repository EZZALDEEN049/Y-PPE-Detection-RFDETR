# Figure manifest — G06 integrated manuscript
Date: 11 December 2026
Target: Results in Engineering
Status: **ALL 6 FIGURES EMBEDDED IN THE FINAL LINE-NUMBERED WORD MANUSCRIPT; 12 SEPARATE PNG/PDF SOURCE ASSETS STORED AND READBACK-VERIFIED**

## Required figures
| Figure | Proposed filename | Content | Source |
|---|---|---|---|
| 1 | `Fig1_experimental_workflow` | Frozen harmonization/filtering → six YOLO11m runs → bidirectional held-out evaluation → post-evaluation diagnostics and sensitivity | Study design in §2.1–2.10 |
| 2 | `Fig2_semantic_harmonization` | Mapping from the two source ontologies to the nine-class benchmark, with excluded source categories | §2.2 and Supplementary Methods |
| 3 | `Fig3_cross_domain_map5095` | In-domain versus cross-domain mAP50:95, mean ± SD across three seeds | Table 2 |
| 4 | `Fig4_seed_level_domain_gaps` | Paired seed-level mAP50:95 gaps for each source domain | §3.1 and archived seed results |
| 5 | `Fig5_ppe_negative_state_recall` | Recall for no_helmet, no_gloves, no_boots across four train/test conditions | Table 3 |
| 6 | `Fig6_consensus_false_negative_rate` | Three-seed object-level consensus FNR for the three negative-state classes in both transfer directions | Table 5 |

## Captions
**Figure 1.** Experimental workflow for the bidirectional cross-dataset reliability study. The two datasets were harmonized and filtered using annotation-only rules before the six YOLO11m runs. Each final-epoch checkpoint was evaluated in-domain and on the alternate dataset. Post-training diagnostic and sensitivity analyses did not alter the primary checkpoints, labels, or split membership.

**Figure 2.** Semantic mapping from the Y-PPE and Construction-PPE source ontologies to the nine-class benchmark. Shared classes were retained only where object/state meaning and localization targets were sufficiently aligned. Nonshared categories were excluded rather than force-mapped. The negative-state classes represent dataset-defined visual categories, not independently validated occupational violations.

**Figure 3.** In-domain and cross-domain mAP50:95 for Y-PPE-trained and Construction-PPE-trained YOLO11m models. Bars show the mean across seeds 17, 42, and 2026; error bars show sample standard deviation.

**Figure 4.** Seed-level mAP50:95 domain-generalization gaps, defined as in-domain minus cross-domain performance for the same source-domain seed. Each point represents one of the three fixed seed realizations.

**Figure 5.** Mean recall for the dataset-defined PPE-negative-state classes no_helmet, no_gloves, and no_boots at the frozen confidence threshold. The in-domain Construction-PPE row is included to distinguish low baseline operating-point recall from additional transfer loss.

**Figure 6.** Cross-domain object-level consensus false-negative fractions for no_helmet, no_gloves, and no_boots. Consensus denotes a ground-truth object missed by all three seed models trained on the same source domain; it indicates persistence across these fixed training realizations, not independent replication across architectures or sites.

## Asset and placement rules
- Generate editable/vector PDF or SVG sources for diagrams and charts, plus high-resolution raster versions where needed by Editorial Manager.
- Use only verified counts and summary statistics from the frozen manuscript/G04 evidence. Do not reconstruct figure values from screenshots.
- Embed Figures 1–6 near their first citation in the Word manuscript and retain separate source files.
- The current GitHub and Drive search found the historical figure manifest but no discrete figure image files. These figures must therefore be reconstructed from verified source values and the captions above.
- Do not claim figure completion until each file is generated, visually inspected, and readback-verified.


## Asset generation and storage — 11 December 2026

All six figures were reconstructed from the locked G04/manuscript values, visually inspected, and stored in Google Drive in the folder:
https://drive.google.com/drive/folders/1p4y6HDH6eU_VzPQj5Kr4JukqDVNyHvqr

Each figure is available as a 600-dpi PNG and a vector PDF. PNG metadata was checked: all six images report approximately 600 dpi. The PDF source files are retained separately. Figures 2 and 4 were refined after visual inspection to improve table fit and seed-axis readability.

| Figure | PNG | PDF |
|---|---|---|
| 1 | https://drive.google.com/file/d/1bL6zFLpDlK2VRNnCCIq2ahlKPU1zWbAU/view | https://drive.google.com/file/d/1WrCtBnjbnOn2RxsN5cdZkYlCMVtRBTt7/view |
| 2 | https://drive.google.com/file/d/1OE28HjHgojoBWg1e_BTYdyOuktwYC4bs/view | https://drive.google.com/file/d/1qFjep7iG6PU1orTZUxAr_r9psn--Td8G/view |
| 3 | https://drive.google.com/file/d/1N2YSItUNwuyDdSM1-8zY_x__LJx6sjpO/view | https://drive.google.com/file/d/1Ekf7BoHtwr1-3zQlRNIb_WA0jrXibmMx/view |
| 4 | https://drive.google.com/file/d/1gNdiICq-Ax9eqEvSdjTXdAJROYtsbY5e/view | https://drive.google.com/file/d/1WX2dM0GRiOB6D_K7uyf_ita4rRlt9u6T/view |
| 5 | https://drive.google.com/file/d/1W7ojI-VVyYnsJl9XnnRGI7CZG4XcOws3/view | https://drive.google.com/file/d/13-p4XZJSIkvSvU8olsIanqnIRopjKGXh/view |
| 6 | https://drive.google.com/file/d/16xRDpDfDay-NtpBHZSjGzyVM7yzfyhaz/view | https://drive.google.com/file/d/1Jo9vgSRPjVh1P-8gtgADIzawdlY7sdv-/view |

**Verification:** Drive folder listing returned all 12 assets with expected MIME types and nonzero file sizes. Local PNG dimensions and DPI metadata were checked; PDF files were generated as vector exports. These assets are generated and stored, but they have not yet been embedded in the formatted Word manuscript or inspected in the final page layout.

**Remaining:** embed each figure near its first citation, verify caption numbering and in-text references, and inspect the rendered Word/PDF layout.

## Status reconciliation — 11 December 2026
The initial status line above supersedes the obsolete statement that the assets had not been created. A readback of the designated Drive folder returned exactly 12 nonempty files: six PNG assets and six vector PDF assets, Figures 1–6. All have nonzero stored sizes and the expected MIME types. The per-file Drive IDs and URLs are recorded above. The folder reports the assets as not shared; this is expected for private project storage and is not evidence of public availability.

**Verified complete:** figure generation, upload, Drive listing/readback, and prior local PNG dimension/DPI checks recorded in the changelog.

**Still open:** embedding the figures into the formatted editable manuscript; verifying in-text first mentions, caption sequence, sizing, page breaks, and rendered PDF legibility. No claim is made that final manuscript layout has been inspected.


## Manuscript cross-reference audit — 11 December 2026
A direct text audit of the canonical integrated manuscript found 11 sequential table captions (Tables 1–11), but no explicit Figure 1–6 callouts or figure captions in the Markdown manuscript. Therefore, the six image/PDF assets are present in Drive but are **not yet integrated into the manuscript text**. The figure-to-table data sources remain:
- Figure 3 → Table 2.
- Figure 5 → Table 3.
- Figure 6 → Table 5.

The figure manifest and manuscript require a controlled insertion pass. Add each figure callout at the first relevant discussion point, insert the final caption and asset placeholder, and then verify the numbering against the journal-formatted Word/PDF. Do not infer that image generation/upload constitutes manuscript embedding.


## Embedded manuscript verification — 11 December 2026

The six figure assets are now embedded in the editable native Google Docs manuscript and its Word export:
- Native Google Doc: https://docs.google.com/document/d/1BJRt79C5qgkv9s4MFM0mfwd86x4TRcPn2YHRugwqov8/edit
- Editable Word file in Drive: https://docs.google.com/document/d/1oMpHj5b20S_vNGqHOJswrQgnBi9iw_Gf/edit?usp=drivesdk&ouid=105368177576267275146&rtpof=true&sd=true
- Drive folder: https://drive.google.com/drive/folders/1xwJcQ2tSqECtWrh_tJXc7rUphNngXgMm

The Word file was exported from the native Google Doc and re-saved/read back with `python-docx`. Verified structure: 262 paragraphs, 11 editable tables, six embedded inline figures, one A4 section, and a page-number footer. Table dimensions were verified in order: 7×5, 5×8, 5×4, 7×5, 7×5, 7×4, 5×8, 13×10, 5×13, 7×7, and 4×5. The DOCX file size is 1,358,304 bytes.

This is an editable working revision, not yet the final journal-upload file. Final visual inspection is still required, especially for the wide 13-column pooled-metric table (Table 9), figure/table page breaks, and any cross-page table layout. Revised page/line anchors remain pending.


### Current Word manuscript version after compact Table 9
- Current DOCX v03: https://docs.google.com/document/d/1nIPGYKIA9I_OtNLA-EtQuSLVxum-sQaW/edit?usp=drivesdk&ouid=105368177576267275146&rtpof=true&sd=true
- DOCX v03 uses the compact eight-column Table 9; full seed-object/seed-image denominators and pooled TP/FP/FN counts are in Supplementary Table S1.
- Earlier Word exports v01 and v02 are superseded by v03 and retained only as version history.
- The current Supplementary Methods Word file is https://docs.google.com/document/d/1x1jiZFDUB2H3FK5xlCTwKrd4LGwHENJE/edit?usp=drivesdk&ouid=105368177576267275146&rtpof=true&sd=true (A4 landscape; seven editable tables).
- QA preview was generated with ReportLab and visually inspected. Main manuscript preview: 19 pages; the compact Table 9 is legible, and Figures 1–6 and Tables 1–11 were rendered. This preview is not the journal PDF.
- Supplementary preview: 12 landscape pages; seven tables were rendered, including the 12-column supporting table and the six-column Supplementary Table S1. This preview is not the final supplementary upload file.


## Final manuscript integration readback — 11 December 2026
- Final Word manuscript: [Drive file](https://drive.google.com/file/d/1AE6ZK5hVgRAE9yErpDTcERHfvr6xHGPX/view).
- Final line-numbered PDF: [Drive file](https://drive.google.com/file/d/1sE8Bkp2du7dDvdtlzT9BPwILZhv79JPH/view).
- Readback verified six embedded images, six separate figure captions, 11 editable tables, continuous line numbering, page numbering, and LTR table direction.
- The PDF contains 29 pages. Figures 1–6 were visually inspected in the rendered PDF. The six separate PNG and six vector PDF assets remain in the figure-asset folder above.
- Figure integration is complete; remaining tasks concern author approval and final submission package authorization, not figure creation or placement.
