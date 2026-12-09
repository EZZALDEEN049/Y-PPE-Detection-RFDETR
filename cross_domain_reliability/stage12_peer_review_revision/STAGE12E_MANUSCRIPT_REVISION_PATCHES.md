# RINENG-D-26-23702 — Evidence-grounded manuscript revision patches

**Working draft, 8 December 2026.** Source: submitted 27-page editorial PDF, manuscript numbered lines cited below. This file is a set of proposed replacements/insertions, not an edited submitted PDF or complete revised manuscript. Original tables and model outputs are retained unless explicitly supplemented. The tracked DOCX/LaTeX source is needed for final integration and line renumbering. No claims of newly trained models or human-reviewed annotations. Recovered data and checkpoint evidence supports the additional diagnostics documented in the companion update.

## A. Introduction and related work (original lines 28–43, 44–85; R1.1, R1.3, R2.1)
Replace the contribution framing (lines 28–43 and 76–85), avoiding repetition:
"The study addresses a narrower question than detector development or domain adaptation: how much reliability is lost when a fixed detector is transferred between two PPE datasets, and how can an external-domain deficit be distinguished from a class that is already poorly detected in-domain? The empirical estimands are paired within-source, within-seed in-domain–external-domain differences, class-specific recall deficits at a fixed operating point, and persistent object-level misses across three training realizations. Reporting the in-domain baseline alongside the transfer deficit prevents a near-floor baseline from being misinterpreted as robustness to domain shift. The checkpoint and split-dependence analyses assess the sensitivity of these findings to two specific methodological choices. This is a reliability-oriented case study of YOLO11m, not a new learning algorithm, a claim of first cross-domain PPE evaluation, or evidence of architecture-independent degradation."

Insert after discussion of recent PPE benchmarks (original lines 51–56; assign reference numbers during integration):
"Wang et al. (2025a) compared YOLOv10 and transformer-enhanced configurations for helmet monitoring using surveillance and body-worn imagery. Wang (2025b) extended this direction to multiple non-PPE categories using on-site and public imagery, and compared ViT, Swin Transformer and PVT backbones. The latter study also reported lower detection accuracy for non-glove and non-shoe categories relative to non-helmet detection, and examined augmentation and scale-specific performance. These studies highlight the relevance of acquisition viewpoint, category definitions, object scale and architecture. Their accuracy and efficiency comparisons are complementary to, rather than directly comparable with, our frozen bidirectional transfer estimand. A non-shoe category should not be assumed equivalent to our dataset-defined no_boots category without checking the annotation policy. The present study neither isolates the effect of camera viewpoint nor evaluates those alternative architectures; it quantifies observed transfer deficits under a fixed training and evaluation protocol."

References to add (metadata checked against publisher results; 2025a available abstract only, 2025b publisher HTML examined):
- Wang S, Park S, Kim J, Kim J. Safety Helmet Monitoring on Construction Sites Using YOLOv10 and Advanced Transformer Architectures with Surveillance and Body-Worn Cameras. Journal of Construction Engineering and Management. 2025;151(11). https://doi.org/10.1061/JCEMD4.COENG-16760
- Wang S. Automated non-PPE detection on construction sites using YOLOv10 and transformer architectures for surveillance and body worn cameras with benchmark datasets. Scientific Reports. 2025;15:27043. https://doi.org/10.1038/s41598-025-12468-8
Do not assert either paper lacked external evaluation; the first full text was not accessible. Retain original cross-site and domain-adaptation references; no exhaustive novelty assertion.

## B. Dataset harmonization / results (original lines 133–159, 221–232, 362–374; R1.2, R2.3, R2.4)
Add in Methods: "A post-review structural audit reconstructed the historical Y-PPE derivative and verified the full manifest and individual image/label SHA-256 digests. We examined within-image exact duplicate annotation rows, opposite-state overlap candidates (IoU >= 0.50), repeated image hashes and split-wise class support. These checks identify structural anomalies but cannot establish semantic correctness or absence of missing annotations. Both frozen historical derivatives were subsequently recovered from the verified bundle; the structural audit was extended to Construction-PPE. No replacement corpus was used."

