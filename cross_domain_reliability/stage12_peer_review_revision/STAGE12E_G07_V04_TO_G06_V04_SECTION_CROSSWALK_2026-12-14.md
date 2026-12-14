# G07 v04 → G06 v04 section crosswalk

**Date:** 14 December 2026  
**G07 source:** `RINENG-D-26-23702_G07_Response_to_Reviewers_v04_2026-12-14.docx`  
**G06 source:** `RINENG-D-26-23702_G06_Editable_Manuscript_v04_2026-12-14.docx`  
**Supplement source:** `RINENG-D-26-23702_G06_Supplementary_Methods_v04_2026-12-14.docx`  
**Purpose:** Check the response's section/table/supplement references against the current v04 manuscript structure before final line numbering.  
**Status:** Section crosswalk prepared; no page/line anchors certified.

## 1. Version control finding

G07 v04 explicitly states that its page/line anchors refer to the 29-page line-numbered G06 v3 manuscript. The current editable G06 v04 is a later document and differs in content. The line-numbered G06 PDF located in Drive is v3, not v04. Therefore, **all G07 v04 page/line anchors remain provisional and must be regenerated after the approved G06 v04 is rendered and line-numbered**.

The v04 manuscript has sections §§1.1–4.2, main-text Tables 1–11, six inline figures, and References [1]–[31]. The v04 supplementary methods contains §§S1–S13 and Supplementary Tables S1–S7.

## 2. Thirteen-comment section crosswalk

| Reviewer item | G07 v04 claimed locations | G06 v04 / supplement crosswalk | Audit result |
|---|---|---|---|
| R1.1 Research gap and contribution | Introduction; contributions; §1.1; Abstract; Conclusion | Abstract; Introduction/contributions; §1.1; §5 | Section mapping consistent. Page/line anchors stale. |
| R1.2 Harmonization, annotation consistency, filtering | §2.2; §4.1; Data and Code Availability; S1–S2, S7, S12; Tables S1–S3; Fig. 2 | G06 §2.2; §4.1; Data and Code Availability; Supplement §§S1–S2, S7, S12; Tables S1–S3; Fig. 2 | Section mapping consistent. G06 v04 needs explicit 180/180 denominator and missing AI-tool/model/version/developer limitation in the methods/limitations text. Row-level exclusion manifests remain unavailable. |
| R1.3 Recent PPE literature | §1.1; References [30]–[31] | G06 §1.1; References [30]–[31] | Provisional. Current §1.1 is descriptive but lacks study-specific findings. Source-checked patch drafted separately; not integrated. |
| R1.4 False negatives and possible mechanisms | §§3.3, 3.5, 3.6, 3.8, 4; Tables 8–11; S13 | G06 §§3.3, 3.5, 3.6, 3.8, 4/4.1; Tables 8–11; Supplement §S13 | Section mapping consistent. Controlled training/data intervention and causal decomposition remain unfulfilled. |
| R1.5 Boundary-aware uncertainty | §§2.9, 3.1, 3.4, 3.8; Tables 6, 10; S8 | G06 §§2.9, 3.1, 3.4, 3.8; Tables 6, 10; Supplement §S8 | Section mapping consistent. Check exact values/denominators against final rendered Table 10; anchors stale. |
| R2.1 Innovation and analytical contribution | Contributions; §1.1; Abstract; Conclusion | Abstract; Introduction/contributions; §1.1; §5 | Section mapping consistent with R1.1. |
| R2.2 Additional detector architecture | §§2.1, 3.7, 4.1, Conclusion | G06 §§2.1, 3.7, 4.1, §5 | Scope-limited response consistent. No completed second-architecture comparison; must remain explicitly unfulfilled. |
| R2.3 Dataset mapping and labeling consistency | §2.2; §4.1; Data and Code Availability; S1–S2, S7, S12; Tables S1–S3; Fig. 2 | Same as R1.2 | Section mapping consistent. Same AI disclosure/180-image denominator correction required; do not claim independent second-rater agreement or complete contextual equivalence. |
| R2.4 Small samples and sparse support | §§2.9, 3.4, 3.8, 4.1; Table 10; S8 | G06 §§2.9, 3.4, 3.8, 4.1; Table 10; Supplement §S8 | Section mapping consistent. Sparse no_boots image support and lack of independent sites remain limitations. |
| R2.5 Targeted experiments / performance-drop factors | §§3.5, 3.6, 3.8, 4.1; Tables 8–11; S7, S13 | G06 §§3.5, 3.6, 3.8, 4.1; Tables 8–11; Supplement §§S7, S13 | Section mapping consistent. Inference-resolution comparison is not a training/data intervention; controlled intervention remains unfulfilled. |
| R2.6 Near-zero recall / learning failure | §§3.3, 3.7, 3.8, 4; Tables 3, 4, 8–11; S13 | G06 §§3.3, 3.7, 3.8, 4/4.1; Tables 3, 4, 8–11; Supplement §S13 | Section mapping consistent. Causal/representation-level learning-failure mechanism remains unestablished. |
| R2.7 Safety-oriented metrics | §§2.5, 3.8, 4.1; Tables 8, 9; S6 | G06 §§2.5, 3.8, 4.1; Tables 8, 9; Supplementary Table S6 | Section mapping consistent. Operational validation and field alarm outcomes were not measured. |
| R2.8 Standard controls and last.pt vs best.pt | §§2.3, 3.7, 4.1; Table 7; S9 | G06 §§2.3, 3.7, 4.1; Table 7; Supplement §S9 | Section mapping consistent. Checkpoint sensitivity is present; standard-augmentation control remains experimentally unfulfilled. |

