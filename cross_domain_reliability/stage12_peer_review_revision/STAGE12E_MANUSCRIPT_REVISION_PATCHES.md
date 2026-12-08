# RINENG-D-26-23702 — Evidence-grounded manuscript revision patches

**Working draft, 8 December 2026.** Source: submitted 27-page editorial PDF, manuscript numbered lines cited below. This file is a set of proposed replacements/insertions, not an edited submitted PDF or complete revised manuscript. Original tables and model outputs are retained unless explicitly supplemented. The tracked DOCX/LaTeX source is needed for final integration and line renumbering. No claims of newly trained models, human-reviewed annotations, or recovered missing predictions.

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
Add in Methods: "A post-review structural audit reconstructed the historical Y-PPE derivative and verified the full manifest and individual image/label SHA-256 digests. We examined within-image exact duplicate annotation rows, opposite-state overlap candidates (IoU >= 0.50), repeated image hashes and split-wise class support. These checks identify structural anomalies but cannot establish semantic correctness or absence of missing annotations. The historical Construction-PPE derivative was not recoverable during this revision; its reported support and filtering summaries are taken from the archived original experiment. No replacement corpus was used."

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

Use original split-wise counts plus class-positive image support below. Do not imply C-PPE structural or human audit was newly completed.
| Test domain | Class | GT objects | Positive images |
|---|---|---:|---:|
| Y-PPE | no_helmet | 14 | 12 |
| Y-PPE | no_gloves | 88 | 45 |
| Y-PPE | no_boots | 30 | 15 |
| Construction-PPE | no_helmet | 37 | 23 |
| Construction-PPE | no_gloves | 51 | 22 |
| Construction-PPE | no_boots | 15 | 5 |

Pending: incorporate actual independent human review findings only after review; no placeholder results, no claim of inter-rater agreement. Sampling protocol is STAGE12E_MANUAL_REVIEW_PROTOCOL.md. Do not equate aggregate Y-PPE audit with cross-domain semantic validation.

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

## D. Safety-oriented outcomes (original lines 199–213, after Table 5; R2.7)
Methods: "For the three PPE-negative-state classes, we additionally calculate object-support-weighted recall over the three fixed models, its complement (micro FNR), equal-class-weighted recall and its complement (macro FNR), the lowest class-mean recall, and the pooled fraction of ground-truth objects missed by all three models. If N_c is class-specific target support and T_c is the total matched TP count across three seeds, micro recall is sum(T_c)/(3 sum(N_c)); macro recall is the mean of T_c/(3N_c) across classes. For consensus missed count K_c the pooled consensus fraction is sum(K_c)/sum(N_c). These are descriptive fixed-operating-point summaries, not independent-sample estimates. Detectability by any of the three models is a persistence diagnostic, not the performance of a deployed ensemble."

Table Sz. Negative-state reliability across fixed checkpoints (conf=0.25, matching IoU=0.50).
| Metric | Y→C | C→Y |
|---|---:|---:|
| GT objects across three classes | 103 | 132 |
| Seed–object evaluation opportunities | 309 | 396 |
| Matched TP across seeds | 19 | 5 |
| FN across seeds | 290 | 391 |
| Micro recall | 0.06149 | 0.01263 |
| Micro FNR | 0.93851 | 0.98737 |
| Macro recall | 0.05211 | 0.01299 |
| Worst-class mean recall | 0 | 0 |
| Pooled three-seed consensus missed fraction | 93/103 (0.90291) | 128/132 (0.96970) |

Add Results: "Negative-state recall remained low under both support-weighted and equal-class aggregation. The pooled three-seed consensus fraction further indicates persistent misses across the evaluated training realizations. These summaries concern dataset-defined objects and the tested operating point, not safety-rule compliance decisions or independent workers, sites or alert episodes. Class-specific false-positive burden, threshold curves and latency cannot be estimated from the archived aggregates available for this revision."

## E. Failure interpretation (original lines 302–314, 340–344, 367–374, 426–447; R1.4, R2.5, R2.6)
Replace mechanistic language about a learned or unlearned class:
"Near-zero recall at the selected operating point does not distinguish lack of feature learning from insufficient confidence, confusion, localization error or annotation ambiguity. The no_boots training support was 226 in Y-PPE and 74 in Construction-PPE; the latter training set had no large no_boots objects under the study-specific size bins. Nevertheless, the cross-domain Construction-PPE-trained models missed all 30 no_boots objects in Y-PPE, including 6 small, 10 medium and 14 large objects. Y-PPE-trained models also missed all 15 Construction-PPE no_boots objects (11 small, 4 medium). Thus restricting the explanation to small objects is inconsistent with the observed failure support. The no_boots recall remained zero in both in-domain and cross-domain evaluation for Construction-PPE-trained models under last.pt and best.pt, whereas other negative-state classes improved in-domain under validation-selected checkpoints. This supports an operating-point-specific, checkpoint-persistent detection failure, not proof of absent learned representation. Annotation differences, class exposure, appearance and training policy are plausible contributors; none has been isolated experimentally."

Optional additional supplement: "A platform-transfer audit identified small annotation-coordinate differences in a managed derivative; 45 of 8774 matched boxes had IoU below 0.90 despite corner displacement no greater than 0.5 pixels, and all 45 had source areas below 256 pixels² at 640×640. This demonstrates geometric sensitivity of small annotations, not the mechanism of missed detections in the original experiment. The managed derivative was not used for training or evaluation." Keep this diagnostic separate from historical failure evidence; not required in main text.

## F. Training protocol and limitations (original lines 173–186, 405–413, 462–492; R2.2, R2.8)
Add last.pt rationale (author must confirm it accurately reflects the original design decision): "The common final-epoch checkpoint defines an identical nominal training endpoint for each run without source-validation checkpoint selection. It is not assumed to be optimal. The existing best.pt sensitivity analysis addresses checkpoint selection separately from the augmentation/training recipe, and shows that aggregate cross-domain losses persist under both checkpoint policies."

Add limitations: "No additional architecture or standard-augmentation training control was completed during this revision. An attempted managed-platform transfer of the Y-PPE training/validation subset failed prespecified data-integrity criteria, and the historical Construction-PPE dataset and original trained weights were not recovered for new experiments. The original recorded results are retained; the additional analyses use archived metrics and verified Y-PPE dataset reconstruction only. Consequently, neither architecture-independent transfer nor robustness to standard training augmentation is demonstrated. A causal attribution of the degradation to class imbalance, annotation semantics, object scale, or model characteristics is not warranted. Site-level uncertainty and AP resampling remain unresolved. The new image-level exact interval is a different estimand and does not solve the original object-level boundary inference problem."

Before final submission: verify all availability statements and access to deposited files; DOI links 10.5281/zenodo.23550612 and 10.5281/zenodo.23550770 could not be opened in the current web check (not evidence that the DOIs are invalid). No unsupported assurances of reproducibility. Request extension if needed for materially unfulfilled experimental comments, particularly R2.2 and R2.8.

## G. Conclusion (original lines 503–517)
Keep quantitative original results. Replace general architecture/deployment implications with: "For YOLO11m under the evaluated controlled protocol, substantial cross-domain degradation persisted across three training realizations and the reported checkpoint and split-dependence sensitivity analyses. Negative-state detection was particularly weak and exhibited both in-domain limitations and additional transfer deficits. These results motivate external-domain, class-specific validation for PPE monitoring, but do not establish performance on unseen sites, other architectures, standard training recipes or operational safety outcomes."
