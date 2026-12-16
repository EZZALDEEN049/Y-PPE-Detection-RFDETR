# RINENG-D-26-23702 — Permanent Reviewer Closure Register
Assessment: 2026-12-16  
Repository: EZZALDEEN049/Y-PPE-Detection-RFDETR  
Branch: revision/stage14  
Drive register: https://docs.google.com/document/d/1tG9ex6pE5eBew3-d0ug6Mly1wTdl519Bw8_0nD0U3LM/edit

## Closure semantics
“Closed” applies only to the completed work package and stated scope. It does not imply journal acceptance, author approval, or closure of related requests beyond the evidence. Reopen only for contradictory evidence, reproducibility defects, factual/citation errors, or material manuscript changes.

## A. Closed reviewer work packages

| Comment | Decision | Evidence-based scope |
|---|---|---|
| R1.1 | CLOSED | Abstract, Introduction/contribution framing, and Conclusion clarify the evaluation-oriented gap and contribution. No claim of a new detector or adaptation algorithm. |
| R1.3 | CLOSED | Both suggested PPE studies are incorporated and critically discussed; references [30]–[31] are present. |
| R1.5 | CLOSED WITH ESTIMAND LIMITS | Degenerate object-level bootstrap intervals are no longer presented as informative; complete-image three-seed consensus-failure endpoints, exact Clopper–Pearson intervals/envelopes, and 2,000-replicate image-level mAP50:95 bootstrap are reported. Site/scene clustering remains a stated limitation. |
| R2.1 | CLOSED | Introduction and Conclusion clarify the analytical contribution and distinguish it from a new detector/domain-adaptation method. |
| R2.7 | CLOSED AT DETECTOR-EVALUATION LEVEL | Class-specific/pooled negative-state precision, recall, FNR, F1, FPPI, consensus missed fractions, and supplementary TP/FP/FN denominators are reported. No field-operational validation is claimed. |

These five work packages are not to be repeated absent the reopening conditions above.

## B. Completed sub-work packages; parent comments remain partial

**R1.2 / R2.3 —** Completed: nine-class ontology mapping; deterministic annotation-only structural filtering; mapping documentation; author-performed visual review and supplementary structural/semantic audits; before/after support and filtering summaries.

Not closed as full reviewer requests: independent second-rater agreement and full contextual/policy-level equivalence are not established; original row-level exclusion manifests from the expired workflow artifact remain unavailable. Preserve completed work and do not repeat it. Do not claim independent adjudication or full label equivalence.

## C. Reviewer items remaining open/partial

| Comment | Remaining issue | Status |
|---|---|---|
| R1.2 | No independent second-rater agreement; contextual equivalence incomplete; row-level exclusion manifests unavailable. | PARTIAL |
| R1.4 | Diagnostic evidence exists, but causal attribution and controlled intervention are absent. | PARTIAL |
| R2.2 | R2.2 text amendment is integrated into separate candidate G06/G07 files and affected anchors checked; no protocol-matched RF-DETR Small comparison completed. | EXPERIMENT UNFULFILLED |
| R2.3 | Same remaining evidence limitations as R1.2. | PARTIAL |
| R2.4 | Sparse support quantified and uncertainty improved; no new independent sites/test images. | PARTIAL |
| R2.5 | Geometry/confidence/resolution diagnostics exist; no controlled training/data intervention. | PARTIAL |
| R2.6 | Checkpoint/diagnostic analyses exist; causal learning-failure mechanism remains unestablished. | PARTIAL |
| R2.8 | best.pt sensitivity and last.pt rationale completed; no separate standard-augmentation training control. | PARTIAL / CONTROL UNFULFILLED |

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
- Stage 14 QA remains HOLD.
- Candidate checksum manifest is not the final submission manifest.
- Do not claim all 13 reviewer comments are closed.

## Final decision
Five scoped work packages are closed: **R1.1, R1.3, R1.5, R2.1, R2.7**.  
Completed sub-work under R1.2/R2.3 is preserved and will not be repeated, but both parent comments remain partial.  
Open/partial reviewer items: **R1.2, R1.4, R2.2, R2.3, R2.4, R2.5, R2.6, R2.8**.  
Submission readiness: **HOLD**.

A closed item is not reopened merely because another item remains open.