Add in Results: "Stage 4.5 filtering excluded 510/2,288 (22.3%) Y-PPE images and 36/1,352 (2.7%) Construction-PPE images. Shared-class instance counts changed from 11,618 to 9,471 and from 9,904 to 9,514, respectively. The negative-state class distributions changed unevenly (Table Sx). In Y-PPE, no_boots instances decreased from 544 to 310; the descriptive size-stratum counts changed from 235/160/149 to 92/69/149 for small/medium/large objects. In the verified Y-PPE derivative, the structural audit found no exact duplicate normalized annotation rows within an image or exact cross-split image hashes. No opposite-state box pairs satisfied the predefined overlap criterion. However, one pair of byte-identical training images contained conflicting bounding-box geometry: both had two boots annotations, with pairwise IoUs of 0.857 and 0.711. This within-training inconsistency preceded the post-review transfer attempt. We retained the original data and did not adjudicate or replace either annotation. Structural consistency therefore does not establish semantic equivalence. The asymmetric filtering changes the evaluated populations, and its effect on model performance has not been isolated."

Table Sx. Archived Stage 4 to frozen Stage 4.5 negative-state object support (all splits combined).
| Dataset | Class | Before | After | Removed (%) |
|---|---|---:|---:|---:|
| Y-PPE | no_helmet | 256 | 167 | 34.77 |
| Y-PPE | no_gloves | 1373 | 1016 | 26.00 |
| Y-PPE | no_boots | 544 | 310 | 43.01 |
| Construction-PPE | no_helmet | 485 | 432 | 10.93 |
| Construction-PPE | no_gloves | 556 | 505 | 9.17 |
| Construction-PPE | no_boots | 115 | 93 | 19.13 |

The additional structural audit covered 1,778 Y-PPE images (9,471 objects) and 1,316 Construction-PPE images (9,514 objects). Neither dataset had exact duplicate annotation rows, opposite-state overlaps meeting IoU ≥ 0.50, or exact within-dataset cross-split image hash groups. These checks do not establish scene independence, semantic equivalence or annotation completeness. Use original split-wise counts plus verified class-positive image support below.
| Test domain | Class | GT objects | Positive images |
|---|---|---:|---:|
| Y-PPE | no_helmet | 14 | 12 |
| Y-PPE | no_gloves | 88 | 45 |
| Y-PPE | no_boots | 30 | 15 |
| Construction-PPE | no_helmet | 37 | 23 |
| Construction-PPE | no_gloves | 51 | 22 |
| Construction-PPE | no_boots | 15 | 5 |

Independent human visual review was not completed and inter-rater agreement was not measured; two reviewers were unavailable. Do not equate structural audit with cross-domain semantic validation.

## C. Statistical methods and Table 6 (original lines 241–252, 345–355, 478–483; R1.5/R2.4)
Insert in Methods:
"Percentile resampling of observed images cannot generate an unobserved successful detection when all observed objects were missed. We therefore retain the empirical object-level estimates but mark degenerate percentile intervals as non-informative for unseen outcomes. As a complementary estimand, define complete image-level consensus failure for a class-positive image as the event that every ground-truth object of that class is missed by all three fixed models. Let m denote the number of class-positive images and d the number of ground-truth objects detected by at least one model. Without the allocation of these d objects to images, the number q of complete-failure images satisfies max(0,m−d) ≤ q ≤ m−I(d>0). We report the observed rate bounds q/m and the envelope of two-sided pointwise 95% Clopper–Pearson intervals over feasible q. When d=0, q=m and the exact interval is [(0.025)^(1/m),1]. This is conditional on the three fitted models and independent, exchangeable class-positive images. It does not account for site/scene correlation, and it is not a confidence interval for the object-level miss rate, a seed-population estimate, or a simultaneous interval."

