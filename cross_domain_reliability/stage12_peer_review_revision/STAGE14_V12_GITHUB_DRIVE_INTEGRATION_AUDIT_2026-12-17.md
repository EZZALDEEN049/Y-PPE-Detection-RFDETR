# Stage 14 — GitHub/Drive recovery and V12 integration audit
**Date:** 17 December 2026 (UTC+3)  
**Manuscript:** RINENG-D-26-23702  
**Repository:** EZZALDEEN049/Y-PPE-Detection-RFDETR  
**Branch:** `revision/stage14`  
**Audit basis:** branch HEAD and recursive tree, Stage 14 v08 README and manifests, reviewer crosswalk/closure register, Google Drive candidate files dated 16 December 2026.  
**Disposition:** READ-ONLY AUDIT RECORD. No manuscript, response, supplementary file, figure, dataset, label, split, checkpoint, or training artifact was modified by this audit.

## 1. Exact GitHub recovery point

- Current branch HEAD at audit time: `fa7ba3df17abd09a2191329c095e74b457d7631f`.
- HEAD commit time: 2026-12-16 22:22:18 UTC (17 December 01:22:18 UTC+3).
- HEAD message: `Add paired image resampling by class presence and annotated scale, with aggregate tables`.
- Parent commit: `630b2ffa99958a0d6ffc04a0f03204febd149ff2`, which records Stage 14 Checkpoint 10 and v11.
- The Stage 14 v08 README still labels **v11** as the current manuscript checkpoint. It states that the v11 private archive is to be checked against `Revision_v11.sha256`; it does not identify a v12 manuscript archive or a v12 final release.

The latest commit adds only `analyses_v12/README.md`, `Table_S14.csv`, `Table_S15.csv`, and `size_matching.py`. It does not update the manuscript, reviewer response, Supplementary Methods, figure manifest, or Stage 14 README. The recursive branch tree contains no separate figure-comments/figure-review-notes file and no `RINENG_Revision_v12.zip` or v12 checksum manifest.

## 2. V12 analysis artifacts found

Location: `cross_domain_reliability/stage12_peer_review_revision/stage14_v08/analyses_v12/`

- `Table_S14.csv`: class-specific positive/negative image support and matched size-bin counts.
- `Table_S15.csv`: paired image-selection sensitivity results for the two training directions and three seeds.
- `size_matching.py`: analysis implementation.
- `README.md`: method description and limitations.

The code specifies 500 resampling draws (seed 20261217), checks hashes for the 12 archived evaluation NPZ files and both frozen dataset manifests, and asserts reconstruction of all 12 archived macro AP values within 1e-10 before producing the sensitivity results. These are code-level checks; this audit did not execute the script because the private NPZ archives and frozen dataset roots were not available in the audit workspace.

### Results recorded in the committed tables

- Y-trained direction: full gap 0.16997; presence-matched gap 0.17676; presence-plus-size-matched gap 0.12900; change from presence-only to presence-plus-size matching -0.04776; empirical 5th–95th percentile range -0.07397 to -0.02046.
- C-trained direction: full gap 0.16968; presence-matched gap 0.16337; presence-plus-size-matched gap 0.15330; change -0.01007; empirical 5th–95th percentile range -0.02417 to 0.00415.
- Table S14 reports only four positive images used for `no_boots` after size-bin matching (two small, two medium; none large).

The README explicitly states that these percentiles are not confidence limits and that the post hoc selection procedure cannot isolate a causal effect of object size or training policy. The results must be described as image-selection sensitivity, not a causal size effect or a new independent test set.

**Integration status:** Table S14 and S15 are committed as analysis CSVs, but neither appears in the 16 December G06 manuscript candidate nor in the available v07 Supplementary Methods documents. No table callouts, methods text, discussion, limitations, response cross-references, or figure updates for these tables were found in those candidate documents. `Matched_draws.csv`, which the script is written to generate, was not found in the GitHub tree or the targeted Drive search.

## 3. Reviewer-comment crosswalk

The original editor decision contains 13 formal items: R1.1–R1.5 and R2.1–R2.8.

| Disposition | Items | Count |
|---|---|---:|
| Closed within available evidence and explicit limits | R1.1, R1.2, R1.3, R1.5, R2.1, R2.3, R2.7 | 7 |
| Partially addressed | R1.4, R2.4, R2.5, R2.6, R2.8 | 5 |
| Experimentally unfulfilled | R2.2 | 1 |

This is a work-package disposition, not a percentage of scientific completion. R2.2 remains experimentally unfulfilled; R2.5 has no controlled training/data intervention; R2.8 has no separate standard-augmentation training control. No diagnostic analysis is to be described as a substitute for those experiments.

The permanent closure register states that completed work packages are not to be repeated absent contradictory evidence, a reproducibility defect, a factual/citation error, or a material manuscript change. R1.2/R2.3 remain closed within their disclosed limits; historical row-level exclusion-manifest recovery is a separate provenance task.

## 4. Google Drive R2.2 candidate reconciliation

Found and read the 16 December candidate files:

- G06 editable manuscript: `RINENG-D-26-23702_G06_Manuscript_R2.2_Integrated_Candidate_2026-12-16.docx`.
- G06 line-numbered PDF: `RINENG-D-26-23702_G06_LineNumbered_R2.2_Candidate_2026-12-16.pdf`.
- G07 response: `RINENG-D-26-23702_G07_Response_R2.2_Candidate_2026-12-16` and its PDF.

The R2.2 replacement text is integrated in the candidate G06/G07 pair and correctly states that RF-DETR did not yield a completed, protocol-matched held-out comparison. It does not claim architecture-independent degradation.

