# V36-E — Supplementary Material and Bibliographic Audit
Date: 2026-12-21
Repository: `EZZALDEEN049/Y-PPE-Detection-RFDETR`
Branch: `research/v30-progressive-xai-2026-11-22`
Decision: **NO-GO — evidence audit substantially completed; submission package not release-ready.**

## Executive result
The V30/V33/V34 numerical chain, ten historical target figures, the V38-B 48-target extension, and the current V43-06A artwork/source-blob mapping were reconciled. No scientific result, source dataset, model, annotation, or figure was changed. No new model calls were made.

The most important source-control finding is that the current Array working submission is **V43-06A**, not `research/seer-ppe/MANUSCRIPT_MASTER.md`. V36-D's title/abstract/ethics edits were committed to the latter research-master file only. They were **not** applied to the current V43-06A Array submission manuscript. The current Array package already has its own title, 48-target abstract, S1 and S2; do not overwrite it with the older ten-target MANUSCRIPT_MASTER wording.

## 1. Source-of-truth and package identity

### Current Array working sources
- Main: `submissions/array/ARRAY_MANUSCRIPT_V43_06A_NUMERIC_STYLE_WORKING_2026-12-15.md`, blob `824fe8e5b3d95a48cc25550cccf5dc21635c6f31`.
- S1: `submissions/array/ARRAY_SUPPLEMENT_V43_02_S1_WORKING_2026-12-10.md`, blob `cb6b0f88bf828607c71bb0111bb1fb2f56a6f4f3`.
- S2: `submissions/array/ARRAY_SUPPLEMENT_V43_02_S2_WORKING_2026-12-10.md`, blob `367c91d98af324a184730a94258f83f0d29be2cb`.
- Build manifest: `submissions/array/V43_06A_BUILD_RESULT.json`, blob `011c93537f4b6ff1cfaedbbd7ef192c45b033b7e`.
- Controlling official Array-guide crosswalk: `submissions/array/V43_06C_OFFICIAL_ARRAY_GUIDE_FULL_CROSSWALK_2026-12-15.md`, blob `36c220abb5f4bd87815c2aa1a05f7c1c8af9d03c`.

The V43-06A build manifest reports a 19-page main manuscript (6 tables, 4 embedded figures, 7 display equations), 13-page S1 (2 tables, 10 figures), and 9-page S2 (7 tables). It records 24 references, 41 ZIP entries and a 12,748,849-byte author-review ZIP. Its status is `REVIEW_ONLY_AUTOMATED_CHECKS_NOT_VISUAL_APPROVAL`; manual visual approval is explicitly pending. The archive SHA-256 recorded by the build is `4478630162b5f78f1164d708da11e4ac753cd6c0bd7280ea3905aef925345967`.

### V36-D scope correction
V36-D reported edits to `MANUSCRIPT_MASTER.md`. That file is not the current Array V43-06A submission source. Consequently:
- V36-D's ethics wording is not a replacement for the more detailed V43-06A ethics/declarations text.
- V36-D's revised title/abstract are not the title/abstract currently present in V43-06A.
- The correct V43-06A title is `Cross-Resolution Consistency of Target-Matched Perturbation Sensitivity Maps for Personal Protective Equipment Detection`.
- No V36-D edit should be treated as a correction to the actual Array submission package until explicitly ported, reconciled and rebuilt.

## 2. V30/V33/V34 evidence reconciliation

### Target identity and numeric consistency
The following four independently stored structures were checked:
1. V30 target-level result JSON;
2. V33-B 4×4 target-level result JSON;
3. V34-A aligned-map/correlation JSON;
4. V34-B figure manifest.

Results:
- 10 target IDs in V30;
- 10 target IDs in V33-B;
- 10 target IDs in V34-A;
- 10 target IDs in the V34-B figure manifest;
- all four target-ID sets are identical.
- V30 8×8 map cells reproduce the archived per-cell score-drop values.
- V33-B 4×4 map cells reproduce the archived per-cell score-drop values.
- Direct 4×4 area-normalized maps reproduce V34-A's aligned arrays.
- Pooled 8×8 child-cell values reproduce V34-A's aligned 4×4 comparison arrays.
- Per-target Spearman, Kendall and top-four overlap reproduce the V34-A summary and V34-B manifest within numerical tolerance.

