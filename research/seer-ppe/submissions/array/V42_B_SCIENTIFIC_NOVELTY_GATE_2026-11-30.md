# V42-B — Scientific novelty gate and Array revision strategy
2026-11-30. Internal research development; not a claim of submission clearance.

## Diagnosis and decision
The RINENG editor's only explicit ground was insufficient scientific significance. The absence of detailed reviews prevents attribution to any single methodological defect. The working V40 manuscript (blob 67e0d19442a35fbecbc8a77fd0123fe4a850d525, examined previously) and V42-A show a defensible conditional diagnostic, but not a demonstrated new explainer or safety intervention. Array is the target journal; the transfer invitation indicates guaranteed peer review, not acceptance. No transfer or submission performed here.

## Focused literature screen (not systematic review)
| Source | Existing contribution | Implication for our novelty |
|---|---|---|
| D-RISE, Petsiuk et al. CVPR 2021 | Random masks; joint localization/category similarity | Instance-specific black-box attribution is established; require matched comparator |
| Yeh et al., NeurIPS 2019, On the (In)fidelity and Sensitivity of Explanations | Perturbation-dependent infidelity and sensitivity; a constant explanation may be stable | Stability is not fidelity; test independent response endpoint |
| HiPe, Pattern Recognition 2022 | Hierarchical adaptive masking for efficient saliency | Multiresolution or adaptive refinement alone not novel |
| D-CLOSE, PMLR 222, 2024 | Detector explanations based on segmentation, comparison on COCO/YOLOX | Mask structure and stability already studied |
| BODEM, 2024 | Hierarchical random masking for object detection | Do not claim first hierarchical detector explainer |
| D-MFPP, Results in Engineering 2024, 103498 | Morphological multiscale segment masks; D-Deletion | Compare actual methods at equal budgets, not random cell orders |
| Evaluating feature attribution methods in the image domain, Machine Learning 2024 | Sensitivity-n and perturbation consistency metrics | Sum versus joint response already has conceptual antecedents |
| D-CRISP, 2026 | Combination of random and segment masks | Combining perturbation operators not inherently new |
| Explainability Metrics for Object Detection Models, 2026 | Detection-loss score and evaluation protocol | Explicitly compare localization/confidence matching and avoid new-score novelty claims |
| Array 2024, 100340 | PPE-related seat belt detection from UAV images | Application fit, not an XAI comparator |
| Array 2026, 101222 | Understanding predictive cues in CLIP-based synthetic image detection | Diagnostic evaluation fits scope, but not proof of acceptance |

Source links:
https://openaccess.thecvf.com/content/CVPR2021/html/Petsiuk_Black-Box_Explanation_of_Object_Detectors_via_Saliency_Maps_CVPR_2021_paper.html
https://proceedings.neurips.cc/paper_files/paper/2019/hash/a7471fdc77b3435276507cc8f2dc2569-Abstract.html
https://www.sciencedirect.com/science/article/pii/S0031320322002242
https://proceedings.mlr.press/v222/truong24a.html
https://arxiv.org/abs/2303.17249
https://doi.org/10.1016/j.rineng.2024.103498
https://doi.org/10.1007/s10994-024-06550-x
https://doi.org/10.3233/FAIA250809
https://doi.org/10.1007/978-3-032-45476-8_10
https://doi.org/10.1016/j.array.2024.100340
https://doi.org/10.1016/j.array.2026.101222

This is a targeted search of abstracts and available publisher records, not a complete full-text or systematic novelty audit. No first-ever claim. Original Array guide https://www.sciencedirect.com/journal/array/publish/guide-for-authors returned HTTP 403; scope is supported by https://www.scimagojr.com/journalsearch.php?q=21101080486&tip=sid. Final article-type, length and format remain unverified.

## Executed archive analysis
See V42_B_EXPLORATORY_COVARIATE_RESULTS_2026-11-30.json and ../../tools/v42b_archive_audit.cjs (script actually lives in research/seer-ppe/tools/). Matched all 459 archived geometry records, all 24 selected images and all 48 target IDs, checking source/category/dimensions. 45 estimable rho values; three missing retained. All predictors use original archived V26 data; area is predicted box width times height divided by image area; annotation and detection counts proxy scene density, not verified occlusion. 2,000 image-block bootstrap draws (24 clusters per draw), seed 421130, percentile descriptive intervals, and leave-one-image-out sensitivity. No inference calls.

| Covariate | Spearman | LOIO min/max | Descriptive bootstrap 95% |
|---|---:|---|---|
| Confidence | 0.355724 | 0.315599 / 0.419590 | 0.078208 / 0.598544 |
| Reference IoU | 0.214067 | 0.145225 / 0.285542 | -0.096418 / 0.475880 |
| Relative box area | 0.209587 | 0.167824 / 0.261375 | -0.049204 / 0.424126 |
| Reference box count | -0.236095 | -0.328336 / -0.192237 | -0.476875 / 0.058842 |
| Detector box count | -0.191654 | -0.277179 / -0.144154 | -0.436400 / 0.087981 |

