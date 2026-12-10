# G05 — scope-limited reviewer rebuttal and unresolved requests
Date: 11 December 2026
Manuscript: RINENG-D-26-23702
Source: original Results in Engineering decision email dated 30 November 2026, retrieved from the connected correspondence. This public repository record paraphrases reviewer points by ID; it does not reproduce confidential reviewer text.
Status: **DRAFT PREPARED — AUTHOR CONFIRMATION REQUIRED; G05 NOT CLOSED**

## 1. Governing rule
No new detector training or inference is authorized in this workstream. No unexecuted experiment is represented as completed. The response distinguishes (a) requests addressed by existing verified evidence, (b) requests partially addressed with diagnostic evidence, and (c) experiments not performed. A scope-limited rebuttal is not equivalent to experimental fulfillment; acceptance remains the editor's decision.

## 2. Reviewer-by-reviewer status (all 13 IDs)
| ID | Current status | Evidence and response boundary |
|---|---|---|
| R1.1 | Addressed in draft framing | Contribution is the bidirectional, multi-seed reliability analysis and separation of in-domain baseline from transfer loss; no architectural novelty or first-study claim. Final manuscript integration pending. |
| R1.2 | Partial | Original author single-curator image review completed (author-attested); historical 108-panel semantic audit, structural audits and Stage12E supplementary screening add evidence. Semantic equivalence and missing-label prevalence are not fully established. |
| R1.3 | Addressed with source limitation | Two suggested studies critically discussed; one was assessed from publisher abstract rather than full text. Final integration/reference verification pending. |
| R1.4 | Partial | Class support/scale, best.pt sensitivity, threshold, geometry, source-mask and 640/960 resolution diagnostics. No causal mechanism isolated. |
| R1.5 | Addressed within estimand | Boundary-aware image-level failure endpoint and Stage11E2 image-bootstrap mAP intervals. Conditional image sampling; not site-level uncertainty. |
| R2.1 | Addressed in draft framing | Analytical contribution is reliability decomposition and sensitivity, not a new detector architecture. Final integration pending. |
| R2.2 | **Not experimentally fulfilled** | No additional architecture was evaluated. Claims are restricted to YOLO11m; no architecture-independent conclusion. |
| R2.3 | Partial | Original author review and historical/structural/AI-assisted diagnostics are documented. Complete semantic equivalence and independent second-rater agreement are not claimed. |
| R2.4 | Addressed analytically, with limitation | Object and positive-image supports and image-level uncertainty are reported. Sparse class support remains. |
| R2.5 | Partial | Fixed-checkpoint inference-resolution sensitivity and source-mask bounds add diagnostics. No controlled training/data/imbalance intervention was completed. |
| R2.6 | Partial | Persistent low/zero recall is documented across checkpoints/diagnostics; no claim of absent learned representation or identified cause. |
| R2.7 | Addressed at object-detection level | Micro/macro recall, FNR, precision, F1 and object-level FPPI are calculated. Operational alerts, worker compliance, incident risk and latency were not measured. |
| R2.8 | Partial; standard-training control unfulfilled | Final-epoch last.pt primary policy and best.pt sensitivity are documented. No standard-augmentation control run was completed. |

## 3. Proposed response for unresolved or partially addressed comments

### R1.2 and R2.3 — annotation consistency
Proposed response:
“The original dataset annotations underwent human inspection by the primary researcher during dataset preparation and iterative annotation/bounding-box correction. This is a completed single-curator review. A historical pre-training semantic audit prepared 108 visual panels (six examples per class per dataset, using training and validation images) and recorded comparable object/state definitions and localization regions for the three negative-state categories, while contextual equivalence remained partial. Subsequent structural verification and the Stage12E supplementary screen added further diagnostics. The supplementary target-membership audit assessed 325 of 416 selected image–class memberships; the other 91 are unassessed in that supplementary table only and are not evidence that the author never reviewed those images during original curation. Thirty-one image–class candidates across 25 images have the relevant negative-state class absent textually from the original label file. These are candidate discrepancies, not confirmed missing annotations. We therefore describe the categories as dataset-defined visual states and do not claim complete semantic equivalence or workplace-level PPE violations. No independent second-rater ratings or inter-rater agreement are available.”
Boundary: this response corrects the false statement that no human review was performed. It does not convert single-curator review into independent adjudication.

### R1.4, R2.5 and R2.6 — failure mechanisms and targeted experiments
Proposed response:
“We added analyses of class support and scale, validation-selected checkpoint sensitivity, archived confidence-threshold diagnostics, focused no_boots geometry, candidate-source-mask finite-cohort bounds, and a fixed-checkpoint inference-resolution comparison. For Y-trained checkpoints evaluated on 15 Y-PPE no_boots-positive images, pooled precision/recall/F1 at 640 were 0.916667/0.366667/0.523810 and at 960 were 0.705882/0.266667/0.387097. The paired 100,000-draw image-cluster bootstrap for 960 minus 640 yielded nominal 95% intervals of [-0.374359,-0.044715] for precision, [-0.294872,0.088889] for recall, and [-0.333759,0.082197] for F1; only the precision interval excluded zero. All 15 leave-one-image-out point differences were negative. The analysis is conditional on 15 image clusters and three fixed checkpoints. It does not isolate training imbalance, annotation policy, visibility or architecture. We have therefore removed causal language and interpret near-zero recall as an observed operating-point detection failure, not proof that a class representation was not learned.”
Boundary: inference-resolution sensitivity is one inference-time intervention only. It does not fulfill a controlled training/data intervention requested under R2.5.

