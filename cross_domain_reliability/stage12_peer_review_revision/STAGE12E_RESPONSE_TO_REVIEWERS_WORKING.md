# Response to reviewers — evidence-grounded working draft
Manuscript RINENG-D-26-23702 | 8 December 2026

**NOT READY FOR SUBMISSION.** Proposed responses correspond to the companion manuscript patches, not changes already integrated into the submitted manuscript. Retain the full original reviewer comments in the final letter. Original section/line anchors are provided for verification; replace with actual revised page/line numbers after integration. No completion claims for pending human review or experimental controls.

Dear Editor,

Thank you for the opportunity to revise the manuscript. The additional work distinguishes evidence-based reliability diagnostics from untested causal explanations. We appreciate the suggested references and have prepared a more explicit comparison with prior PPE monitoring and domain-adaptation studies. Several requested new experiments could not be completed under the original data-integrity requirements. The revised scope and remaining limitations will be stated explicitly rather than substituting non-equivalent datasets or reporting unverified experiments.

## Reviewer 1

**R1.1 — Scientific contribution | Draft revised framing**
We agree that cross-domain object detection and domain adaptation are established. The contribution is not an architectural innovation. The proposed revised Introduction identifies the distinct estimands: paired source/seed transfer deficits, in-domain versus external-domain negative-state recall, persistent missed objects across fixed seed models, and sensitivity to checkpoint selection and split dependence. This framing distinguishes a low in-domain baseline from additional transfer loss and avoids claims of being the first cross-domain PPE study. Location: Introduction, original lines 28–43, 76–85; patch A. Status: draft prepared; literature gap remains bounded, not an exhaustive novelty claim.

**R1.2 — Annotation consistency and filtering | Partially addressed**
We agree that shared class names do not establish equivalent labeling. The exact Y-PPE derivative was reconstructed and verified using the historical manifest and per-file hashes. The structural audit found one pair of byte-identical training images with conflicting boots bounding boxes (IoU 0.857 and 0.711), although no exact duplicate rows or opposite-state overlaps meeting the predefined rule were found. We also quantify the unequal filtering: 510/2288 versus 36/1352 images, and the corresponding class support changes. These findings strengthen the disclosure of annotation variability and selection effects; they do not establish semantic equivalence or a causal performance impact. An independent human review of Y-PPE has been prepared but is not completed, and the exact historical Construction-PPE dataset remains unavailable. Location: §2.2, §2.7, §3.5, §4.1; patch B. Evidence: Stage12A/B and Stage12D-R2c. Status: partial; human cross-domain audit and filtering-performance sensitivity not completed.

**R1.3 — Suggested literature | Draft comparison**
The proposed revision adds the two suggested studies (DOIs 10.1061/JCEMD4.COENG-16760 and 10.1038/s41598-025-12468-8), discussing camera acquisition perspectives, transformer-enhanced detection and class/scale-dependent performance in relation to the present fixed-protocol transfer question. We avoid equating categories or comparing accuracy figures obtained under different datasets and settings. Location: §1.1; patch A. Status: references verified; the first study was assessed from the publisher abstract, not its full text, and the second from publisher HTML. Final integration and reference renumbering pending.

**R1.4 — Failure mechanisms | Partially addressed**
The available evidence indicates lower no_boots training support in Construction-PPE (74 vs 226), absence of large training instances under our scale bins, and misses across every observed target size stratum in C→Y (6 small, 10 medium, 14 large). The recorded best.pt sensitivity confirms that zero no_boots recall persists under both checkpoint policies. We distinguish these observed patterns from explanations: low recall does not establish absent learned features, and imbalance, visibility, annotation policy and architecture are not independently isolated. We cannot provide new prediction-level confusion, threshold or localization error decomposition without recovered model/prediction files. Location: §3.3–3.5, Discussion; patch E. Status: partial, no new intervention.

**R1.5 — Boundary-aware uncertainty | Additional analysis completed; integration pending**
We agree that a degenerate all-missed percentile bootstrap is not evidence of certainty. The proposed Table 6 revision flags the non-informative boundary intervals and adds a distinct complete-image consensus-failure endpoint. The two directions had 5/5 and 15/15 positive images completely missed, with exact two-sided pointwise 95% intervals [0.478,1] and [0.782,1], assuming independent exchangeable images and conditioning on the fixed models. For other classes we report exact interval envelopes over feasible image failure counts when allocation is not available. These are not intervals for object-level FNR and do not address scene-level dependence; exact AP resampling remains unavailable. Location: §2.9, §3.4, Table 6 and new Table Sy, §4.1; patch C. Evidence: Stage12C successful aggregate analysis.

