# V40 — Final Array author-review package index
Date: 2026-12-23
Manuscript: Cross-Resolution Consistency of Target-Matched Perturbation Sensitivity Maps for Personal Protective Equipment Detection
Target: Array (Elsevier)
Status: **AUTHOR-REVIEW BUILD — NOT APPROVED FOR SUBMISSION**

## Authoritative editable sources
- Main manuscript: `review/2026-12-22-fb90e99f/04_Build/main.md`
- Supplement S1: `review/2026-12-22-fb90e99f/04_Build/s1.md`
- Supplement S2: `review/2026-12-22-fb90e99f/04_Build/s2.md`
- Builder: `review/2026-12-22-fb90e99f/04_Build/build.py`
- QA: `review/2026-12-22-fb90e99f/04_Build/qa.py`
- Pinned artwork: `review/2026-12-22-fb90e99f/02_Artwork/Figure_*.pdf` (4 main + 10 supplementary)

## V40 content updates applied to the editable manuscript source
1. Full institutional postal address added: Faculty of Engineering and Information Technology, Taiz University, P.O. Box 6169, Taiz, Republic of Yemen.
2. Sole-author CRediT roles now include Data curation, consistent with the documented dataset curation contribution.
3. The existing numeric first-citation reference sequence [1]–[24] and Zenodo v1 DOI are retained.
4. The manuscript's scientific results, target cohort definitions, model, raw numerical archives, source image data, and experiment outputs are unchanged.

## Array submission companion files
- Highlights (editable text): `ARRAY_HIGHLIGHTS_V40_2026-12-23.txt`
- Cover letter (working file): `ARRAY_COVER_LETTER_V43_02_WORKING_2026-12-10.md`
- Author metadata/declarations worksheet: `ARRAY_AUTHOR_METADATA_AND_DECLARATIONS_V40_2026-12-23.md`
- Guide crosswalk: `V43_06C_OFFICIAL_ARRAY_GUIDE_FULL_CROSSWALK_2026-12-15.md`
- V40 manuscript audit: `V40_A1_MANUSCRIPT_AND_ARRAY_GUIDE_AUDIT_2026-12-23.md`
- V40 governance status: `V40_A2_A3_GOVERNANCE_TRIAGE_2026-12-23.md`

## Expected generated deliverables
From the pinned Markdown and vector artwork:
- `Manuscript.docx` and `Manuscript.pdf`
- `Supplementary_S1.docx` and `Supplementary_S2.docx`
- `Supplementary_S1.pdf` and `Supplementary_S2.pdf` (internal proof files)
- Fourteen separate vector artwork PDFs
- `QA.json`, repeatability record, SHA256SUMS, and ZIP archive

## Baseline QA from the successful V39 build (before V40 metadata edits)
- Main manuscript: 20 pages, 6 editable tables, 7 display equations, 4 figures.
- Supplement S1: 8 pages, 3 editable tables, 10 figures.
- Supplement S2: 7 pages, 9 editable tables, 1 display equation.
- Reference order 1–24, 24 unique reference links, 14 artwork SHA-256 matches.
- No unmatched body paragraphs/table cells, embedded-font failures or out-of-bounds words.
- Independent second LibreOffice export matched all 20 manuscript pages pixel-for-pixel at 144 dpi in the build environment.
- Zero new model calls and zero new experiments.

These are **baseline V39** checks and must not be misrepresented as V40 post-edit QA. The V40 build workflow must complete successfully and regenerate the files, QA, checksums and ZIP before the package is called rebuilt.

## V40 rebuild execution
- Workflow: `.github/workflows/array-v39-review-rebuild.yml`
- Run 51335725208: https://github.com/EZZALDEEN049/Y-PPE-Detection-RFDETR/actions/runs/51335725208
- Run 51335968783: https://github.com/EZZALDEEN049/Y-PPE-Detection-RFDETR/actions/runs/51335968783
- Last observed state at report creation: first run `in_progress` at dependency installation; second run `pending`. Neither is a successful V40 rebuild yet.

## Non-negotiable release boundary
This package must remain author-review only until:
1. The author has reviewed all AI-assisted content included in the final manuscript, citations, scripts/plots and schematic, and confirms responsibility. The current declaration states review was partial.
2. The applicable institutional/journal ethics determination and human-data/consent requirements are resolved without inventing approval, exemption or consent.
3. Rights for included source material, derived outputs, third-party images and hosted processing are evidenced or affected material is excluded with its scientific impact documented.
4. The separate Elsevier declarations tool output is generated and uploaded as required.
5. The live transferred Array record, file inventory, declarations and publisher-generated PDF are checked and explicitly approved by the author.
6. Zenodo v2 is checked last; reference [24] remains v1 until a real v2 record exists and its contents, rights and metadata are verified.

**Decision at V40 package index creation: NO-GO for submission; proceed with author-review document build only.**
