# Stage 14 — V11/G06 candidate vs editor decision and G07 response audit
**Date:** 17 December 2026 (UTC+3)  
**Manuscript:** RINENG-D-26-23702  
**Journal:** Results in Engineering  
**GitHub branch:** `revision/stage14`  
**Disposition:** READ-ONLY reconciliation; no manuscript, response, supplement, figure, dataset, or training artifact was modified.

## 1. Controlling editorial source recovered

The original editor email was recovered from Gmail:
- Subject: `Your Submission`
- Date: 30 November 2026, 04:51:30 UTC
- Editor: Matt Liu, Scientific Handling Editor
- Decision: major revision
- Resubmission deadline stated in the letter: 20 December 2026.

The original email contains five numbered Reviewer 1 comments (R1.1–R1.5) and eight numbered Reviewer 2 comments (R2.1–R2.8), for 13 formal numbered comments. The unnumbered reviewer-summary paragraphs in the email are introductory summaries and are not additional numbered comments.

## 2. Candidate files inspected in Drive

- G06 line-numbered manuscript candidate DOCX: `RINENG-D-26-23702_G06_LineNumbered_R2.2_Candidate_2026-12-16` (Drive ID `1Y0BdwmyF8doBgWsMXMjWtzMoAs-JkoVIHzrQ0UmpFsw`).
- G06 line-numbered PDF candidate: `RINENG-D-26-23702_G06_LineNumbered_R2.2_Candidate_2026-12-16.pdf` (Drive ID `1zgppPqMQa-JrinUGEr-RSsToUc6j68IK`).
- G07 response candidate: `RINENG-D-26-23702_G07_Response_R2.2_Candidate_2026-12-16` (Drive ID `1FRkM4Ku7fObq2gqdmDPMcHJL6TlVwWdaTdKEkulR-to`).
- Supplementary Methods v07: `RINENG-D-26-23702_G06_Supplementary_Methods_v07_2026-12-15.docx` (Drive ID `1KoeE0JdQLLOGQXMa7tjz7YG5r4fFkPJL`).
- Permanent Reviewer Closure Register (16 December 2026): Drive ID `1tG9ex6pE5eBew3-d0ug6Mly1wTdl519Bw8_0nD0U3LM`.
- Submission QA Gate Assessment (16 December 2026): Drive ID `1A_r8oEbTAkxuL6jh7-yp8BH-4waXJiMO-ZZZ3UpHJqQ`.

These are separately versioned candidates, not an approved final submission release.

## 3. Thirteen-comment response inventory and disposition

The G07 candidate contains exactly the 13 numbered headings R1.1–R1.5 and R2.1–R2.8, with original-comment text, response text, change summaries, status statements, and page/line anchors.

| Comment | G07 disposition | Reconciliation |
|---|---|---|
| R1.1 | Addressed by revised framing | Introduction/contribution framing is present in G06. |
| R1.2 | Addressed within evidence limits | Harmonization, 108-panel semantic audit, filtering and structural audits are disclosed; no independent second-rater agreement or full contextual equivalence is claimed. |
| R1.3 | Addressed | The two reviewer-suggested YOLOv10/Transformer studies are discussed critically in §1.1 and listed as references [30]–[31]. |
| R1.4 | Partially addressed | Additional diagnostics are reported; no controlled intervention or causal decomposition establishes the failure mechanism. |
| R1.5 | Addressed within conditional estimands and limits | Degenerate object-level bootstrap intervals are marked non-informative; image-level complete-failure endpoint and image-level mAP bootstrap are described. |
| R2.1 | Addressed by revised framing | The manuscript narrows novelty to evaluation-oriented reliability analysis. |
| R2.2 | Experimentally unfulfilled; scope amendment integrated | G06 explicitly restricts evidence to YOLO11m and discloses no completed protocol-matched RF-DETR comparison. |
| R2.3 | Addressed within available evidence and limits | Semantic, structural, and image-review evidence is reported without claiming full equivalence or independent inter-rater reliability. |
| R2.4 | Partially addressed | Additional uncertainty reporting is present; sparse class support and lack of new independent sites/images remain. |
| R2.5 | Partially addressed | Diagnostics exist, but no controlled training/data intervention (matched sampling, reweighting, or equivalent) was completed. |
| R2.6 | Partially addressed | Checkpoint and diagnostic analyses are present; causal learning-failure mechanism remains unestablished. |
| R2.7 | Addressed for detector-level metrics only | Precision, recall, FNR, F1, FPPI and consensus misses are reported; operational/field validation is not claimed. |
| R2.8 | Partially addressed | best.pt sensitivity and last.pt rationale are present; no separate standard-augmentation control was completed. |