**Independent crosswalk outcome: PASS for all 10 targets; zero mismatches.**

### Historical-cohort results retained
- V30: 10 targets from 8 development-exposed images; 1,068 recorded hosted calls.
- V33-B: same ten target IDs; 496 additional recorded hosted calls.
- V34-A: mean Spearman ρ=0.5416; mean Kendall τ-b=0.4239; mean top-four overlap=65%.
- H04 (Face Masks) has zero top-four overlap and the lowest correlation in this ten-target cohort.

These ten-target estimates are historical and must remain separate from the later 48-target V38-B extension.

## 3. Figure-to-data crosswalk

### Ten historical heatmaps
All ten S1 caption rows were parsed and compared against the V34-B figure manifest:
- 10/10 captions exist;
- 10/10 rounded Spearman values match;
- 10/10 rounded Kendall τ-b values match;
- 10/10 top-four overlap counts match.

### Fourteen vector artwork files
The 4 main-figure PDFs and 10 supplementary-figure PDFs in `submissions/results-in-engineering/artwork-publication/r5/` were compared with the 14 figure entries in `V43_06A_BUILD_RESULT.json`.

**Exact Git blob match: 14/14.** No figure asset in the current build manifest points to a different blob than the corresponding repository artwork file.

### Main figures and their data lineage
- Figure 1: historical V34-A ten-target spatial agreement summary.
- Figure 2: V38-B 48-target extension; 45 estimable / 3 ambiguous outcomes.
- Figure 3: V38-B paired gray/blur operator comparison and repeated-random AUC controls.
- Figure 4: conceptual workflow schematic, not experimental evidence.

Figure 4 has a reported minimum text size of 6.63 pt in the R5 artwork QA record. It is vector artwork, but its text legibility at final publication scale requires explicit full-size visual inspection.

### Duplicate multipage PDF anomaly
Two copies of `V34B_PAIRED_HEATMAPS_2026-11-22.pdf` exist: one at the V34-B root and one in a nested duplicate directory. Both are 140,479 bytes but have different Git blob SHAs:
- root: `90c9385329b840c96239f5a8a7b93d91c53a1470`;
- nested: `e89154a6f5f16a0df3dd8d0fe664d43c02245b67`.

Their binary contents were not compared in this audit. Preserve both in the research archive, but exclude this unresolved duplicate from the submission package. The current Array build uses the 14 individually numbered vector PDFs, not this multipage archive PDF.

## 4. V38-B extension crosswalk to current manuscript and S2

The raw V38-B result JSON and final numerical summary were read from the immutable research branch. The summary records `AUDITED_COMPLETE_REAL_INFERENCE`, 24 images, 48 frozen targets, 45 available and 3 ambiguous maps, 4,984 attempted and 4,984 successful calls. Its source-result blob SHA equals the raw JSON blob SHA.

The current V43-06A main manuscript and S2 were checked against the raw summary. The following values match:
- 45/48 estimable map pairs;
- target-weighted mean Spearman ρ=0.6489788815 (reported 0.6490);
- image-balanced mean Spearman ρ=0.6507583876 (reported 0.6508);
- mean Kendall τ-b=0.5197414400 (reported 0.5197);
- mean top-four overlap=66.6667%;
- descriptive image-resampling interval=0.594957–0.704350;
- 14 valid paired gray/blur operator cases; mean ρ=0.694259 gray and 0.481092 blur; paired blur-minus-gray difference=−0.213166;
- 11 curve targets, 264/264 valid AUC curves; mean saliency-minus-ten-random AUC difference=−0.408378 deletion and +0.371961 insertion.

The S2 target table contains exactly 48 target rows and preserves T05, T30 and T47 as ambiguous/undefined. No zero imputation or target replacement was found. The main manuscript and S2 explicitly keep this 48-target extension separate from the ten-target S1 cohort.

**Crosswalk outcome: PASS for all tested primary numeric anchors and all 48 target rows.**

## 5. Unified supplementary-material inventory

The detailed file-level index is recorded separately in:
`V36_E_SUPPLEMENTARY_MATERIAL_MASTER_INDEX_2026-12-21.md`.