## 3. Cross-document discrepancies requiring correction before G08

1. **R1.3:** G07 v04 labels the point “Addressed in the working manuscript,” but G06 v04 only summarizes the two suggested studies at a high level. Integrate the detailed source-checked patch in `STAGE12E_G06_V04_R1.3_AND_AI_DISCLOSURE_PATCH_2026-12-14.md` before retaining an addressed disposition.
2. **R1.2/R2.3 AI-screen disclosure:** G07 v04 discloses that the AI tool/model/version/developer were not preserved. G06 v04 mentions AI-assisted target-membership and contact-sheet screening but omits this provenance limitation in the extracted Methods/Limitations text. Supplement v04 likewise omits the missing-tool detail. Align all three artifacts.
3. **R1.2/R2.3 completeness denominator:** G07 v04 says the image-level completeness screen was 180/180. G06 v04 says a separate 180-image screen was included; Supplement v04 says it was completed, but neither states the explicit 180/180 denominator. Add the exact denominator without conflating it with the 325/416 image–class table.
4. **AI manuscript-preparation declaration:** G06 v04 DOCX omits the declaration present in the prior G06 Markdown/v3 version. The current Elsevier policy requires the declaration for substantive manuscript-preparation use. Obtain author confirmation and restore a consistent statement before finalization.
5. **Line/page anchors:** All page/line anchors in G07 v04 point to G06 v3. Regenerate after final G06 v04 integration; no current anchor should be copied forward as if verified.

## 4. What is not a defect

- R2.2, the controlled intervention component of R2.5, and the standard-augmentation component of R2.8 are explicitly described as experimentally unfulfilled. They must remain disclosed limitations unless the author authorizes and completes those experiments.
- R1.2/R2.3 can remain response-addressed within the stated evidence and limitations even while original row-level exclusion-manifest recovery remains a separate open provenance task.
- The current manuscript must not claim source-disjoint/blind test data, full contextual annotation equivalence, independent inter-rater reliability, causal mechanisms, architecture-independent generalization, or operational safety effectiveness.

## 5. Next action

Integrate the R1.3 and AI-disclosure patches into a controlled G06 v05 working copy only after author confirmation of the manuscript-preparation declaration. Then reconcile the Supplementary Methods v04, render a new line-numbered G06 PDF, and re-anchor all 13 G07 responses. Until those steps are completed, G07 v04 is a working response, not a submission-locked rebuttal.


## Supersession note — 14 December 2026

This v04-to-v04 section crosswalk is retained as the historical audit of the initial mismatch. The mismatch has now been resolved at the v05 document level: G06 v05 contains the R1.3 and AI disclosure integrations, and G07 v05 has final page/line anchors for all 13 reviewer items against the 28-page line-numbered G06 v05 PDF. The current authoritative anchor record is `STAGE12E_G07_V05_TO_G06_V05_LINE_ANCHOR_AUDIT_2026-12-14.md` (commit `722d120e2fb7056595562c4c34b59d714aba7d50`).