Table 6 correction: retain original nondegenerate object-level bootstrap entries with their original scope. Replace no_boots degenerate CI notation (0.000–0.000 and 1.000–1.000) with a dash and footnote "Observed bootstrap distribution is degenerate; no informative uncertainty interval for unseen outcomes is estimated here. See Table Sy for a different image-level estimand." Explain that nondegenerate intervals may still reach a boundary and remain conditional on image resampling.

Table Sy. Complete image-level consensus-failure rate and exact interval/envelope.
| Direction | Class | GT objects | Class-positive images m | Complete failure images q | Observed q/m | 95% CP interval/envelope |
|---|---|---:|---:|---|---|---|
| Y→C | no_helmet | 37 | 23 | 17–22 | 0.739–0.957 | 0.516–0.999 |
| Y→C | no_gloves | 51 | 22 | 18–21 | 0.818–0.955 | 0.597–0.999 |
| Y→C | no_boots | 15 | 5 | 5 | 1.000 | 0.478–1.000 |
| C→Y | no_helmet | 14 | 12 | 11 | 0.917 | 0.615–0.998 |
| C→Y | no_gloves | 88 | 45 | 42–44 | 0.933–0.978 | 0.817–0.999 |
| C→Y | no_boots | 30 | 15 | 15 | 1.000 | 0.782–1.000 |

Intervals/envelopes rounded here; exact values retained in Stage12C output. q is not point identified for three rows. This envelope is conservative under the specified independent-image model, not a direct interval of the original object-level statistic.

Add Results: "The observed complete-image consensus failure for no_boots was 5/5 and 15/15 in the two directions, with exact image-level 95% intervals of 0.478–1.000 and 0.782–1.000. Thus an observed all-missed sample does not imply certainty for future images. The other classes retain partial-identification bounds wherever per-image object allocation is unavailable."

Additional AP uncertainty (Stage 11E2): "The six fixed checkpoints were reevaluated under the AP protocol, and per-image matched statistics reproduced the validator AP exactly in all 12 cells. We drew 2,000 image-level bootstrap replicates (seed 20261009), retaining draws containing all nine classes and pairing the image samples across fixed models within each test domain, independently between domains. The mean in-domain minus cross-domain mAP50:95 gaps were 0.169971 (95% percentile interval 0.135033–0.212810) for Y-PPE training and 0.169680 (0.136881–0.205328) for Construction-PPE training. The intervals are conditional on the fixed models and class-presence-conditioned image draws, not site-level or seed-population inference. The maximum absolute validator AP difference from the historical Stage 6 estimates was 0.000002146; original point estimates are retained."

## D. Safety-oriented outcomes (original lines 199–213, after Table 5; R2.7)
Methods: "For the three PPE-negative-state classes, we pool TP, FP and FN across the three fixed seeds at confidence 0.25, matching IoU 0.50 and NMS IoU 0.70, using the original Stage 6 class-matched operating-point evaluation. Micro recall is TP/(TP+FN), FNR is FN/(TP+FN), precision is TP/(TP+FP), F1 is 2TP/(2TP+FP+FN), and FPPI is FP/(3N_test), where N_test includes all test images. Macro recall and FNR are equally weighted class means. Worst-class recall is the minimum class recall. Precision is undefined when there are no predictions. Separately, pooled consensus missed fractions are the number of annotated objects missed by all three models divided by their ground-truth support. Repeated seed evaluations are not independent object or worker samples."