| Item | Current contents | Audit result |
|---|---|---|
| Main manuscript | 4 figures, 6 tables, 7 display equations | Source/build structure reconciled |
| Supplement S1 | Historical ten-target cohort; 2 tables; Figures S1–S10 | Numeric captions and art blobs pass |
| Supplement S2 | Separate V38-B extension; 7 tables; 48 target rows | 45/48 estimates and 3 undefined cases match source |
| Main artwork | Figures 1–4 | 4/4 build blobs match |
| Supplement artwork | Figures S1–S10 | 10/10 build blobs match |
| V34-B PNG archive | 10 target PNGs plus summary PNG | Research inspection assets, not upload substitutes |
| V34-B CSV/manifest | Target metrics and file provenance | Present and crosswalked |
| V30/V33/V34 numeric archives | Raw result, aligned maps and independent audits | Present; source lineage preserved |
| V38-B raw result/attempt ledger | 48-target extension and 4,984-call record | Present; source blob linkage verified |

**Clean-release defects still present in source:**
- S1 title/status says “V40 working supplement” and publication-rights sign-off pending.
- Main V43-06A source begins “working source — not approved for submission”.
- Main Declarations contain explicit `[RELEASE GATE]` and `[FINAL CHECK REQUIRED]` markers.
- AI declaration says the author has reviewed only part, not all, of the AI-assisted material.
- These notes must not be removed until the corresponding evidence and author review gates are genuinely closed; then rebuild clean upload files.
- S1/S2 and figure blobs are the same as in V43-05B, whose record describes visual contact-sheet review. However, the current V43-06A main-manuscript blob differs from the V43-05B manuscript blob. The V43-06A build result itself still marks manual visual review pending. Therefore prior visual QA cannot be treated as approval of the current main manuscript.

## 6. Bibliographic audit

### Reference-list structure
- 24 numbered reference entries are present.
- In-text citations were expanded for grouped ranges; first-citation order is [1] through [24].
- Every reference number is cited.
- This is a citation-number/order check, not proof that all bibliographic metadata is correct.

### eSmarTA references [3] and [4]
**Reference [3]**
- Title: `BIM-Integrated Explainable Vision for Real-Time PPE Safety in Yemen's Construction Sector`.
- DOI recorded in the manuscript: `10.1109/ESMARTA70636.2026.11652079`.
- Secondary index records show the author order Al-Tayar, Al-Azazi, Ali, Alawag; the eSmarTA conference program independently lists the same four presenters/authors.
- Aegean University library catalog gives pages 1–9.

**Reference [4]**
- Title: `PPE Detection in Yemeni Construction Sites: YOLOv11m vs. RF-DETRs`.
- DOI recorded in the manuscript: `10.1109/ESMARTA70636.2026.11652190`.
- Secondary index records show the author order Al-Tayar, Al-Azazi, Saeed, Ali, Hassan; the Aegean catalog gives pages 1–8. The conference program lists the paper and the first authors but truncates the remaining list.

**Important limitation:** direct IEEE Xplore article records or final publisher PDFs for these two DOI-specific papers were not retrieved in this audit. The title/DOI/author/page information is cross-corroborated by secondary indexing and the conference program, but it is not yet primary-publisher verified. Keep both entries provisional; do not claim that IEEE Xplore metadata has been checked. The current bibliography omits the page spans shown in the secondary catalog; add them only after primary IEEE confirmation or inspection of the final published PDFs.

### Other reference checks
- Reference [19], Zieni et al., is available on the primary Springer chapter page: first online 18 November 2026, pages 191–206, CCIS volume 3180. Springer’s recommended citation year is 2027; the manuscript’s 2027 year is appropriate.
- Primary ScienceDirect records were located for the current entries on CA4PPE (ref. [7]), regulation-aligned PPE assessment (ref. [8]) and IntegraXAI (ref. [18]); their titles/article identifiers align with the current manuscript entries.
- The current list is **not yet Array-compliant**: in-text citations are numbered, but the reference entries remain author–year/APA-like and use full journal titles rather than the journal's required numeric Elsevier structure and LTWA abbreviations.
- Ref. [24] uses `[Data set]`; the official Array crosswalk specifies the `[dataset]` marker convention.
- The manuscript discusses a code archive but has no clearly formatted software reference. Add a software citation only after the deposited software/version and persistent identifier are verified.
- Zenodo DOI `10.5281/zenodo.24489644` has deliberately **not** been checked in this stage.

