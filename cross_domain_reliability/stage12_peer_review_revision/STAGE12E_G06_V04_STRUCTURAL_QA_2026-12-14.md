# G06 v04 / Supplement v04 / G07 v04 — DOCX structural QA

**Date:** 14 December 2026  
**Scope:** Package-level and table-structure inspection of the exact Drive v04 DOCX files. This is not a full visual page-layout or scientific content audit.

## 1. Exact files inspected

| Artifact | Drive file ID | Size (bytes) | SHA-256 |
|---|---|---:|---|
| G06 editable manuscript v04 | `1dqeEb5JCl0qaTYZzxhbIXmyiJfRhW-Yp` | 1,358,824 | `fc71dad39e5ad0ec40cc5a853427fd2f2dbe4c8ac595ae7523c739e237a0f3cd` |
| Supplementary Methods v04 | `18GD83WMYZdvJDQJ6ImuA-h_LwiPaEjuk` | 590,729 | `e443a8bfe7b13b863bcfb1fb9decf9f675d4da50aac5830452d8a52cff7a1599` |
| G07 response v04 | `1w154mX19IkiDYjztT-ewdB4iTV63YuQ6` | 20,492 | `c33bef7d203c386afa253af21fa526707624b2b5a3e6f547ea511394976cac7f` |

All three files have one A4 section. G06 and Supplement use 0.75-inch margins on all sides. G07 uses 0.75-inch top/bottom and 0.85-inch left/right margins.

## 2. DOCX package structure

| Artifact | Paragraphs | Tables | Inline images | Empty table cells |
|---|---:|---:|---:|---:|
| G06 v04 | 264 | 11 | 6 | 0 |
| Supplement v04 | 273 | 7 | 0 | 0 |
| G07 v04 | 246 | 0 | 0 | n/a |

No tracked insertions, tracked deletions, Word comment parts, or TODO/TBD/placeholder markers were found in the three DOCX packages. No native Word line-numbering setting was found in G06 v04, Supplement v04, or G07 v04. Therefore, the v04 Word files are not themselves line-numbered; a separate final line-numbered G06 PDF must be generated after content freeze.

The six inline images are present in G06 v04 at package level. This check does not establish visual correctness, caption alignment, resolution adequacy, or page-fit; those require rendered-PDF inspection.

## 3. Exact cross-document table checks

The following main-text and supplementary table data rows were compared cell-by-cell:

| Main manuscript table | Supplementary table | Result |
|---|---|---|
| G06 Table 1 — filtering counts | Supplementary Table S2 | Exact data-row match |
| G06 Table 7 — best.pt sensitivity | Supplementary Table S5 | Exact data-row match |
| G06 Table 11 — 640/960 inference-resolution sensitivity | Supplementary Table S7 | Exact data-row match |

All table cells in all 18 tables (11 main-text and 7 supplementary) were non-empty. This is a structural/table consistency check only; it does not replace rechecking calculations, denominators, source CSVs, or the rendered visual layout.

## 4. Remaining document defects are content/version issues, not DOCX corruption

1. G06 v04 omits the generative-AI manuscript-preparation declaration present in the prior Markdown/v3 text.
2. G06 v04 mentions AI-assisted visual screening but does not state that the exact screening tool/model/version/developer were not preserved.
3. G06 v04 and Supplement v04 do not explicitly state the completeness-screen denominator as 180/180, while G07 v04 does.
4. G06 §1.1 still requires the detailed R1.3 critical comparison patch.
5. G07 v04 anchors to G06 v3, not G06 v04.

## 5. Disposition

**Structural QA: PASS with scope limits.** The DOCX files are structurally readable, their tables contain no empty cells, and the three tested cross-document table pairs match exactly. Visual layout, reference/DOI accuracy across all 31 references, and full scientific/statistical QA remain separate G08 tasks. G06 v04 is not yet submission-frozen, and no line/page anchors are certified.

No document was modified during this structural QA. No training, inference, label/split changes, checkpoint changes, or primary-metric recomputation was performed.