Table Sz. Negative-state reliability at the original fixed operating point.
| Metric | Y→Y | C→C | Y→C | C→Y |
|---|---:|---:|---:|---:|
| Seed–object opportunities | 396 | 309 | 309 | 396 |
| Seed–image opportunities | 558 | 414 | 414 | 558 |
| TP | 126 | 6 | 19 | 5 |
| FP | 41 | 15 | 156 | 0 |
| FN | 270 | 303 | 290 | 391 |
| Micro recall | .31818 | .01942 | .06149 | .01263 |
| Micro FNR | .68182 | .98058 | .93851 | .98737 |
| Macro recall | .32641 | .01554 | .05211 | .01299 |
| Macro FNR | .67359 | .98446 | .94789 | .98701 |
| Micro precision | .75449 | .28571 | .10857 | 1.00000 |
| Micro F1 | .44760 | .03636 | .07851 | .02494 |
| FPPI | .07348 | .03623 | .37681 | .00000 |

Supplementary class-specific FPPI and recall (original Stage 6).
| Direction | Class | Recall | FNR | FPPI |
|---|---|---:|---:|---:|
| Y→C | no_helmet | .11712 | .88288 | .09420 |
| Y→C | no_gloves | .03922 | .96078 | .23913 |
| Y→C | no_boots | .00000 | 1.00000 | .04348 |
| C→Y | no_helmet | .02381 | .97619 | .00000 |
| C→Y | no_gloves | .01515 | .98485 | .00000 |
| C→Y | no_boots | .00000 | 1.00000 | .00000 |

Results: "Both cross-domain directions had zero worst-class recall. The pooled consensus missed fractions remained 93/103 (0.90291) and 128/132 (0.96970) for Y→C and C→Y, respectively. The observed precision of 1.0 for C→Y is based on five true positive predictions and 391 missed object–model opportunities; it does not establish reliability. The FPPI measures unmatched object predictions relative to the annotated reference, not field alarm events."

Separate supplementary diagnostic (archived Stage 11E2 AP matches): "We examined seven confidence cutoffs (0.001, 0.01, 0.05, 0.10, 0.25, 0.50, 0.75) by filtering saved post-NMS AP matching flags at IoU 0.50, without rematching at each cutoff. In Y→C, the change from 0.25 to 0.001 increased micro recall from 0.06796 to 0.11974 and FPPI from 0.36473 to 1.27536. In C→Y, recall increased from 0.01515 to 0.03788 and FPPI from 0 to 0.08602. These results are not replacements for Stage 6: at 0.25, 11/36 seed–class recall comparisons differed between the protocols. No operating threshold was selected using the test data. Neither worker-level compliance, operational false alarms nor alert latency was measured."

Full four-direction class and threshold aggregates: evidence/stage12e_safety_metrics_reconciled.csv. Assign table numbers on manuscript integration.

## E. Failure interpretation (original lines 302–314, 340–344, 367–374, 426–447; R1.4, R2.5, R2.6)
Replace mechanistic language about a learned or unlearned class:
"Near-zero recall at the selected operating point does not distinguish lack of feature learning from insufficient confidence, confusion, localization error or annotation ambiguity. The no_boots training support was 226 in Y-PPE and 74 in Construction-PPE; the latter training set had no large no_boots objects under the study-specific size bins. Nevertheless, the cross-domain Construction-PPE-trained models missed all 30 no_boots objects in Y-PPE, including 6 small, 10 medium and 14 large objects. Y-PPE-trained models also missed all 15 Construction-PPE no_boots objects (11 small, 4 medium). Thus restricting the explanation to small objects is inconsistent with the observed failure support. The no_boots recall remained zero in both in-domain and cross-domain evaluation for Construction-PPE-trained models under last.pt and best.pt, whereas other negative-state classes improved in-domain under validation-selected checkpoints. This supports an operating-point-specific, checkpoint-persistent detection failure, not proof of absent learned representation. Annotation differences, class exposure, appearance and training policy are plausible contributors; none has been isolated experimentally."