## 7. Ethics, rights and author-proof issues affecting release
The current V43-06A ethics statement is more detailed than the prior paper's declaration. It says separate research-specific informed consent was not obtained, while reporting that individuals agreed to photography at capture and organizations permitted research use. The earlier *Automation in Construction* manuscript/source document supports routine field monitoring, professional safety-monitoring context, metadata removal and alignment with Taiz University guidance, but does not itself provide the explicit individual-agreement wording or a separate permission record. Therefore the additional agreement/permission statements remain author-reported and require their underlying records or explicit author confirmation of the factual basis.

The current manuscript also records:
- no formal ethics approval identifier or documented institutional waiver/exemption;
- 31 annotations labelled Child across 22 images, without verified distinct-person ages;
- guardian permissions unavailable where applicable;
- no intended public release of raw photographs;
- rights-cleared, non-identifying derived material as the intended release scope.

These are substantive ethics/privacy/rights gates, not copy-editing matters. No approval, waiver, consent or blanket third-party license should be inferred. The author must resolve whether any released derived material could identify a person or expose source-identifying context.

## 8. Official Array guide status
The official 20-page Array Guide for Authors was inspected in V43-06C. It confirms:
- article type should be Regular Research Paper;
- abstract ceiling 250 words; current V43-06A abstract is 238 words;
- 1–7 keywords; current manuscript has six;
- 3–5 highlights, each ≤85 characters; current five highlights pass length checks;
- square-bracket numeric citations in first-citation order and LTWA journal abbreviations;
- a distinct dataset citation marker and a software citation when code is released;
- separate cited supplementary files, published exactly as received;
- editable Word/LaTeX submission source, not PDF alone.

The official-guide crosswalk already marks the reference list, software citation, clean supplement, author proof, rights/consent, title-page postal address and live portal inventory as open.

## 9. Final gate status
| Gate | Result |
|---|---|
| V30/V33/V34 target identity and numeric chain | **PASS** |
| Ten S1 figure captions versus V34-B manifest | **PASS 10/10** |
| Fourteen PDF artwork blobs versus V43-06A build manifest | **PASS 14/14** |
| V38-B 48-target summary versus main manuscript and S2 | **PASS for tested numeric anchors; 48 rows retained** |
| Supplement inventory | **INDEXED; clean release still open** |
| eSmarTA DOI-specific IEEE primary metadata | **OPEN — secondary corroboration only** |
| Array reference-list style conversion | **OPEN — major formatting defect** |
| Dataset marker / software reference | **OPEN** |
| Ethics, identifiable-person/minor and source rights | **CRITICAL OPEN** |
| Current V43-06A full-page visual proof | **OPEN — build says pending** |
| Author review of all AI-assisted material | **OPEN** |
| Zenodo identity/bytes/privacy/license | **DEFERRED by author instruction** |
| Submission readiness | **NO-GO** |

## 10. Next execution order
1. Obtain IEEE Xplore final records or final publisher PDFs for both eSmarTA references; finalize author order, pages, proceedings title, year and DOI from primary evidence.
2. Convert all 24 references to the official Array numeric style and LTWA abbreviations; normalize ref. [24] to the exact dataset marker and add a software reference only when supported by a verified archive.
3. Resolve author evidence for photography agreement, organizational permissions, child/minor privacy and source-specific redistribution rights; retain the no-formal-approval disclosure unless documentary evidence says otherwise.
4. Clean S1/S2 and main internal working/release-gate notes only after the corresponding gates close; rebuild editable DOCX and separate figure files from V43-06A.
5. Perform current-version full-page visual proof, including Figure 4 text legibility, equations, tables, all 14 artwork files, S1/S2 and declarations.
6. Complete author proof, title-page postal address, publisher declarations and live transfer-inventory comparison.
7. Perform Zenodo DOI/byte/file inventory/privacy/license checks last, then seek explicit author approval before any portal action.

**No new inference, retraining, data/annotation modification, Test access or scientific-result modification occurred during V36-E.**
