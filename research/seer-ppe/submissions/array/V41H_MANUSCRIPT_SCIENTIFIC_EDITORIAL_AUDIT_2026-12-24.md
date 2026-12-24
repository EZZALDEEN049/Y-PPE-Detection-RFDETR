# V41-H — Manuscript scientific, numerical and editorial audit

**Date:** 2026-12-24  
**Input:** exact V40 reconstructed package; main DOCX, S1 DOCX, S2 DOCX, internal QA and V38-B evidence records.  
**Disposition:** Audit tranche completed. A small number of verified editorial/data-availability corrections are specified; no numerical results or original research data changed.

## 1. Numerical consistency checks

- M0 detection counts: TP 3,297; FP 806; FN 174; predictions 4,103; GT 3,471. Recalculated micro-precision = 0.803558, recall = 0.949870, F1 = 0.870610; manuscript/table values 0.8036/0.9499/0.8706 agree.
- M1: TP 3,261, FP 802, FN 172; recalculated P/R/F1 = 0.80261/0.94990/0.87010; table values agree within rounding.
- M2: TP 2,894, FP 724, FN 155; recalculated P/R/F1 = 0.79989/0.94916/0.86822; table values agree within rounding.
- M0 macro-F1 = 0.8678 is reported in the text and S2.10; the archived per-class metric summary is the required source of truth.
- Historical ten-target endpoint: mean Spearman 0.5416, mean Kendall tau-b 0.4239, top-four overlap 2.6/4 = 65%; main Table 4 and conclusion agree.
- V38-B: 48 fixed targets / 24 images; 45 estimable; 3 undefined; mean rho 0.648979, tau-b 0.519741, top-four overlap 66.67%; image-balanced rho 0.650758; descriptive interval 0.594957–0.704350. Main abstract, Table 5, S2.2 and independent summary agree to stated precision.
- Paired operator comparison: 14 paired cases; gray rho 0.6943, blur rho 0.4811, difference −0.2132; 10 lower and 4 higher under blur. Main text, Table 6, S2.6 agree.
- Progressive curves: 11/12 targets evaluable; 264/264 AUC curves; saliency favorable to mean of ten random orders 11/11 for both deletion and insertion; mean differences −0.4084 and +0.3720. Main text, Table 6 and S2.7 agree.
- Deletion-floor limitation: 10/11 targets reach operational floor at first nonzero modification fraction; discussion and conclusion appropriately qualify AUC discrimination.
- Post hoc residual: 45 gray targets / 720 regions; 15 blur targets / 240 regions; 14 paired; paired means 0.01833 vs 0.01551; difference −0.00283 and image-block interval −0.01774 to 0.00619. Main text points to S2.13; full S2.13 raw-score and denominator details must remain explicitly secondary and post hoc.

**No numerical correction is justified by this audit.** All reported numerical changes should continue to be made only from the archived ledgers, never by hand-editing rounded manuscript values.

## 2. Critical cross-document consistency findings

### H-1 — Data availability / Zenodo version mismatch (MAJOR)
The manuscript says the v1 Zenodo archive contains the original numerical archive, then states S2.13 has not been verified against v1. Project records show a separate v2 candidate (44 files, 43 manifest hashes verified, offline reproduction PASS for S2.12/S2.13) but it has not been published and no v2 DOI exists. Do not cite a candidate as a published archive. The present wording is honest but incomplete because it does not explain that a technically verified unpublished candidate exists.

**Correction recommended now:** retain the v1 DOI and add a precise statement that S2.13's supporting data/code are preserved in a separately preflighted but not yet publicly released archive candidate; therefore they are not currently represented by the cited v1 record. State that the candidate will be deposited only after rights/privacy review. This avoids claiming v2 publication or silently implying that v1 contains S2.13.

### H-2 — AI declaration is not submission-ready (CRITICAL)
The current declaration states the author reviewed only part of AI-assisted content. The Methods section describes AI-assisted code drafting, plotting-script preparation, literature checks and schematic assistance, while Figures 1–3 captions mention ChatGPT plotting-code assistance without historical model versions. Figure 4 names GPT-6.2. This is transparent but cannot be changed to full-review language until the author actually reviews all retained AI-assisted content. Do not guess missing historical versions. Add a distinction between AI-assisted code drafting and deterministic plot rendering from archived data, and retain the limitation that historical versions were not recorded.

