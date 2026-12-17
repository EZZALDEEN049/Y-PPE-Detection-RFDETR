# G06 Figure Comment and Visual QA Register — Stage 14
**Date:** 17 December 2026  
**Manuscript:** RINENG-D-26-23702  
**Candidate:** G06 R2.2 integrated candidate, 16 December 2026  
**Status:** Visual inspection of six PNG assets completed; final PDF-equivalence, rights/provenance, and final line-numbered-package checks remain open.

## Scope
This register was created because no standalone figure-comments file was located in the audited GitHub branch or targeted Google Drive searches. It is a controlled audit record, not a claim that an earlier missing file was recovered. The six PNG assets in the Drive folder `RINENG G06 Figure Assets 2026-12-11` were visually inspected. Matching PDF files exist in the same folder, but visual pixel-level equivalence between PNG and PDF exports has not yet been established.

## Figure-by-figure register

| Figure | PNG asset | PDF counterpart | Caption/content consistency | Visual inspection | Remaining checks |
|---|---|---|---|---|---|
| 1 | `Fig1_experimental_workflow.png` | `Fig1_experimental_workflow.pdf` | Caption describes harmonization, six YOLO11m runs, bidirectional evaluation, and post-evaluation diagnostics; matches visual flow. | Flow is legible; arrows show sequence from datasets through harmonization/training/evaluation to diagnostics. | Confirm exact PDF/PNG equivalence, source/editability, caption callout, and rights. |
| 2 | `Fig2_semantic_harmonization.png` | `Fig2_semantic_harmonization.pdf` | Nine canonical classes and excluded categories match §2.2 and caption. | Table is legible; labels and exclusion note visible. | Confirm PDF/PNG equivalence, mapping against final class manifest, caption callout, and rights. |
| 3 | `Fig3_cross_domain_map5095.png` | `Fig3_cross_domain_map5095.pdf` | Displayed means 0.291, 0.121, 0.252, 0.082 match the manuscript's primary mAP50:95 means. | Axis, legend, labels, and error bars are legible. | Confirm error-bar definition remains sample SD, PDF/PNG equivalence, data-to-source CSV provenance, callout, and rights. |
| 4 | `Fig4_seed_level_domain_gaps.png` | `Fig4_seed_level_domain_gaps.pdf` | Three seed-level gaps per source and approximately 0.170 mean lines match reported values. | Seed labels, markers, legend, and mean lines are legible. | Confirm exact source values and PDF/PNG equivalence; verify the mean-line labels and caption callout. |
| 5 | `Fig5_ppe_negative_state_recall.png` | `Fig5_ppe_negative_state_recall.pdf` | Four train/test groups and class recall pattern match §3.3; no_boots is zero in Y→C, C→C, and C→Y. | Bars, labels, legend, and uncertainty bars are legible. | Confirm error bars are the stated sample SD, exact values against primary metrics CSV, PDF/PNG equivalence, and callout. |
| 6 | `Fig6_consensus_false_negative_rate.png` | `Fig6_consensus_false_negative_rate.pdf` | Displayed consensus FN rates (83.8%, 92.2%, 100.0%; 92.9%, 96.6%, 100.0%) match Table 5. | All bars and percentage labels are legible. | Confirm exact source counts, PDF/PNG equivalence, callout, and rights. |

## Cross-figure checks
- Manuscript contains six figure captions (Figures 1–6); the asset folder contains six PNG and six PDF files with matching figure numbers.
- No V12 analysis table requires a new figure at this stage; S14/S15 are tabular outputs.
- No visual redesign is recommended on the evidence currently inspected.
- This inspection does not certify original-source rights, permissions, absence of identifiable persons in underlying images, or license compatibility.
- The final approved G06 file must be checked again after any content changes to ensure numbering and callouts remain correct.

## Required closeout
1. Confirm PDF counterparts visually match the inspected PNGs.
2. Trace every plotted value to the frozen source tables/CSV and record exact file/hash provenance.
3. Confirm each figure callout appears in the final manuscript and the numbering is sequential.
4. Verify rights/permissions and whether any depicted person is identifiable; do not infer permission from a dataset-code license.
5. Repeat the check on the final V12 export and include the figure assets in the final checksum manifest.

## V12 clean-candidate checksum reconciliation — 17 December 2026
The six PNG source assets and six PDF counterparts were re-read from the connected Stage 14 figure folder. Google Drive file metadata returned SHA-256 values for all twelve files. These exact hashes are recorded in `STAGE14_V12_CLEAN_CANDIDATE_SHA256SUMS_2026-12-17.txt` alongside the current clean V12 manuscript, V08.1 response, V08.1 supplement, and reproduced S14/S15 outputs.

| Figure | PNG SHA-256 | PDF SHA-256 |
|---|---|---|
| Fig. 1 | `0efac17df0909e8ebbb2221105a458ab6b59ac8d237394f8c7436deddbf28614` | `87840f931f9ae701b72e1d588df5c8d907cda458f8ca0a419909d9dfa51fd3f7` |
| Fig. 2 | `08a5f147947a30875a30f51392f81f8b183778fa0ceafd9ae417a1d7dc08ff27` | `c6201f00c3b166ae0cd2445a8b1116d65db6d8aa75e74fda10b69807ead31a35` |
| Fig. 3 | `001784a7ebea3ae7cc9cbbed8a8fe0399ee2461960f93247d774b7fefe8fbe77` | `3c424672a55a39f99129876225763650869e3a82cfe5fca9b275656522407854` |
| Fig. 4 | `d79e6f24bd115fed0c6e3c4791c75882af53a82d72648c4991754bc87157b7f5` | `74de3c4e577861ce66d0b2214c223abcb98ff77cded1e5d6f3214e27632d0870` |
| Fig. 5 | `f2ca18e7fb38d1b649e06ecf52d469871796e9d01cbdc2c588e5f510a618150b` | `3d480c4390d3074171684b2d02a22a5debc96fc58bccfe966d6157e33795d44b` |
| Fig. 6 | `7a7febca13c334e81b3e24c3ae55e6b1ca8c24570d162403704a0937ecf6ccbf` | `564cf36c2d7298edc0d69f7d75b9b97bd52f3de4fb7e18189b51798761f3440a` |

**Interpretation:** byte-integrity fingerprints are now recorded for both formats. Matching SHA-256 values are not expected between PNG and PDF and do not prove visual equivalence. The previously recorded SSIM comparison relates the six PNGs embedded in the V12 DOCX to the PNG source assets (0.9971–0.9992); it does not establish pixel-level equivalence between each separate PDF counterpart and its PNG. That PDF/PNG visual-equivalence check remains OPEN and must not be marked PASS by inference.

## Updated disposition
- V12 embedded-image to source-PNG correspondence: PASS (per prior image comparison).
- SHA-256 metadata for six PNGs and six PDF counterparts: PASS (recorded in current candidate manifest).
- Separate PDF/PNG visual equivalence: OPEN.
- Caption, numbering, and manuscript in-text callout presence: PASS per V12 PDF audit.
- Figure rights/provenance and person-identifiability clearance: not reassessed here; no new rights claim is made.