Additional focused diagnostic: "Across all 20 test images containing no_boots (45 annotated objects), we used the six original models on CPU with 640 px inputs, NMS IoU 0.70 and post-NMS confidence cutoffs 0.001 and 0.25. At 0.001, no same-class predicted box overlapped a no_boots annotation at IoU ≥ 0.50 in either cross-domain direction. No non-person prediction overlapped at IoU ≥ 0.10 in 27/45 Y→C and 72/90 C→Y object–model opportunities. Boots predictions overlapped at IoU ≥ 0.50 in 0/45 and 6/90 opportunities, respectively. These nonexclusive overlap indicators are not a one-to-one error taxonomy; the CPU predict protocol is distinct from archived AP matching. They do not establish causal effects of class imbalance, visibility or annotation policy."

Optional additional supplement: "A platform-transfer audit identified small annotation-coordinate differences in a managed derivative; 45 of 8774 matched boxes had IoU below 0.90 despite corner displacement no greater than 0.5 pixels, and all 45 had source areas below 256 pixels² at 640×640. This demonstrates geometric sensitivity of small annotations, not the mechanism of missed detections in the original experiment. The managed derivative was not used for training or evaluation." Keep this diagnostic separate from historical failure evidence; not required in main text.

## F. Training protocol and limitations (original lines 173–186, 405–413, 462–492; R2.2, R2.8)
Add last.pt rationale (author must confirm it accurately reflects the original design decision): "The common final-epoch checkpoint defines an identical nominal training endpoint for each run without source-validation checkpoint selection. It is not assumed to be optimal. The existing best.pt sensitivity analysis addresses checkpoint selection separately from the augmentation/training recipe, and shows that aggregate cross-domain losses persist under both checkpoint policies."

Add limitations: "No additional architecture or standard-augmentation training control was completed during this revision. An attempted managed-platform transfer of the Y-PPE training/validation subset failed prespecified data-integrity criteria, but both exact frozen datasets and original YOLO checkpoints were subsequently recovered. Current Colab GPU allocation is unavailable. The original recorded results are retained; additional analyses use verified frozen data, archived matches and focused CPU inference. Consequently, neither architecture-independent transfer nor robustness to standard training augmentation is demonstrated. A causal attribution of the degradation to class imbalance, annotation semantics, object scale, or model characteristics is not warranted. Site-level uncertainty remains unresolved; the new AP resampling is conditional on the fixed models and observed image samples. The new image-level exact interval is a different estimand and does not solve the original object-level boundary inference problem."

Before final submission: verify all availability statements and access to deposited files; DOI links 10.5281/zenodo.23550612 and 10.5281/zenodo.23550770 could not be opened in the current web check (not evidence that the DOIs are invalid). No unsupported assurances of reproducibility. Request extension if needed for materially unfulfilled experimental comments, particularly R2.2 and R2.8.

## G. Conclusion (original lines 503–517)
Keep quantitative original results. Replace general architecture/deployment implications with: "For YOLO11m under the evaluated controlled protocol, substantial cross-domain degradation persisted across three training realizations and the reported checkpoint and split-dependence sensitivity analyses. Negative-state detection was particularly weak and exhibited both in-domain limitations and additional transfer deficits. These results motivate external-domain, class-specific validation for PPE monitoring, but do not establish performance on unseen sites, other architectures, standard training recipes or operational safety outcomes."

## H. Exploratory inference-resolution sensitivity (R1.4, R2.5, R2.6)
Methods insertion (§2.9 or supplemental methods): “The six original final-epoch checkpoints were evaluated at inference input sizes 640 and 960 on the no_boots-positive subsets (Y: 15 images, 30 annotations; C: 5 images, 15 annotations), using confidence 0.25, NMS IoU 0.70 and class-matching IoU 0.50. For Y→Y, we independently recomputed paired percentile intervals using 100,000 draws of 15 image clusters with replacement, pooling counts across the three fixed checkpoints and using identical sampled clusters for both resolutions. Differences are defined as 960 minus 640. Leave-one-image-out sensitivity recomputed pooled differences after each individual image omission. The intervals are nominal metric-wise and assume independent image clusters; no training-seed population or site-level uncertainty is estimated.”