**Correct count:** seven scoped work items are administratively closed (R1.1, R1.2, R1.3, R1.5, R2.1, R2.3, R2.7); six remain open/partial (R1.4, R2.2, R2.4, R2.5, R2.6, R2.8). This is not a claim that all reviewer requests were experimentally fulfilled.

## 4. Critical line-number synchronization defect

The historical G06 v07 line-numbered PDF (15 December) has a continuous line-number sequence ending at **800**. The new 16 December G06 R2.2 candidate PDF is 30 pages and its extracted line-number sequence ends at **829**.

The G07 R2.2 candidate still contains numerous pre-existing anchors from the v07 response. The extracted final page/line anchors in G07 include:
- R1.1: pp. 1–4, lines 6–118; p. 28, lines 681–694.
- R1.2: pp. 5–8, lines 136–218; pp. 10–11, lines 283–316; p. 20, lines 451–472; pp. 26–27, lines 619–670; p. 28, lines 695–709.
- R1.3: pp. 2–4, lines 52–118; p. 30, lines 796–800.
- R1.4: pp. 16–17, lines 404–420; pp. 20–24, lines 451–574; pp. 25–27, lines 575–670.
- R1.5: p. 12, lines 326–347; pp. 13–15, lines 376–397; pp. 17–19, lines 421–450; pp. 22–24, lines 527–574.
- R2.1: same high-level contribution anchors as R1.1.
- R2.2: p. 4, lines 121–128; p. 26, lines 638–644; p. 27, lines 693–700.
- R2.3: same harmonization/filtering anchors as R1.2.
- R2.4: p. 12, lines 326–347; pp. 17–19, lines 421–450; pp. 22–24, lines 527–574; pp. 26–27, lines 619–670.
- R2.5: pp. 20–21, lines 451–505; pp. 22–24, lines 527–574; pp. 26–27, lines 619–670.
- R2.6: pp. 16–17, lines 404–420; pp. 21–22, lines 506–535; pp. 22–24, lines 527–574; pp. 25–27, lines 575–670.
- R2.7: p. 10, lines 257–275; pp. 22–24, lines 527–574; pp. 26–27, lines 619–670.
- R2.8: pp. 8–9, lines 219–244; pp. 21–22, lines 506–535; pp. 26–27, lines 619–670.

The 16 December amendment record explicitly says that the three R2.2 insertion anchors were recalculated. It does not document a full re-anchoring of all other 12 responses. Since the candidate PDF now carries 829 numbered lines rather than 800, the G07 response must be re-anchored in full against the final rendered PDF. Do not reuse the old line references merely because their page/line ranges look plausible.

The Drive text extraction does not preserve a reliable spatial mapping from every PDF line number to its exact sentence. Therefore this audit confirms the continuous line-number count and response-anchor inventory, but does **not** claim a complete visual, anchor-by-anchor semantic verification. That verification requires the final rendered PDF page layout and line-number column.

## 5. V12 analysis tables are not integrated

The GitHub branch contains:
`cross_domain_reliability/stage12_peer_review_revision/stage14_v08/analyses_v12/`
- `Table_S14.csv`
- `Table_S15.csv`
- `size_matching.py`
- `README.md`

The candidate G06 manuscript does not cite S14 or S15. The available Supplementary Methods v07 contains sections S1–S13 and Tables S1–S7; it does not contain S14 or S15.

The analysis README requires the original twelve Stage 11E2 NPZ archives, validation CSV, and two frozen dataset roots; it verifies archive/manifest hashes and requires reconstruction of all twelve original macro AP values within 1e-10 before generating the sensitivity output. Those private raw inputs were not available in this audit environment, and `Matched_draws.csv` was not found. Consequently, the analysis has not been independently rerun here. The CSVs must not be represented as independently reproduced in this audit.

The committed table values are:
- Y-trained mean gap: full 0.16997; presence-matched 0.17676; presence-plus-size-matched 0.12900; paired change -0.04776 (empirical 5th–95th percentile range -0.07397 to -0.02046).
- Construction-PPE-trained mean gap: full 0.16968; presence-matched 0.16337; presence-plus-size-matched 0.15330; paired change -0.01007 (empirical 5th–95th percentile range -0.02417 to 0.00415).
- Table S14 reports only four positive no_boots images used after size matching (two small and two medium; no large images).

