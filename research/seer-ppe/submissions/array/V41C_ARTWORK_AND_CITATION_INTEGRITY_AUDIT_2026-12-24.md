# V41-C — Artwork, citation sequence and document-level submission checks

**Date:** 2026-12-24  
**Input:** `SEER_PPE_ARRAY_V40_RECONSTRUCTED_AUTHOR_REVIEW_2026-12-24.zip`  
**Target:** Array (Elsevier)  
**Disposition:** Technical checks recorded; final visual proof and author approval remain open.

## 1. Main and supplementary artwork

Inspected the 14 separate artwork PDFs in the reconstructed package:
- Main: Figures 1–4.
- Supplementary: Figures S1–S10.
- Every file is a single-page PDF.
- Every artwork PDF uses embedded fonts (DejaVu Sans family; subset embedded).
- Artwork is vector PDF, a format accepted by Array for vector drawings.
- Artwork page width is 510.236 pt (approximately 18 cm); page heights vary by figure.
- Filenames are sequential/logical and align with the main/S1 caption series.

This confirms file-level presence, one-page structure, and font embedding. It does not replace a human visual check of label legibility at publication size, color accessibility, figure-to-caption semantic correctness, source provenance or portal-generated rendering.

## 2. Main manuscript citation sequence

The DOCX has 24 numbered reference entries [1]–[24]. Body citations use Array's numeric square-bracket system. The in-text range [7–9] and [1–4] are present; a naive parser that ignores en-dash ranges can falsely flag references 7–9 as uncited. The full 24-entry list remains sequential. A range-aware parser expanded citation ranges and confirmed that all 24 listed references are cited in the manuscript body; no uncited bibliography entry was found. This is a presence/sequence check, not claim-level semantic validation. The evidence ledger marks [1]–[23] checked against publisher/proceedings records and [24] deferred to Zenodo version verification.

A claim-by-claim review of whether every source supports the precise sentence citing it remains outstanding; metadata existence alone does not prove claim relevance.

## 3. Highlights and abstract checks

- Abstract paragraph contains 238 whitespace-delimited words, below Array's 250-word maximum.
- Six English keywords, within the required 1–7.
- Four highlights; character lengths including bullet hyphen and spaces are 68, 67, 68 and 73, each below 85.
- Highlights are a separate editable text file.

## 4. Document consistency boundaries

- Main manuscript and both supplements have DOCX and PDF versions.
- DOCX files contain editable tables; the main manuscript has 6 tables, S1 has 3, S2 has 9.
- PDFs are 20, 8 and 7 pages respectively (A4).
- This pass did not establish exact semantic identity of every DOCX/PDF paragraph after rendering, cross-platform Word layout stability, or final portal PDF equivalence.
- The cover letter is explicitly a draft; it is not author-approved or signed.
- The author metadata/declarations worksheet is not the Elsevier-generated Declaration of Interests document.

## 5. Remaining editorial checks

1. Manually proof all 14 figures at intended journal display size, including axes, legends, superscripts, target aliases and captions.
2. Check each in-text figure/table/supplement reference against actual order and file naming.
3. Check the AI disclosure requirements recorded in V41-B: figure captions and Methods need truthful tool/version details; the author must review all AI-assisted content.
4. Verify no author-identifying material appears in any file requiring anonymization. Array is single-anonymized, so author identity in the main manuscript is expected; still ensure no unintended personal data or hidden comments/track changes.
5. Obtain the Elsevier Declaration of Interests Word file from the declarations tool.
6. Complete the live submission portal file classification and inspect its generated PDF only after all gates close.

## 6. Decision

No new scientific analysis or model calls were made. The artwork file set passes basic technical inspection. **NO-GO FOR SUBMISSION** remains because human review, rights, AI oversight, Array human-studies policy applicability, declarations, final Zenodo v2 release and author approval are not complete.