Results insertion (§3.5, supplemental table):
| Metric | 640 | 960 | Difference | Independent nominal 95% CI |
|---|---:|---:|---:|---|
| Precision | .9167 | .7059 | −.2108 | [−.3744, −.0447] |
| Recall | .3667 | .2667 | −.1000 | [−.2949, .0889] |
| F1 | .5238 | .3871 | −.1367 | [−.3338, .0822] |

“Higher inference resolution did not improve the observed no_boots metrics in this subset. Only the precision interval excluded zero, and all 15 leave-one-image-out point differences remained negative for each metric. All other source/target combinations retained zero true positives at both resolutions. These results are conditional on class-positive images and the existing checkpoints; they do not isolate training-resolution, class imbalance, visibility or annotation effects. The contrast is exploratory unless prespecification can be demonstrated. No operating resolution was selected on the test results.”

Evidence: STAGE12E_PAIRED_BOOTSTRAP_INDEPENDENT_AUDIT.md. Use corrected Y→C 640 counts 0/1/45. This is a proposed insertion, not an edit of the submitted-baseline DOCX.

## I. Historical semantic evidence and extended frozen-data audit (R1.2, R2.3)
Methods/limitations insertion candidate: “Before harmonized training, a recorded semantic audit prepared 108 visual panels, with six examples per class and dataset drawn from training and validation splits only. The recorded adjudications supported comparable object/state definitions and localization region types for the three negative-state classes, while contextual equivalence was judged partial. We therefore distinguish a visual PPE-negative head, hand or footwear state from a context-validated occupational violation. Subsequent structural verification confirmed the exact frozen image/label membership and file hashes (6,188 files). These checks and the historical qualitative review support the mapping rationale but cannot establish the absence of semantic inconsistencies, occlusion-related discrepancies or missing labels.”
A deterministic cross-domain review packet has been prepared (486 unique images; 283 Y-PPE, 203 Construction-PPE), but do not report this as completed review or calculate agreement without actual ratings. Update methods/results with actual human assessment only after verification. Evidence: STAGE12E_CROSS_DOMAIN_SEMANTIC_AUDIT_PREPARATION.md. Proposed insertion only; actual DOCX not edited here.

## J. Optional exploratory annotation screening evidence (R1.2/R2.3/R1.4/R2.6)
Author-review gate: the AI-assisted visual screening in STAGE12E_AI_ASSISTED_SEMANTIC_SCREENING.md is a completed exploratory analysis, not a validated manual annotation audit. After checking its observations and appropriate disclosure, report it separately from structural verification and historical Stage 3 judgments. Suggested cautious wording: “An exploratory AI-assisted review of 70 existing negative-state boxes and 24 separately selected images identified potential localization discrepancies and missing-label candidates, particularly in the inspected Construction-PPE records. These findings motivate caution about annotation-policy equivalence, but neither quantify dataset-wide annotation error nor establish its causal contribution to cross-domain degradation. The frozen labels and evaluation protocols remain unchanged.” If actual human ratings are obtained, report their denominators and methodology separately. Do not present any AI assessment as human expert judgment. No manuscript DOCX edited here.

### Update to optional patch J — cumulative extension
If the author validates the exploratory observations and approves disclosure, use the cumulative counts from STAGE12E_AI_ASSISTED_SEMANTIC_SCREENING_EXTENSION.md rather than earlier screening counts: 103 existing targets (54 Y-PPE, 49 Construction-PPE), 36 unconditioned images (18 per domain), 134 unique images overall. Suspected localization flags 0/54 versus 13/49; uncertain 7/54 versus 11/49. Candidate omission images 0/18 versus 6/18. Report as descriptive AI-assisted visual flags, not validated annotation errors or rates generalizable to the datasets. The prior 486-image human protocol remains incomplete. No labels or model settings changed, no causal attribution, and no actual DOCX edit.

