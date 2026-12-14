# Stage 13 — G06/G07/Supplement v06 formatting correction and closeout checkpoint

**Date:** 15 December 2026  
**Repository:** `EZZALDEEN049/Y-PPE-Detection-RFDETR`  
**Branch:** `revision/stage13`  
**Base:** `revision/stage12` at `a6b21549db5393be10a62a4925851e6cd711f78f`  
**Submission gate:** **HOLD — not authorized for resubmission**

This is a dated status addendum. It does not replace original v05 files, historical evidence, reviewer comments, or experimental records.

## 1. Corrected artifacts

All files below were uploaded to Google Drive and read back by metadata/raw download. Originals remain unchanged.

| Artifact | Drive location | SHA-256 |
|---|---|---|
| G06 editable manuscript v06 | https://docs.google.com/document/d/14rbOGqR17SCtBhvTDqOhu81ToJObvQQ8/edit | `762a1148392cd34187210c01fc14175a7f0a570fbdb534b4cb5bb1816cf45d35` |
| G07 response v06 | https://docs.google.com/document/d/1BKalbTsHhcrKaPY9lrkpSybZvCCJIc92/edit | `11593e8dd5ba1075d652fdfa321db25b0a8683c76f6432768bfd86750d46f688` |
| Supplementary Methods v06 | https://docs.google.com/document/d/1MxW_DzrZI6wMSSfAtdyMTe4P48ThoKFu/edit | `53f1da8403519b4206cc6324dbe5e1debfe1d81ba2633622315ef26723b15d5b` |
| G06 line-numbered PDF v06 | https://drive.google.com/file/d/1yNJ0VT3g3_xrh8aNbAIbNyirwFlPNB0r/view | `f7edcccc60bcb1b164eb3ffb01740e313af39f99350c4887520bc7df8192185e` |

Working folder: https://drive.google.com/drive/folders/1Ks5ASCaPqa2tI4fBWJ1qA2iaeBWRg82Y

## 2. G06 corrections

- Direct OOXML inspection found right-to-left paragraph direction on 263/267 paragraphs and `bidiVisual` enabled in all 11 manuscript tables.
- v06 removes those RTL settings and restores left-to-right display. Table cell order and numeric content were retained; no underlying values were intentionally reordered or recalculated.
- Corrected the sentence identifying the pooled seed-object/seed-image denominators and TP/FP/FN counts from Supplementary Table S1 to **Supplementary Table S6**. S1 is the ontology mapping; S6 is the pooled-count table.
- Added first-use in-text cross-references to Figures 1–6 and Tables 1–11.
- Table 11 column widths were constrained to the available manuscript text width.
- All table header rows are marked to repeat across page breaks; rows are marked not to split; captions are kept with the following table/figure.
- Table 10 caption was moved to the page where the table begins.

## 3. Supplementary Methods corrections

- S13.3 and Supplementary Table S7 spacing/pagination was tightened.
- The former near-empty last page was removed.
- Rendered supplement: **13 A4 pages**, compared with 14 pages in the v05 baseline.
- No numerical values or methodological statements were changed intentionally.

## 4. PDF and line-anchor verification

- G06 v06 was rendered from the corrected editable DOCX to a **30-page A4 PDF**.
- A separate line-numbered PDF was generated from that exact rendered PDF and read back with text extraction.
- Continuous line numbering covers **909 visible text baselines**. The line map is retained in the local work artifacts.
- G07 v06 retains all **13 formal reviewer items**. All 13 `Final page/line` entries were recalculated against the G06 v06 line-numbered PDF; the uploaded G07 was downloaded and its anchor text read back.
- Table 10 caption and table begin on page 24; Table 11 caption begins on page 24. G06 PDF line numbering is continuous through the reference list.

## 5. What this work did not change

No training, inference, threshold tuning, checkpoint reselection, split change, label change, primary-metric recomputation, or new experimental data collection was performed. No original v05 Drive file was overwritten. This is a formatting/cross-reference/anchor revision only.

## 6. Remaining submission gates

| Gate | Status | Evidence/condition |
|---|---|---|
| G06 v06 formatting and reference correction | Completed within stated scope | Rendered 30-page PDF; structural and visual checks |
| Supplement v06 pagination | Completed within stated scope | Rendered 13-page PDF; no near-empty final page |
| G07 v06 page/line anchors | Recalculated and read back | 13 formal reviewer items |
| All six figure source assets | Previously stored in Drive | Six PNG and six vector PDF files exist; still verify journal upload inventory |
| Author approval of exact v06 artifacts and rebuttal | **Pending** | Must be confirmed by author; no approval inferred |
| Author approval of scope-limited dispositions | **Pending** | Especially R2.2, controlled R2.5 intervention, and R2.8 augmentation |
| Journal-specific Guide for Authors | **Not verified** | URL was identified but inaccessible in current web retrieval session; verify live Guide and Editorial Manager |
| Editorial Manager final file inventory | **Not verified** | No live upload or submission performed |
| R2.2 additional detector architecture | **Experimentally unfulfilled** | Not represented as complete |
| Controlled training/data intervention component of R2.5 | **Experimentally unfulfilled** | Inference-resolution sensitivity is not a training/data intervention |
| Standard-augmentation control component of R2.8 | **Experimentally unfulfilled** | best.pt sensitivity does not substitute for augmentation control |
| Original row-level exclusion manifests/source archive | **Unrecovered** | No reconstruction or substitution claimed |
| Independent second-rater agreement | **Unavailable** | Single-curator review only; no agreement statistic claimed |
| Institutional/image redistribution permission | **Author confirmation required** | No approval ID or permission inferred |
| Immutable final release/tag | **Not created** | Do not tag until author approval and final submission package freeze |

## 7. Current decision

**HOLD — not ready for unconditional resubmission.**

The v06 files resolve the discovered RTL display defect, S1/S6 cross-reference error, missing first-use figure/table callouts, and stale G07 line anchors. They do not experimentally fulfil R2.2, the controlled component of R2.5, or the standard-augmentation component of R2.8. They also do not recover original row-level exclusion manifests, establish source/scene independence, create independent inter-rater evidence, or provide operational field validation.

The next mandatory actions are: obtain explicit author approval of v06 and the scope-limited rebuttal; verify current journal-specific requirements and live Editorial Manager file types; confirm ethics/image governance and redistribution permissions; verify all figure/supplementary source assets against the live upload inventory; then freeze and record the exact final package. No resubmission is claimed.
