# RINENG-D-26-23702 — Permanent Reviewer Closure Register
Assessment: 2026-12-16 (final author-approved disposition for R1.2 and R2.3)
Repository: EZZALDEEN049/Y-PPE-Detection-RFDETR
Branch: revision/stage14
Drive register: https://docs.google.com/document/d/1tG9ex6pE5eBew3-d0ug6Mly1wTdl519Bw8_0nD0U3LM/edit

## Closure semantics
“Closed” applies to the completed reviewer-response work package and its explicitly stated evidence scope. It does not mean that every scientific limitation has disappeared, that journal acceptance has occurred, or that submission gates are closed. The author has approved final closure of R1.2 and R2.3 **within the available evidence and with the limitations below expressly retained**. Do not reopen these reviewer-response items merely because unavailable historical artifacts or independent second-rater evidence do not exist. Reopen only for contradictory evidence, reproducibility defects, factual/citation errors, or material manuscript changes.

## A. Closed reviewer work packages

| Comment | Decision | Evidence-based scope |
|---|---|---|
| R1.1 | CLOSED | Abstract, Introduction/contribution framing, and Conclusion clarify the evaluation-oriented gap and contribution. No claim of a new detector or adaptation algorithm. |
| R1.2 | CLOSED WITH EXPLICIT EVIDENCE LIMITS | Nine-class ontology mapping; deterministic annotation-only structural filtering; mapping documentation; 108-panel historical semantic review; author-performed visual review and iterative correction; structural audit of 3,094 images and 18,985 retained objects; 486-image supplementary review packet; 325/416 selected image–class memberships assessed; 180/180 planned image-level completeness screen; and before/after support/filtering summaries are documented. No independent second-rater agreement or full contextual/policy-level equivalence is claimed. The 91 memberships not assessed in the 325/416 table, one duplicate-image boots-box geometry discrepancy, and unrecovered original row-level exclusion manifests remain explicit evidence/provenance limitations. The reviewer-response work package is closed; do not repeat completed mapping, visual review, or filtering audits. |
| R1.3 | CLOSED | Both suggested PPE studies are incorporated and critically discussed; references [30]–[31] are present. |
| R1.5 | CLOSED WITH ESTIMAND LIMITS | Degenerate all-miss object-level bootstrap intervals are marked non-informative; complete-image three-seed consensus-failure endpoints, exact Clopper–Pearson intervals/envelopes, and 2,000-replicate image-level mAP50:95 bootstrap are reported. Site/scene clustering remains a stated limitation. |
| R2.1 | CLOSED | Introduction and Conclusion clarify the analytical contribution and distinguish it from a new detector/domain-adaptation method. |
| R2.3 | CLOSED WITH EXPLICIT EVIDENCE LIMITS | The nine-class category mapping, semantic review, author-performed visual review, structural audit, image-level completeness screen, image–class screening, and filtering effects are documented and mapped to the response. Independent inter-rater reliability, full contextual/policy-level equivalence, and a dataset-wide annotation-error rate are not claimed. The 91 unassessed memberships in the selected 325/416 table and unrecovered historical row-level exclusion manifests remain explicit limitations. The reviewer-response work package is closed; do not repeat completed mapping or audit work. |
| R2.7 | CLOSED AT DETECTOR-EVALUATION LEVEL | Class-specific/pooled negative-state precision, recall, FNR, F1, FPPI, consensus missed fractions, and supplementary TP/FP/FN denominators are reported. No field-operational validation is claimed. |

These seven reviewer work packages are closed within their stated scopes and are not to be repeated absent the reopening conditions above.

## B. Separate provenance limitations — not grounds to reopen R1.2/R2.3
1. The original row-level exclusion manifests from the expired workflow artifact remain unavailable.
2. The 13 December 2026 recovery attempt did not produce either manifest because the mutable upstream Construction-PPE release no longer supplied the historical source archive.
3. The original archive with SHA-256 `bef8dcb599aa4e9d9f5e602cb6fa7143d3c84d7f6a0ff40463d7f2a4c2632ccc` remains a separate provenance-recovery target.
4. Full contextual/policy equivalence and independent second-rater agreement were not established. The final response must not claim either.
5. The 91 memberships not assessed in the selected 325/416 table and the disclosed duplicate-image boots-box geometry discrepancy remain visible limitations.

These are retained as provenance/evidence limitations. They do not trigger repetition of completed harmonization, annotation review, or structural filtering work and do not prevent administrative closure of the R1.2/R2.3 reviewer-response work packages within the available evidence.

## C. Reviewer items remaining open/partial

| Comment | Remaining issue | Status |
|---|---|---|
| R1.4 | Diagnostic evidence exists, but causal attribution and controlled intervention are absent. | PARTIAL |
| R2.2 | The accepted response narrows the study's architectural scope and explicitly states that architecture-independent degradation is not established; the protocol-matched RF-DETR Small experiment was not performed. | RESPONSE FRAMING INTEGRATED; COMPARATIVE EXPERIMENT NOT PERFORMED |
| R2.4 | Sparse support quantified and uncertainty improved; no new independent sites/test images. | PARTIAL |
| R2.5 | Geometry/confidence/resolution diagnostics exist; no controlled training/data intervention. | PARTIAL |
| R2.6 | Checkpoint/diagnostic analyses exist; causal learning-failure mechanism remains unestablished. | PARTIAL |
| R2.8 | best.pt sensitivity and last.pt rationale completed; no separate standard-augmentation training control. | PARTIAL / CONTROL NOT PERFORMED |

## D. Non-reviewer submission gates still open
1. Documentary evidence for ethics/data/image permissions and image-reuse rights.
2. Documentary determination of whether ethics review, exemption, or formal determination was required.
3. Verify image identifiability, metadata removal, licensing, and attribution.
4. Verify current Guide for Authors and live Editorial Manager revision/file requirements.
5. Final author approval of the exact manuscript/response/supplement/figure file set and declarations.
6. Full anchor-by-anchor semantic check of G07 against the final line-numbered G06 PDF.
7. Create a final immutable release and final SHA-256 manifest only after all gates close.

## E. Version control
- Preserve historical G06/G07 v07 and its original checksum manifest unchanged.
- R2.2 integrated candidate is separately versioned; it is not the historical v07 and is not an author-approved final release.
- Stage 14 QA remains HOLD until the independent submission gates above are closed.
- Candidate checksum manifest is not the final submission manifest.
- Do not claim all 13 reviewer comments are closed.

## Final decision
Seven scoped reviewer-response work packages are closed: **R1.1, R1.2, R1.3, R1.5, R2.1, R2.3, R2.7**.
R1.2 and R2.3 are closed within available evidence and explicit limitations; historical manifest recovery remains a separate provenance task, not a reason to repeat or reopen the reviewer-response work.
Open/partial reviewer items: **R1.4, R2.2, R2.4, R2.5, R2.6, R2.8**. R2.2's textual scope amendment is integrated, but the second-architecture experiment was not performed and no architecture-independent claim is made.
Submission readiness: **HOLD** because the remaining reviewer-response work and non-reviewer submission gates are not all closed.

A closed item is not reopened merely because another item remains open.
