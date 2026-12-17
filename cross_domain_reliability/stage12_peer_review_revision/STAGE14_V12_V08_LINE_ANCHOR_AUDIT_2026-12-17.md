# Stage 14 — V12 PDF and V08 response-anchor audit
Date: 17 December 2026
Manuscript: RINENG-D-26-23702
Journal: Results in Engineering
Branch: revision/stage14

## Scope and preservation
- The original V12 manuscript DOCX in Drive was downloaded without editing.
- The original V08 response DOCX and V08 Supplementary Methods DOCX remain unchanged.
- A new response derivative, V08.1, was created solely to correct page references against the PDF rendered from the V12 manuscript DOCX.
- No manuscript content, scientific result, figure, table, or reviewer disposition was changed in this operation.
- This is an interim verification record, not an author-approved final submission release.

## Source and output artifacts
- Source manuscript DOCX: https://docs.google.com/document/d/16BV8EiY6bTIYFjbO4TfO3XXgdzyTDSLp/edit
- Rendered V12 manuscript PDF (32 pages; continuous line labels 1–863): https://drive.google.com/file/d/1I7-RqOcMtJlH6KNNBltzR6PfCiE0Ob4K/view
- Original V08 response DOCX (preserved): https://docs.google.com/document/d/1SyaJ3edqdpFCBABrzIQWh_Y1E0IIuak4/edit
- Corrected V08.1 response DOCX: https://docs.google.com/document/d/13FfqUa6a3-FEtdWXS0tAjkC5gAM3IauN/edit
- Corrected V08.1 response PDF: https://drive.google.com/file/d/1bhQFMlgpzsC2TpNCFVC0LJSNswR3Z_iH/view
- Corrected Supplementary Methods V08.1 DOCX: https://docs.google.com/document/d/1iYKl2zRslHJXDl33yJrIvWiOurj7Buku/edit
- Corrected Supplementary Methods V08.1 PDF: https://drive.google.com/file/d/1JUmleRibWHDRQsrB8XCnkZSGp-wJGP0j/view

## Reproducibility and integrity
The V12 PDF was generated directly from the downloaded V12 DOCX using LibreOffice Writer PDF export. The source DOCX file size matched Drive metadata (1,362,720 bytes).
- V12 DOCX SHA-256: a5dadba39ce16668dd2c8592ac1c62c3db1720fe43d6a73cd3a4d2627fa1be02
- V12 PDF SHA-256: 0f39cbcab72e32a50b60745a965b7aa91ed9d4f5541e57901fa9c2f17e09dc92
- V08.1 response DOCX SHA-256: 971845d7d96cc274861ca0aaeb766db9d03a868df184aabc585b2043025d29ba
- V08.1 response PDF SHA-256: 91585acff38c4aaca609fec300ec65fe2e3e2b2f2bf4e638df7f654853142fec
- V08.1 Supplementary Methods DOCX SHA-256: f50b328de7e566799f45559fdb60f3aabbf93f3fc8061576234b6539c2d1b7ef
- V08.1 Supplementary Methods PDF SHA-256: 336e952b5887313e898c2ca3cd27182a253fc010a90d6a01e55f1aa6d146b189

PDF properties:
- V12 manuscript: 32 A4 pages, 1,167,231 bytes, line labels 1–863.
- V08.1 response: 12 A4 pages, 138,214 bytes.

## Anchor discrepancies found and corrected in V08.1
The V08 response's page/line references were checked against the actual V12 PDF render. The following discrepancies were corrected in the separate V08.1 DOCX:
1. R1.2 and R2.3: §2.2 lines 141–224 span pages 5–8, not pages 5–7.
2. R1.4 and R2.6: §3.3 lines 411–429 span pages 16–17, not page 16 only.
3. R1.4: Discussion and Limitations lines 614–725 span pages 26–29, not pages 26–28.
4. R1.5: §3.1 lines 382–404 span text on pages 13 and 15; Table 2 occupies pages 13–14 and Figures 3–4 are on page 15. The response now identifies these separately.
5. R2.7: Table 8 is on page 23; Table 9 continues onto page 24. The response now identifies the separate page locations.

A machine-assisted check covered 50 numeric page/line ranges in the response. All remaining ranges map to the stated V12 PDF pages. The §3.1 line range is a special case because the unnumbered Table 2 body occupies page 14; its page is separately identified in V08.1. Section-heading checks passed for the cited manuscript sections, including §§2.1–2.9, §§3.1–3.8, §§4.1–4.2, §5, Data and Code Availability, and References [30]–[31].

## Supplementary repository-branch correction
The V08 Supplementary Methods source contained a stale `revision/stage12` branch reference in S10. A separately versioned V08.1 supplement was created with that single repository-reference correction to `revision/stage14`; the original V08 supplement remains unchanged. The V12 manuscript itself already points to `revision/stage14` and required no corresponding edit. The V08.1 supplement was rendered to a 15-page PDF and uploaded alongside the corrected DOCX.

## Limitations of this verification
- This check verifies page/line location and section-heading presence; it is not a substitute for a final semantic review of every response sentence against the full manuscript and supplement.
- The rendered PDF uses LibreOffice 25.2.3.2. If the journal's production or authoring environment regenerates the PDF with different pagination, all page references must be rechecked against that exact PDF.
- The V08.1 response DOCX/PDF and V08.1 Supplementary Methods DOCX/PDF are stored in the candidate Drive folder as interim derivatives. The final PDFs must be regenerated from the exact final approved DOCX files and included in the final submission package.
- Ethics/data/image permissions, live Guide for Authors and Editorial Manager checks, author approval, and final package release remain open.

## Status
- V12 DOCX source preserved: PASS.
- V12 PDF generated and page/line map inspected: PASS.
- V08.1 response DOCX/PDF created and saved separately: PASS.
- V08.1 Supplementary Methods DOCX/PDF branch reference corrected and saved separately: PASS.
- Original V08 preserved: PASS.
- Final semantic response audit: OPEN.
- Ethics and image-rights documentation: OPEN.
- Editorial Manager / current journal requirements: OPEN.
- Author approval and final immutable release/checksum manifest: OPEN.

Submission status remains HOLD. Do not represent this interim derivative as an approved final submission.