No multiplicity-adjusted inference, causal claim, validated predictor, calibrated threshold, or population confidence interval. Cluster resampling respects image grouping but cannot establish site independence. All five analyses are post hoc. Category group sizes 3–5 estimable targets preclude comparative class claims. Paired operator contrast independently recovered from saved summary: 14 pairs, gray 0.694259, blur 0.481092, change -0.213166. Mean absolute aligned-density difference 0.380394 (density units, not raw score nonadditivity). Full raw JSON body remains unavailable through file-fetch; do not claim region-level residual analysis executed. Existing V38-B original summary and source SHA list preserved.

## Candidate methodological contribution (hypothesis, not validation)
An instance-matched perturbation diagnostic that separates (a) rank consistency, (b) signed magnitude non-additivity, and (c) ambiguity/coverage, with an optional abstention mechanism. For a registered coarse cell c and its four fine children, residual e_c = delta_coarse(c) - sum_j delta_fine(j). It compares a joint perturbation response against the sum of singleton responses, within an operational target-score function. It is not a new universal attribution metric or a causal interaction decomposition; related Sensitivity-n and infidelity literature already exists. Stability can be high for an uninformative map. The publishable novelty must come from a specific, evidenced detector-oriented finding or validated decision rule, not rebranding known metrics.

## V42-C staged validation design (not authorized or executed)
A. Retrieve exact archived raw map responses and verify identity/area/LOST/ambiguous handling. Recompute per-target magnitude error and sign disagreement with predefined zero handling. Compare gray and blur on same eligible pairs. Add descriptive image-level resampling. No model calls.
B. Verify second frozen checkpoint availability, license, common label set, full input/output representation and independently acquired site/source cohort. Use no protected Test for development; if unavailable, limit claims rather than treating development-exposed Validation as external. Obtain institutional/rights clearance before new human-image analyses.
C. Freeze evaluation on common reference objects and report detector-specific eligibility, common-target coverage, missingness and all failures. Separate pilot/calibration from held-out evaluation at source/site-group level. Compare fixed-grid, D-RISE (official or explicitly adapted output-limited implementation), and budget-matched random/box baselines; prioritize D-MFPP if feasible. D-RISE original similarity uses class probabilities and localization; hosted scalar confidence may require a declared variant. Match mask budget, resolution, fill, target score and evaluator; record generation/evaluation calls separately. Use evaluation masks/fill distinct from the generation mechanism, report deletion and insertion alongside stability, not as causal ground truth. Predefine a bounded mask-budget sweep, not an arbitrary low-budget claim of beating full D-RISE. No paid calls until author-approved ceiling.
D. If a reliability gate is developed, compare to confidence-only and random abstention at matched coverage; primary endpoint held-out perturbation inconsistency or independent response degradation, not worker compliance. Report risk-coverage, all-case coverage, ties/missing values, image/site grouping and paired effect sizes. Avoid validating a gate on the same stability score used to define it. Do not proceed to a full new method if diagnostic evidence suffices.
E. Only after evidence review choose diagnostic or method paper. Keep V41 and Zenodo v1 immutable; version derived rights-cleared additions separately. Final submission remains subject to confirmed journal guide, institutional ethics determination, permissions, AI disclosure and author approval.

## Provisional manuscript language (not yet integrated)
Working title: When Spatial Explanations Disagree: Cross-Resolution and Occlusion-Operator Sensitivity in Black-Box PPE Detection
Gap: Prior detector explanation methods improve spatial attribution and computational efficiency, but agreement of a displayed map with another perturbation configuration does not establish fidelity. We investigate how matched detection responses change under registered spatial aggregation and alternative fills, while explicitly tracking undefined target identities and baseline characteristics.
Contribution: We provide a reproducible diagnostic of conditional cross-grid agreement and operator dependence, complemented by exploratory image-clustered analyses of baseline confidence, relative box area and scene density. We distinguish ranking agreement from magnitude agreement and explicitly avoid causal or worker-compliance claims. Pending validation of a novel solution, no claim of superior reliability or efficiency.

## Provisional editorial score (internal judgment, not acceptance probability)
Original baseline: novelty 10/20; originality 11/20; significance 10/20; methods 10/15; literature/comparator 5/10; reproducibility 4/5; Array fit 4/5; writing 4/5 = 58/100. These are diagnostic judgments from archived materials, not an independent review of the exact submitted PDF. After executed V42-B: novelty 11/20; originality 12/20; significance 11/20; methods 11/15; literature/comparator 6/10; reproducibility 4/5; fit 4/5; writing 4/5 = 63/100. The revised score assesses evidence package only, not an updated full manuscript. Major unresolved comparator, independent validation, rights/ethics, full guide and raw map retrieval. No simulated reviewer endorsement or guaranteed acceptance.