### Optional patch J — updated priority screening
If author validates and approves use, replace earlier counts with 118 target records, 36 unconditioned image records, 149 distinct images; 76 compatible, 20 uncertain, 22 possible spatial mismatches. The 15-target Construction-PPE extension is deliberately focused on no_gloves/no_boots, so describe sample-specific counts, not prevalence. Eight re-reviews retained uncertain, not counted as new. Human validation pending; no actual DOCX edited.

### Optional patch J — batch 4 cumulative update
Subject to author verification and disclosure, supersede older counts with 150 target records and 36 unconditioned image records across 181 distinct images; 99 compatible, 26 uncertain, 25 possible spatial mismatches. The Construction-PPE flags include 12 no_gloves and 11 no_boots targets. Descriptive AI-assisted screen of sequentially selected examples, not a validated comparative annotation-error rate. Full human review pending. No DOCX edit.

### Optional patch J — batch 5 cumulative update
If author verifies observations and approves disclosure, use updated completeness counts: 48 unconditioned records (24 per domain), candidate omission images 0 in Y-PPE and 11 in Construction-PPE (2 head, 9 hand, 2 footwear, overlapping categories). 150 existing-box ratings unchanged; 193 distinct images. Descriptive AI-assisted flags, not verified missing-label rates or operational safety violations. No causal inference or actual DOCX edit.

### Optional patch J — batch 6 cumulative update
Subject to author verification and disclosure, replace earlier counts with 180 target observations (90 per domain) and 48 unconditioned observations across 223 distinct images. 117 compatible, 34 uncertain, 29 possible spatial mismatches; 14 hand and 12 footwear flags, all in Construction-PPE. Prior 11 omission candidate images unchanged. No generalizable error rate, causal effect or independent human review established. No actual DOCX edit.

### Optional patch J — batch 7 cumulative update
Subject to author validation and disclosure, use 66 unconditioned image records (33 per domain) with 12 possible omissions in Construction-PPE and none in Y-PPE; 180 existing-box records unchanged. 241 distinct images overall. Note visual scene resemblance across splits as possible dependence only; no verified near-duplicate finding. Descriptive AI-assisted observations, not validated population rates or independent human judgments. No actual DOCX edit.

### Conditional patch K — split/source dependence limitation (requires human/source validation)
Do not insert as a final result yet. The full-dataset screening suggests that image-level random splits may not be independent at the scene/source level. Before claiming independent cross-domain generalization, verify candidate groups against source/video/site metadata and rerun a group-wise split evaluation. If this cannot be completed, add a limitation stating that potential repeated subjects/scenes across partitions may inflate performance and narrow the generalization claim. Cross-domain near-identical images also have different annotation boxes/class counts; the annotation protocol must be reconciled before interpreting these differences as errors. No final DOCX edit has been made.

### Conditional patch K — reconciliation with prior Stage 2 integrity closure
Before adding any split-dependence statement, explicitly distinguish the earlier Stage 2 PASS (exact duplicates and explicit source-prefix groups under dHash/manual adjudication) from the supplementary DCT-pHash/ORB/SSIM screen. Do not imply that the earlier PASS was invalidated; state that broader scene/source independence remains unproven because source IDs are absent and pair-level reconciliation is pending. Do not call candidates confirmed leakage or change the frozen split post hoc. If independently confirmed, add a limitation and perform a prespecified group-wise sensitivity evaluation. No DOCX edit.


### Preservation status — full-dataset similarity evidence
The full-dataset report, sanitized aggregate CSV and preservation receipt are now saved and readback-verified on `revision/stage12`; private archive v02 is retained in the restricted Drive audit folder with its size/SHA-256/parent/non-shared metadata verified. This is an evidence-preservation milestone only. Do not convert candidate similarities into a confirmed leakage statement, do not reverse the earlier Stage 2 PASS outside its original scope, and do not insert final manuscript wording until source provenance, historical pair-level reconciliation and independent adjudication are complete. No DOCX was edited.