## Reviewer 2

**R2.1 — Analytical innovation | Draft revised framing**
See R1.1. The contribution is a specific reliability interpretation separating baseline class detection limitations from additional cross-domain losses, while checking sensitivity to checkpoint and known split dependence. We limit claims to the evaluated architecture and benchmarks. Location: Introduction; patch A.

**R2.2 — Additional architecture | Not experimentally fulfilled**
We agree that results from one architecture cannot establish model independence. We attempted to recover the historical datasets and prepare an RF-DETR Small supplementary comparison. The Y-PPE source was recovered exactly, but the historical Construction-PPE corpus and required original weights could not be recovered. A managed-platform derivative did not satisfy the prespecified data-integrity criteria; no supplementary detector was trained. We have prepared explicit wording that the study is a YOLO11m case study and does not demonstrate architecture-independent degradation. This limitation is not equivalent to the requested comparative experiment. Location: §2.1, §4.1, Conclusion; patches F/G. Status: unresolved; consider requesting additional revision time rather than presenting a Y-only or non-equivalent comparison as fulfillment.

**R2.3 — Category mapping | Partially addressed**
See R1.2. The reconstructed Y-PPE structural audit and recorded filtering effects provide further evidence about the mapping and its limitations, including the conflicting within-train duplicate annotations. They do not establish that the same visual states have equivalent semantics across both datasets. Location: §2.2, §3.5; patch B.

**R2.4 — Sparse support | Additional descriptive support and uncertainty completed**
The proposed revision reports both object counts and class-positive image counts for negative-state test categories (e.g., no_boots: 15 objects in five C-PPE images and 30 objects in 15 Y-PPE images). The complementary image-level uncertainty endpoint avoids treating repeated seeds and same-image objects as independent population observations. Neither additional data nor independent sites were added. Location: Table Sx/Sy, §2.9, §4.1; patches B/C. Status: additional reporting, sparse support remains.

**R2.5 — Targeted experiments | Partially addressed, intervention not completed**
We have prepared an analysis separating observed size/support patterns from causal mechanisms. The Y-PPE filtering composition analysis and the existing checkpoint/dependence sensitivity results support more precise statements of what was and was not varied. No matched sampling, reweighting, augmentation or scale intervention was completed, and no new model-based error decomposition is claimed. Location: §3.5–3.7 and Discussion; patches B/E/F. Status: unresolved targeted experimental request.

**R2.6 — Near-zero recall | Partially addressed**
The fixed-threshold failures are interpreted as detection failures, not proof of lack of feature learning. The existing best.pt comparison shows that some class behavior depends on checkpoint policy, whereas no_boots remains undetected for Construction-PPE-trained models under both policies. New threshold curves and prediction-level classification/localization diagnostics are not available. Location: §3.3, §3.7, Discussion; patch E.

**R2.7 — Safety-oriented metrics | Additional metrics calculated**
We derived micro and macro recall/FNR over the three negative-state classes, worst-class mean recall, and pooled persistent misses from archived exact denominators. Micro FNR was 0.93851 and 0.98737 and pooled consensus missed fractions were 93/103 and 128/132 in the two directions. These complement aggregate AP and per-class recall. They are descriptive for the fixed models and do not quantify worker-level compliance, false-alarm constraints or alert latency. Class-specific false-positive burdens and threshold sweeps cannot be reconstructed from the currently available aggregates. Location: §2.5, after Table 5; patch D. Status: partial, additional recall-oriented metrics complete, operational false alarms not measured.

**R2.8 — Training and checkpoint controls | Partially addressed**
The original manuscript already reports a validation-selected best.pt sensitivity analysis. We have prepared a clearer distinction between a common final-epoch endpoint and validation selection; the author should confirm the original rationale. The archived best.pt results retain substantial aggregate losses but reveal changed class-specific behavior. This is checkpoint sensitivity, not a standard-augmentation training control. The latter was not completed. Location: §2.3, §3.7/Table 7, §4.1; patch F. Status: standard training control unresolved.

## Finalization checklist
- Insert manuscript patches into the editable manuscript, retain original full reviewer comments, verify every revised line anchor, number new tables and citations.
- Complete actual two-reviewer visual audit, or explicitly disclose lack of independent review. Do not claim cross-dataset semantic equivalence.
- Verify source/deposited artifacts and availability claims. Confirm deadline and seek extension if the author plans essential extra experiments.
- No claims of RF-DETR performance, standard training robustness, newly estimated AP uncertainty, or causal isolation.
