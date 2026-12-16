# Stage 14 — R2.2 architectural-scope amendment
Date: 16 December 2026
Manuscript: RINENG-D-26-23702
Target journal: Results in Engineering

**Status:** Author-proposed working amendment. Not yet integrated into G06/G07 submission DOCX/PDF; not an author-approved final release.

Drive record: https://docs.google.com/document/d/1djappe3Yj2qczwQ7yF2xpkW429tcXHY-dmlxu8pfubo/edit

## Reviewer 2 — Comment R2.2

**Comment:** Address the limitation of relying solely on YOLO11m and investigate whether the observed performance degradation is architecture-dependent.

**Response:**

We thank the reviewer for identifying an important limitation concerning architectural generalizability. We agree that evaluating multiple detector architectures would provide stronger evidence for determining whether cross-domain degradation is specific to a particular model family or reflects a broader challenge in construction-PPE detection.

We have carefully reconsidered this issue and would like to clarify the scope of the present investigation. The study was designed primarily to characterize the cross-domain reliability of a fixed detector architecture under a bidirectional, multi-seed evaluation protocol, rather than to establish an architecture-level performance ranking. The six completed YOLO11m training runs provide repeated evidence of cross-domain degradation under the two evaluated dataset configurations. However, we acknowledge that these experiments alone cannot establish whether the observed degradation is architecture-independent.

RF-DETR Small was considered in the original experimental plan. Nevertheless, the available RF-DETR runs did not satisfy the completion and experimental comparability requirements established for the final study. In particular, the historical RF-DETR experiments were conducted under a separate 17-class dataset configuration and training workflow, whereas the present investigation uses harmonized nine-class derivatives and a controlled bidirectional evaluation protocol. Incorporating those historical results would therefore introduce differences in dataset composition, class definitions, and experimental conditions that would prevent a defensible architecture-level comparison. We consequently excluded the incomplete runs rather than combining non-equivalent results.

In response to the reviewer's concern, we have made the architectural scope of the study more explicit and revised the interpretation of our findings. Specifically, we now distinguish between (i) the experimentally demonstrated cross-domain degradation of YOLO11m under the evaluated conditions and (ii) the broader question of whether similar degradation occurs across different detector architectures, which remains unresolved in the present study. We have also clarified that our findings should not be interpreted as evidence of YOLO11m superiority or as proof of architecture-independent generalization.

Finally, we have expanded the limitations and future-work discussion to identify a controlled YOLO11m–RF-DETR Small evaluation as a necessary next step. This comparison will require identical harmonized training, validation, and test samples, consistent class mappings and evaluation procedures, documented training configurations, and multiple independent random seeds for both architectures. Particular emphasis will be placed on class-specific PPE-negative-state recall and false-negative behaviour, in addition to aggregate detection metrics.

We appreciate the reviewer's observation. It has helped us distinguish more clearly between the conclusions supported by the current experiments and the additional evidence required for cross-architecture generalization.

## Required manuscript insertions

### §2 — Materials and Methods
**Architectural Scope of the Experimental Design**

The experimental design was restricted to YOLO11m as the primary detector architecture. This choice was intended to maintain a consistent model family while investigating bidirectional cross-domain reliability across the two harmonized datasets and three independent training seeds per source domain. Although RF-DETR Small was considered in the initial experimental plan, its available runs did not satisfy the completion and comparability criteria required for inclusion in the final held-out evaluation. Accordingly, the final analysis contains six completed YOLO11m runs and does not constitute a comparative evaluation across detector architectures. The resulting conclusions are therefore restricted to YOLO11m under the specified experimental conditions.

### §4.1 — Limitations
**Architecture Dependence and External Validity**

The use of a single detector architecture represents an important limitation of this investigation. Although the repeated YOLO11m experiments demonstrate consistent cross-domain degradation under the evaluated conditions, they cannot determine whether the observed reliability limitations are specific to YOLO11m or are shared by other detector families. In particular, the absence of a completed, protocol-matched RF-DETR Small evaluation prevents direct conclusions regarding architecture-dependent or architecture-independent transfer behaviour. Therefore, the findings should be interpreted as model-specific empirical evidence rather than as a general characterization of cross-domain robustness across object-detection architectures.

### §4.2 — Future Work