### Patch L — exploratory source-candidate sensitivity bounds (executed, integration pending)
Suggested manuscript text: “To assess whether the flagged source/scene candidates alone could account for the observed negative-state detection failures, we considered the union of the previous conservative exclusion set and the supplementary perceptual-similarity retrieval set (60 unique test images). This post hoc sensitivity mask retained 100 of 103 and 127 of 132 annotated negative-state objects in Construction-PPE and Y-PPE, respectively. At the frozen operating point, the retained false-negative count for each class must lie between max(0,F−R) and min(F,N−R), where F is the full-cohort false-negative count, N is the full-cohort seed-object opportunity count, and R is the number of seed-object opportunities in the masked images. Summing the class-specific bounds gives pooled FNR ranges of 93.67–96.67% for Y→C and 98.69–99.74% for C→Y. The no_boots FNR necessarily remains 100% in both directions. Thus, removing the flagged test images alone cannot eliminate the observed failure of the fixed checkpoints. These bounds are not confidence intervals, measured subset scores or evidence of source-independent generalization; retraining on source-disjoint data could yield different results.” Add to sensitivity analysis and limitations; retain primary results unchanged. The executed aggregate-count sensitivity analysis reconciled Stage11's 29 conservative candidate test images with Stage12E's 54 retrieval candidates: intersection 23; union 60 (40 C,20 Y). The virtual retained sets contain 98 C and 166 Y images and 100/103 C and 127/132 Y annotated negative-state objects. At the frozen Stage6 operating point, class-specific aggregate FN allocation bounds yield pooled FNR Y→C [0.936667,0.966667], C→Y [0.986877,0.997375], C→C [0.98,1], Y→Y [0.669291,0.708661]. Both cross-domain no_boots FNRs remain exactly 1 (45/45 and 84/84 seed-object opportunities). These are deterministic finite-cohort bounds conditional on archived counts, not confidence intervals or actual subset inference. No split/label/checkpoint changes, no new source adjudication. See `STAGE12E_SOURCE_CANDIDATE_FNR_BOUNDS_2026-12-09.md`.


### Patch M — executed archive sensitivity (integration pending)
Report six-mask AP gap comparison; state that the largest mask preserved direction but not magnitude. Full vs union AP values and threshold-filtered counts must use the distinct archive protocol, not Stage6 primary fixed-point counts. Executed archived per-image rescoring of 12 recovered Stage11E2 NPZs (six last.pt models, 1,944 model-image records), six masks. All image membership and class counts match frozen labels; mAP50:95 and AP50 full-cohort reconstruction exact (12/12); AP75 max discrepancy vs Stage6 5.9515e-6. Union AP YY .281711, YC .093315, CC .204279, CY .084802; gaps .188396 Y and .119477 C versus .169971 and .169680 full. Both gaps positive across six masks; magnitude sensitive. Threshold-filtered archived AP matches (conf>=.25) union negative FNR YY .692913, YC .93, CC .99, CY .984252. Zero no_boots TP persists YC/CY/CC. These are not Stage6 rematched counts (90/108 seed-class count triples differ, 23/36 negative triples); no raw box coordinates recovered. Preserve Stage6 count bounds separately. No new inference/training, label/split changes, human adjudication or causal leakage claims. Full report: `STAGE12E_ARCHIVED_PREDICTION_SENSITIVITY_2026-12-09.md`. Private archive ID 1vmMXraAG0ckTejZoo_0_W-O2uTjCrMea, 218445 bytes SHA256 85d9fc3147206e3dbd51126d3bd66aa2a88934b135ae5a40b5ecf3eb2071c148; Drive size/hash/parent/shared=false verified.
No actual DOCX edit. Do not label the remaining subset as source-independent.