**Critical synchronization defect:** the G07 candidate still describes its reference manuscript as the v07 PDF with continuous line numbering 1–800. The newly rendered 16 December G06 line-numbered candidate PDF contains sequential line markers through 829 in its extracted text. The G07 document also retains a revision-control note saying that all anchors must be recalculated against the final rendered line-numbered PDF. Therefore the candidate response is not yet synchronized to its candidate manuscript. The 13 response headings are present, but this is not an anchor-by-anchor pass.

The candidate G06 manuscript and the available v07 Supplementary Methods do not contain Table S14 or Table S15. No updated Supplementary Methods candidate dated 16 December was found in the Stage 14 candidate folder.

## 5. Existing package and submission gates

The 16 December QA assessment confirms that the **19-file v07 package** (manuscript, response, supplement, and six figures in PNG/PDF) was copied to a separate Drive candidate folder and its SHA-256 metadata matched the source package. This proves copy integrity for that v07 package only. It does not prove that the new V12 analysis tables, the R2.2 candidate, or a complete updated supplementary package have been integrated and verified.

The 16 December QA assessment and permanent closure register keep submission status at **HOLD**. Open non-reviewer gates include:
1. Documentary basis for ethics/consent determination and permissions for primary field images and reuse/redistribution.
2. Confirmation of source-image identifiability and metadata-removal statements.
3. Current Results in Engineering Guide for Authors and live Editorial Manager revision/file-type requirements.
4. Final author approval of the exact G06/G07/Supplementary/figure package.
5. Full anchor-by-anchor semantic verification of the response against the final line-numbered PDF.
6. Final package SHA-256 manifest and immutable release after approval.
7. Editorial Manager upload and post-upload file-list/PDF verification.

A separate figure-comments/figure-review-notes file was not located in the audited GitHub tree or the targeted connected Drive searches. This is a search result, not proof that no copy exists elsewhere.

## 6. Non-destructive next actions

1. Preserve v07 and the 16 December R2.2 candidate files unchanged as historical/candidate artifacts.
2. Integrate Tables S14–S15 into a separately versioned Supplementary Methods and manuscript only after the underlying archived inputs and analysis output are independently reproduced and checked; add the post hoc, non-causal, non-confidence-interval interpretation.
3. Locate the separate figure-comments file or create a new controlled register; then reconcile every figure, caption, in-text callout, source file, and response reference.
4. Regenerate the final line-numbered G06 PDF from the approved editable source, determine its actual final line count, and re-anchor all 13 G07 responses against that exact PDF.
5. Read back the complete updated G06/G07/Supplementary/figure package, run structural and content checks, compute a new SHA-256 manifest, and obtain author approval.
6. Keep R2.2, R2.5, and R2.8 explicitly unfulfilled unless the corresponding experiments are actually completed and evaluated under defensible matched protocols.

**No new training, inference, threshold tuning, checkpoint reselection, label/split modification, or primary-metric recomputation was performed in this audit.**

## 7. Superseding update — recovered V12 candidate and current clean package (17 December 2026)
The earlier Sections 1–6 above record the pre-recovery state and are retained as historical audit context. They are superseded where they state that S14/S15 could not be reproduced, that the V12 manuscript/supplement/response were not integrated, or that the V12 line anchors remained unchecked. The subsequent recovery and V12 assembly are documented in `STAGE14_V12_RECOVERY_AND_S14_S15_REPRODUCTION_REPORT_2026-12-17.md` and the PDF/anchor audit in `STAGE14_V12_V08_LINE_ANCHOR_AUDIT_2026-12-17.md`.

Current verified position:
- S14/S15 independent reproduction: CLOSED. Twelve original NPZ archives and validation inputs were recovered; twelve validator macro AP values were reconstructed within 1e-10; 500 paired draws, Tables S14/S15, and Matched_draws.csv were regenerated.
- V12 manuscript integration: candidate completed. The V12 manuscript contains §3.6.1 and the reproduced S14/S15 aggregate results and limitations.
- Supplement integration: candidate completed. Supplementary Methods V08.1 contains S14, Table S14, S15, and Table S15.
- Response integration: V08.1 response contains all 13 formal comment identifiers and the updated S14/S15 discussion in R1.4/R2.4/R2.5 while preserving partial statuses.
- Numeric anchor check: 50 page/line ranges were checked against the rendered 32-page/863-line V12 PDF; known page-span discrepancies were corrected in V08.1.
- Semantic response crosswalk: completed for all 13 comments and committed as `STAGE14_V12_V08_1_SEMANTIC_RESPONSE_CROSSWALK_2026-12-17.md`; no material response-to-manuscript contradiction was identified within the declared scope.
- Current clean V12 manuscript, V08.1 response, V08.1 supplement, six figure PNG/PDF assets, and reproduced S14/S15 outputs have provider SHA-256 values recorded in `STAGE14_V12_CLEAN_CANDIDATE_SHA256SUMS_2026-12-17.txt`.
- Figure source-PNG correspondence to embedded manuscript images remains PASS under the prior SSIM audit; separate PDF/PNG pixel-equivalence remains OPEN and is not inferred from checksums.
- Author scope decision: the previously handled SFD/project-coordination matter is CLOSED BY PRIOR PROJECT DECISION and must not be reopened. Carry forward the original ethics/image-governance declaration unchanged; do not initiate new SFD contact or ethics follow-up. This does not invent approval or rights claims.
- Journal-specific Guide for Authors content and account-specific Editorial Manager file inventory were not retrieved; no journal upload, compiled Editorial Manager PDF approval, or exact-package author approval is recorded.

**Current disposition:** V12/V08.1 is a coherent, semantically cross-checked candidate with a current clean-file checksum manifest. It is not yet an author-approved or Editorial-Manager-approved final submission release. Preserve all prior completed work; do not revert to the pre-recovery blockers in Sections 1–6 without checking the superseding reports.