If independently reproduced, these tables can support a **post hoc image-selection sensitivity** statement. They cannot establish a causal object-size effect, a causal training-policy effect, or a new independent test cohort. The empirical 5th–95th percentiles are not confidence intervals.

## 6. Figure assets and caption audit

The G06 manuscript contains six figure captions (Figures 1–6). The Drive figure-assets folder contains matching PNG and PDF assets for each figure (12 files total). The six PNG assets were visually inspected in this audit:
- Figure 1: workflow; matches the stated two-dataset harmonization, six YOLO11m runs, bidirectional evaluation, and post-evaluation diagnostics.
- Figure 2: nine-class mapping; matches the stated canonical classes and excluded categories.
- Figure 3: aggregate mAP50:95 bars; displayed values (0.291, 0.121, 0.252, 0.082) match the manuscript's primary means.
- Figure 4: seed-level domain gaps; the plotted three seed values and approximately 0.170 mean lines are consistent with the reported summary.
- Figure 5: negative-state recall; the four train/test-direction groups and zero no_boots recall in three of the four groups match the manuscript's described pattern.
- Figure 6: cross-domain three-seed consensus false-negative fractions; displayed rates (83.8%, 92.2%, 100.0%; 92.9%, 96.6%, 100.0%) match the manuscript's Table 5 values.

No standalone figure-comments/figure-review-notes file was located in the targeted GitHub tree or the connected Drive searches. The assets and captions can be matched by figure number and filename, but a controlled figure-comment register is still required to document final checks of visual text legibility, figure-to-caption consistency, PDF/PNG equivalence, in-text callouts, and source/permission records. This is a search result, not proof that no copy exists elsewhere.

## 7. Exact V12 integration work required

1. **Analysis reproducibility gate:** recover the twelve archived NPZ files, archive-validation CSV, and frozen dataset roots; run `size_matching.py`; verify hashes, all twelve AP reconstructions (tolerance 1e-10), generated `Matched_draws.csv`, and exact Table S14/S15 regeneration. If inputs cannot be recovered, keep S14/S15 as unverified exploratory outputs and do not insert them as verified results.
2. **Supplementary Methods:** create a separately versioned next supplement containing new §§S14–S15, method, sample-support table, result table, code/seed/input provenance, and explicit post hoc/non-causal/non-confidence-interval limitations. Preserve v07 unchanged.
3. **Main manuscript:** only after Gate 1, add a concise post hoc image-selection sensitivity subsection/callout (most naturally under §3.6, with method detail in §2.9 or a new numbered subsection); report both training directions separately and state the very sparse no_boots matched support. Update Discussion/Limitations to state that this sensitivity does not isolate size causality or training effects.
4. **G07 response:** update R1.4, R2.4, and R2.5 only to the extent the reproduced tables materially support their points. Keep R1.4 and R2.5 partial because no causal controlled intervention was completed; keep R2.4 partial because independent sample/site support remains sparse. Preserve R2.2 and R2.8 as explicitly unfulfilled experiment requests.
5. **Figure comment register:** create or recover a controlled standalone register for Figures 1–6; record the six inspected PNGs, their PDF counterparts, exact captions, callouts, legibility, consistency, and rights/provenance status. Do not alter figures unless a specific discrepancy is documented.
6. **Line-number release:** render the approved final G06 PDF only after all content changes, confirm its page count and full sequential line numbering, then recalculate and visually verify every page/line anchor in all 13 G07 responses against that exact PDF.
7. **Cross-file QA:** verify all main-text table/figure callouts, supplementary references, reference numbering, equations, captions, declarations, and exact upload filenames. Generate new SHA-256 manifests only for the approved immutable V12 package.
8. **Submission gates:** retain HOLD pending ethics/permission documentation, image-identifiability/metadata verification, live journal/Editorial Manager file-designation checks, and author approval of the exact file set.

## 8. Preservation and scope

- Keep the historical v07 package, its 19-file checksum-verified copy, and its original manifests unchanged.
- Keep the 16 December G06/G07 R2.2 candidate files unchanged as candidates.
- Keep the GitHub V12 analysis CSVs and code unchanged pending input recovery and independent reproduction.
- No model training, inference, threshold tuning, checkpoint reselection, dataset modification, relabeling, split modification, or primary-metric recomputation was performed.
- Submission status remains **HOLD**.
