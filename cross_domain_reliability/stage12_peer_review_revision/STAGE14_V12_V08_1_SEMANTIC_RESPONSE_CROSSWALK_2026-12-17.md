# Stage 14 — V12 / V08.1 semantic response-to-manuscript crosswalk
Date: 17 December 2026 (UTC+3)
Manuscript: RINENG-D-26-23702
Source set: V12 clean manuscript DOCX/PDF; V08.1 response DOCX/PDF; Supplementary Methods V08.1 clean DOCX/PDF.
Branch: revision/stage14

## Scope
This is a direct content-level crosswalk of all 13 formal reviewer comments against the current V12 manuscript and Supplementary Methods V08.1. It supplements the existing 50-range numeric page/line audit. It does not replace author approval, journal portal verification, or a fresh check if the journal regenerates the compiled PDF.

## Results
| Comment | Response status retained | Manuscript / supplement destinations | Semantic consistency finding |
|---|---|---|---|
| R1.1 | Addressed by revised framing | Abstract; contributions; §1.1; §5 | Consistent. Contribution is framed as fixed-architecture, bidirectional reliability evaluation; no new detector or adaptation algorithm is claimed. |
| R1.2 | Addressed within available evidence and explicit limits | §§2.2, 2.7, 3.5, 4.1; Data and Code Availability; Supplementary Methods §§S1–S2, S7, S12; Tables S1–S3; Fig. 2 | Consistent. Single-curator review, partial contextual equivalence, no inter-rater statistic, unassessed memberships, duplicate-image geometry discrepancy, and unrecovered exclusion manifests remain disclosed. |
| R1.3 | Addressed | §1.1; References [30]–[31] | Consistent. The response accurately describes the two suggested studies and avoids direct numerical comparison or semantic equivalence between non-shoes and no_boots. |
| R1.4 | Partially addressed | §§3.3, 3.5, 3.6–3.6.1, 3.8, 4; Tables 8–11; Supplementary Methods §§S13–S15; Tables S14–S15 | Consistent. The reproduced image-selection sensitivity is reported as post hoc and non-causal; the four-image no_boots matched support and absence of controlled causal intervention are retained. |
| R1.5 | Addressed within conditional estimands and limitations | §§2.9, 3.1, 3.4, 3.8; Tables 2, 6, 10; Figs. 3–4; Supplementary Methods §S8 | Consistent with the conditional bootstrap/complete-image endpoints and stated site/scene-dependence limitations. |
| R2.1 | Addressed by revised framing | Abstract; contributions; §1.1; §5 | Consistent with R1.1; no unsupported novelty or architecture claim introduced. |
| R2.2 | Experimentally unfulfilled; scope amendment integrated | §2.1; §4.1; §4.2 | Consistent. Manuscript and response explicitly restrict evidence to YOLO11m; RF-DETR comparison is not represented as completed; architecture-independent degradation is not claimed. |
| R2.3 | Addressed within available evidence and explicit limits | §§2.2, 2.7, 3.5, 4.1; Data and Code Availability; Supplementary Methods §§S1–S2, S7, S12; Tables S1–S3 | Consistent with R1.2; no independent second-rater or full contextual-equivalence claim. |
| R2.4 | Partially addressed; sparse external support remains | §§2.9, 3.4, 3.6.1, 3.8, 4.1; Table 10; Supplementary Methods §§S8, S14–S15; Tables S14–S15 | Consistent. Full-cohort no_boots-positive image support and the four-image matched support are distinguished; no new sites/test images are claimed. |
| R2.5 | Partially addressed; controlled intervention remains unfulfilled | §§3.5, 3.6–3.6.1, 3.8, 4.1; Tables 8–11; Supplementary Methods §§S7, S13–S15; Tables S14–S15 | Consistent. Matching is described as sensitivity analysis, not causal intervention or isolated scale effect. |
| R2.6 | Partially addressed; causal learning-failure mechanism remains unestablished | §§3.3, 3.7, 3.8, 4; Tables 3, 4, 8–11; Supplementary Methods §S13 | Consistent. Low recall is not equated with proof of absent feature learning; checkpoint and inference diagnostics do not establish cause. |
| R2.7 | Detector-level safety metrics addressed; operational validation not performed | §§2.5, 3.8, 4.1; Tables 8–9; Supplementary Table S6 | Consistent. FPPI/object-level measures are not represented as field alarm rates or operational validation. |
| R2.8 | Partially addressed; standard-augmentation control unfulfilled | §§2.3, 3.7, 4.1; Table 7; Supplementary Methods §S9 | Consistent. last.pt and best.pt policies are distinguished; the missing standard-augmentation control is explicitly disclosed. |

## Anchor and structural checks
- All 13 formal identifiers R1.1–R1.5 and R2.1–R2.8 are present in V08.1.
- All 13 have a corresponding status and final page/line entry.
- All cited manuscript section identifiers and all cited Supplementary Methods sections are present in the V12 / V08.1 source files.
- All cited main-text tables and Supplementary Tables S14–S15 are present in the manuscript/supplement source set.
- The separate numeric audit checked 50 page/line ranges against the 32-page, 863-line V12 PDF and corrected the known page-span discrepancies.
- The response header and revision-control note consistently identify the 32-page/863-line V12 candidate and V08.1 response version.

## Scientific disposition control
The response must not claim all reviewer requests were experimentally completed. Six items remain partial or experimentally unfulfilled: R1.4, R2.2, R2.4, R2.5, R2.6, and R2.8. The other seven reviewer work packages retain their closure dispositions from the Permanent Reviewer Closure Register. No reviewer item was upgraded to complete solely because a diagnostic or sensitivity analysis was added.

## Findings and limitations
- No material response-to-manuscript contradiction was identified in this crosswalk.
- This crosswalk is a content and section-destination audit; it is not a new independent reproduction of primary model metrics.
- Page/line anchors remain conditional on the V12 PDF render used for this audit. If Editorial Manager generates a different compiled PDF, page references must be checked against that compiled version.
- No manuscript, response, or supplement text was modified during this audit.
- Ethics/SFD follow-up is outside the author-approved scope for this revision; the original manuscript declaration is carried forward unchanged. This crosswalk does not invent or certify a new approval or permission.

## Status
**PASS — semantic response-to-manuscript consistency for all 13 comments within the declared scope.**
**NOT A FINAL SUBMISSION APPROVAL.** Author approval of the exact package and journal portal/file-inventory checks remain separate release gates.