### R2.2 — additional architecture
Proposed response:
“We agree that one architecture cannot establish model-independent degradation. No additional detector architecture was evaluated in this revision. We have narrowed the manuscript to a multi-seed YOLO11m case study and removed claims that imply architecture-independent behavior. This is a scope limitation, not experimental fulfillment of the requested architecture comparison.”
Boundary: no RF-DETR result or comparative performance claim may be added without an actual equivalent experiment.

### R2.8 — standard training and checkpoint choice
Proposed response:
“The primary analysis uses the final-epoch last.pt checkpoint from each run after exactly 100 epochs, with early stopping disabled. The validation-selected best.pt checkpoints were retained and evaluated separately in the prespecified checkpoint-sensitivity analysis across all 12 held-out cells. The methodological rationale for the primary last.pt endpoint is to compare the common terminal state of a fixed-length training protocol, while treating validation-selected best.pt as a distinct sensitivity estimand. This does not imply that last.pt is universally superior. The original training recipe disabled online stochastic augmentation (including HSV, Mosaic, MixUp and Copy-Paste); a standard-augmentation control run was not completed. We therefore acknowledge that the requested standard-training comparison remains unfulfilled and do not claim robustness to alternative training recipes.”
Boundary: the repository documents the checkpoint policy but not a contemporaneous record of the author's original motivation. The proposed rationale must be confirmed by the author before final submission.

### R2.7 — safety-oriented performance metrics
Proposed response:
“We added micro/macro recall and FNR, precision, F1 and false positives per image at the original fixed operating point. These are object-detection metrics defined against the dataset annotations. FPPI is not a count of unique operational alerts, and the study did not measure worker-level compliance, incident risk, alert delivery, response or latency.”
Boundary: no real-world safety-effectiveness claim.

### R1.5 and R2.4 — uncertainty and limited support
Proposed response:
“We report image-cluster uncertainty for mAP50:95 and a boundary-aware image-level consensus-failure endpoint in addition to object-level metrics. The Stage11E2 bootstrap uses 2,000 image resamples and is conditional on the six fitted checkpoints. The paired resolution analysis uses 15 image clusters. These methods do not create additional independent sites or training realizations, and the small positive-image support remains a limitation.”
Boundary: do not describe image-bootstrap intervals as site-level or training-seed-population intervals.

### R1.3 — suggested literature
Proposed response:
“We critically discuss the suggested studies in relation to camera viewpoint, acquisition source, model architecture and category/scale behavior rather than comparing raw performance figures across non-equivalent datasets.”
Boundary: one paper was assessed from the publisher abstract rather than full text; the final response and reference list must retain this limitation until full text is checked.

## 4. Checkpoint rationale — evidence versus author confirmation
Verified manuscript/training records establish:
- six completed YOLO11m runs, three seeds per source domain;
- exactly 100 epochs per run; early stopping disabled;
- last.pt used as the common final-epoch primary endpoint;
- best.pt evaluated separately in a prespecified sensitivity analysis over 12 held-out cells;
- aggregate gaps remained positive under both checkpoint policies, while class-level negative-state recall changed for some categories.

Methodological interpretation proposed for the rebuttal:
- last.pt represents the common terminal state after the same fixed-length training schedule;
- best.pt represents a validation-selected checkpoint and is a different checkpoint-policy estimand;
- the primary choice is not a claim that last.pt is inherently better.

**Unverified:** the contemporaneous record does not state the author's original subjective reason for choosing last.pt. Author confirmation is required before presenting the rationale as the historical reason.

## 5. Explicit unfulfilled requests and residual risk
1. R2.2: no additional architecture experiment.
2. R2.8: no standard-augmentation training control.
3. R2.5: no controlled training/data/imbalance intervention; inference-resolution comparison is not equivalent.
4. R1.2/R2.3: semantic equivalence remains partial; no independent second-rater agreement.
5. R1.4/R2.6: causes of low recall remain unresolved.
6. Source/video/site/session independence remains unverified; G03 was administratively closed with limitations.
7. R2.7: no operational false-alarm, worker-compliance, incident or latency outcomes.
8. R1.3: one suggested study has not been assessed from its full text.

These limitations must appear in the manuscript and rebuttal. The response must not say all reviewer requests have been fulfilled. If the editor considers R2.2 or R2.8 indispensable, the present evidence cannot substitute for those experiments.

## 6. Manuscript integration and finalization gates
- G05: prepare and approve the scope-limited point-by-point response.
- G06: integrate only verified results and limitations into the actual editable manuscript; do not insert internal stage names.
- G07: attach every response to the exact original reviewer point and actual revised page/line/table anchors.
- G08: perform scientific, statistical, citation, ethical and journal-format QA.
- G09: prepare final editable manuscript, response and required supplementary files.
- G10: submit only after author approval and verify Editorial Manager confirmation.

## 7. G05 status and author decision
G05 draft preparation is complete; G05 is **not closed** until the author confirms:
1. The methodological rationale for using last.pt as the common terminal checkpoint is accurate and acceptable.
2. The scope-limited response is approved, explicitly acknowledging the unfulfilled R2.2 and R2.8 experiments.
3. The residual limitations on semantic equivalence, source independence and causal interpretation are approved.

No training, inference, threshold tuning, checkpoint reselection, dataset modification or manuscript editing was performed in G05.