### H-3 — Single-author CRediT and funding/conflict statements (AUTHOR CONFIRMATION)
CRediT contains 12 roles for the sole author. This is internally consistent but remains an author attestation. Roboflow Research Plan/50 credits are described as non-cash support and repeated in competing-interest disclosure; retain only if accurate for the relevant study period. The official Elsevier Declaration of Interests generated Word file is not included.

### H-4 — Ethics and image governance (PROJECT DISCLOSURE CLOSED; EDITORIAL RISK RETAINED)
The V41-E adopted paragraph should replace the older manuscript ethics paragraph only if the wording is checked against the source thesis and author-attestation records. Do not claim formal approval/exemption, separate research consent, guardian permissions, verified ages, or 31 distinct children. Array editorial applicability remains a publisher decision; project closure does not imply journal pre-approval.

## 3. Scope and interpretation corrections

- Use 'development-exposed Validation cohort' consistently; avoid calling it independent validation or external testing.
- Preserve conditional estimand language: 45 estimable selected detections, not all detector outcomes; false negatives, unmatched false positives, subthreshold and undersized candidates are excluded.
- Preserve the distinction between operational LOST score=0 and internal model response; do not call LOST proof of absence of visual evidence.
- Preserve the distinction between normalized fine/coarse density comparison and raw-score coarse-versus-sum-of-singletons residual; the latter is not a causal interaction decomposition.
- Keep the deletion-floor limitation prominent in Abstract, Results, Discussion and Conclusion.
- Do not present random-order AUC comparisons as independent faithfulness or superiority benchmarks; ranking and evaluation use related perturbation responses.
- Do not claim worker-level PPE compliance, person–PPE association, task-specific adequacy, causal explanation correctness, safety impact, or site generalization.

## 4. Editorial and technical findings

- Main manuscript includes four figures, six tables, seven numbered display equations and 24 numbered references.
- S1 includes ten historical paired-map figures; S2 contains the V38-B extension and post hoc diagnostics.
- The 14 separate artwork PDFs exist and are one-page vector PDFs with embedded fonts (previous V41-C file-level check).
- Citation parser must expand en-dash ranges (e.g., [7–9]); all 24 bibliography entries are cited at least once. This is not proof of claim-level source support.
- The title uses 'Consistency' but the results are heterogeneous; the text appropriately qualifies consistency as conditional and variable. Avoid changing title unless a substantive editorial case emerges.
- The abstract has 238 whitespace-delimited words, six keywords, and four highlights below the 85-character cap.
- Equations (1)–(7) must be visually checked in the final Word/PDF pair; extracted paragraph text does not expose all equation objects. This audit did not independently re-derive every equation from source code.
- The exact source-image permissions and all rights to derivative visuals remain governed by V41-F; do not include Case C/PWP-dependent pixels or unresolved third-party source imagery in public release.

## 5. Required correction set for a working revision

1. Insert the V41-E ethics/image-governance paragraph, preserving all limitations and author-attribution wording.
2. Revise Data availability to distinguish published v1 from the unpublished v2 candidate; do not add a v2 DOI before deposit.
3. Retain current AI disclosure until the author completes review; add no full-review claim. Clarify deterministic plot rendering from archived numerical values and historical model-version limitations.
4. Review Figure 1–3 captions to accurately distinguish AI-assisted plotting-script drafting from actual figure rendering; identify historical model versions only if recorded.
5. Verify Figure 4 caption says it is a conceptual schematic, not a validated workflow or AI-generated research result.
6. Do not modify numerical results, target denominators, missingness, class metrics, confidence thresholds, or source cohorts.
7. Conduct a visual proof of all equations, tables, figures and captions at final Word/PDF rendering; this is still pending.

## 6. Release decision

**NO-GO FOR FINAL_SUBMISSION_APPROVED.** Numerical consistency checks passed for the principal reported endpoints. The AI full-review requirement, official Declaration of Interests file, rights/processing evidence, final Zenodo release/DOI reconciliation, visual proof and author approval remain outstanding. No new inference, training, Test access, raw-image transfer or change to original research data was performed.