A priority for subsequent research is a controlled multi-architecture investigation comparing YOLO11m with RF-DETR Small under identical harmonized dataset configurations. Such an investigation should include multiple independent training seeds, equivalent held-out test populations, documented optimization and checkpoint-selection policies, and a common evaluation implementation. Beyond aggregate mAP metrics, the comparison should examine class-specific recall, false-negative rates, consensus failure patterns, and computational efficiency. This would help determine whether the cross-domain reliability limitations observed in the present YOLO11m experiments are architecture-specific or reflect broader challenges associated with visual and semantic distribution shifts in construction-PPE monitoring.

## Integration and quality-control requirements

1. Do not claim that an RF-DETR comparison has been completed.
2. The six YOLO11m runs do not establish architecture-independent degradation.
3. Historical RF-DETR runs are excluded because their documented 17-class configuration/workflow is not protocol-matched to the current harmonized nine-class bidirectional evaluation.
4. Reconcile the Methods insertion with existing §2.1 to avoid duplication.
5. Integrate or replace overlapping text in existing §§4.1 and 4.2 rather than duplicating it.
6. Update G07 consistently. Recalculate every affected page/line anchor against the newly rendered line-numbered PDF.
7. Preserve the v07 checkpoint and manifest as immutable historical records. Create a separately versioned candidate and new checksum manifest after integration and verification.

## Current status

The amendment is recorded separately in Google Drive and GitHub. G06 manuscript DOCX/PDF and G07 response DOCX/PDF have not been modified by this amendment record. Submission remains on HOLD pending integration, rendering, line-anchor verification, and closure of the other submission gates.


## Integration record — 16 December 2026

R2.2 has now been integrated into separately versioned candidate files. The historical G06/G07 v07 files and their SHA-256 manifest were not overwritten.

### Candidate artifacts in the Stage 14 Google Drive folder

- G06 integrated manuscript DOCX: https://docs.google.com/document/d/1bQKzBr1IfseHGSOn8AUfqeqk5mFgmX9A/edit
- G07 integrated response DOCX: https://docs.google.com/document/d/1qe4qCl9557g9r50i44ssxDdvZGYGEzGQ/edit
- G07 response PDF: https://drive.google.com/file/d/1l955sf19qii9WhGDDiAlf9mNwE-CsYnp/view
- Native Google Docs conversion of G06 candidate (used for a Drive-rendered PDF copy): https://docs.google.com/document/d/1Y0BdwmyF8doBgWsMXMjWtzMoAs-JkoVIHzrQ0UmpFsw/edit
- Native Google Docs conversion of G07 candidate: https://docs.google.com/document/d/1FRkM4Ku7fObq2gqdmDPMcHJL6TlVwWdaTdKEkulR-to/edit

### Manuscript integration

- §2.1: inserted the Heading 3 subsection “Architectural Scope of the Experimental Design” and the approved YOLO11m-only scope paragraph.
- §4.1: inserted the Heading 3 subsection “Architecture Dependence and External Validity”; retained the existing augmentation and intervention limitations after the new paragraph.
- §4.2: inserted the controlled YOLO11m–RF-DETR Small future-comparison paragraph and removed the now-redundant generic “additional detector architectures” bullet.
- The manuscript retained 11 tables and 6 inline figures in the editable DOCX candidate.

### G07 response integration and anchor verification

The replacement R2.2 response is integrated. The original reviewer comment is retained verbatim. The response explicitly states that the RF-DETR comparison remains experimentally unfulfilled and that architecture-independent degradation is not established.

The line-numbered manuscript PDF was rendered locally as a 30-page candidate and its extracted text was checked. The verified anchors used in G07 are:

- §2.1, p. 4, lines 121–128.
- §4.1, p. 26, lines 638–644.
- §4.2, p. 27, lines 693–700.

The G07 response PDF was also rendered and checked; it contains the same updated R2.2 disposition and anchors. The line-numbered manuscript PDF is a local rendered candidate; the Drive-native conversion of G06 is not being represented as the line-numbered PDF.

### Remaining status

R2.2 text integration and anchor verification: complete for the candidate set.
Scientific disposition: experimentally unfulfilled; disclosed with restricted claims.
Author approval: pending.
Other submission gates (ethics/data/image permissions, live Guide for Authors/Editorial Manager checks, final upload audit): remain open.
Final release/tag and final SHA-256 manifest: not created.
Submission status: HOLD — do not resubmit from this candidate without completing the remaining gates and author approval.


Line-numbered G06 manuscript PDF is now also uploaded to the Stage 14 Drive folder:
https://drive.google.com/file/d/1zgppPqMQa-JrinUGEr-RSsToUc6j68IK/view
