# Cross-Domain Reliability of YOLO11m for Safety-Critical PPE Monitoring: A Multi-Seed Bidirectional Evaluation

**Author:** Ezzaldeen Nabil Ghaleb Obadi Al-Tayar  
**Affiliation:** Faculty of Engineering and Information Technology, Taiz University, Yemen  
**Corresponding author:** azzaltayyar@gmail.com

## Abstract

Computer-vision systems for personal protective equipment (PPE) monitoring are often evaluated within the dataset used for model development, although deployment requires reliability across acquisition domains. This study evaluates YOLO11m across two harmonized nine-class construction PPE datasets, Y-PPE-h9-v2 and Construction-PPE-h9-v2, using six completed models (three seeds per source domain: 17, 42, and 2026). Each final-epoch `last.pt` checkpoint was evaluated in-domain and on the alternate held-out dataset under a frozen zero-shot protocol. Mean mAP50:95 decreased from 0.291 ± 0.007 to 0.121 ± 0.003 for Y-PPE-trained models (58.4% relative loss) and from 0.252 ± 0.004 to 0.082 ± 0.005 for Construction-PPE-trained models (67.4%). Image-level bootstrap estimates of the in-domain–cross-domain mAP50:95 gaps were 0.169971 (95% percentile interval 0.135033–0.212810) and 0.169680 (0.136881–0.205328), conditional on the fixed checkpoints and observed image sampling. Aggregate gaps remained positive under all six archived similarity-mask sensitivities, although their magnitude varied. Safety-class recall was low, with zero `no_boots` recall in both cross-domain directions at the primary operating point; checkpoint sensitivity changed some in-domain class-level results but not the aggregate transfer gaps. The original annotations underwent author-performed single-curator review, while supplementary structural and semantic audits did not establish full contextual equivalence or source-level independence. No additional architecture, standard-augmentation training control, or controlled training/data intervention was completed. The findings are therefore limited to the evaluated YOLO11m protocol and do not establish operational safety performance.

**Keywords:** personal protective equipment; construction safety; domain shift; cross-domain evaluation; YOLO11m; false negatives.

## 1. Introduction

Automated PPE monitoring is increasingly studied as a means of supporting occupational-safety supervision in construction environments. However, a model that performs well on a held-out subset drawn from the same dataset may still rely on dataset-specific visual regularities that do not transfer to a different construction site or data source.

The deployment problem is therefore not only whether a detector achieves high in-domain accuracy, but whether safety-critical decisions remain reliable under domain shift. This distinction is especially important for non-compliance classes such as workers without helmets, gloves, or protective boots, where false negatives directly undermine the purpose of automated monitoring.

This study focuses on cross-domain reliability rather than architecture competition. Two harmonized nine-class PPE datasets are used in a bidirectional design. YOLO11m is trained independently on each source domain using three random seeds and is then evaluated both in-domain and on the alternate held-out domain. The study additionally separates aggregate detection performance from safety-critical PPE-negative-state reliability and performs a deterministic consensus-failure audit across seeds.

The contributions are:

1. a bidirectional, multi-seed evaluation of six YOLO11m models across two harmonized PPE datasets;
2. quantification of aggregate in-domain and cross-domain mAP50:95 differences under a frozen zero-shot protocol;
3. separation of low in-domain negative-state recall from additional cross-domain recall loss, using fixed-operating-point metrics and three-seed consensus failures;
4. descriptive analysis of class support, object scale, annotation provenance, and potential split/source dependence;
5. checkpoint-policy, image-sampling, and fixed-cohort similarity-mask sensitivity analyses; and
6. an evidence-bounded reliability interpretation that identifies persistent detection failures while explicitly limiting claims about causal mechanisms, source independence, other architectures, and operational safety performance.

### 1.1 Related work and research gap

Computer-vision PPE monitoring has progressed from hard-hat detection toward richer multi-class compliance systems. Fang et al. [19] evaluated non-hardhat-use detection across far-field surveillance data from multiple construction sites, while Wu et al. [20] introduced a hardhat benchmark covering varied on-site conditions. Nath et al. [8] demonstrated real-time hard-hat/vest compliance detection in uncontrolled jobsite imagery; Wang et al. [23] compared multiple YOLO variants on a dedicated real-construction-site PPE dataset; and later work incorporated geometric reasoning and body-part structure for multi-PPE compliance analysis [21,22]. Ferdous and Ahsan [7] and the SH17 dataset study [6] further expanded detector and dataset configurations, while later work examined multi-scale YOLOv10 variants for multi-category PPE non-compliance [5]. Recent systematic reviews identify environmental variability, class imbalance, acquisition conditions, and limited external validation as persistent deployment barriers [1,2].

Two recent YOLOv10 studies suggested by the reviewer are particularly relevant. Wang et al. [30] evaluated safety-helmet detection using surveillance and body-worn camera imagery and compared convolutional and transformer backbones within the YOLOv10 framework; the publisher abstract also reports evaluation against four benchmark datasets. Wang [31] extended the analysis to multiple dataset-defined non-PPE categories, including non-helmet, non-mask, non-vest, non-glove, and non-shoes, using surveillance, body-worn, and public benchmark imagery and comparing transformer-based backbones. These studies broaden the evidence on acquisition viewpoint, architecture, and multi-category non-PPE detection. Their reported metrics should not be compared numerically with the present results because the datasets, class definitions, annotation policies, model protocols, and evaluation settings differ. In particular, a non-shoes category is not assumed to be semantically equivalent to the present dataset-defined `no_boots` class.

Construction-domain shift and domain adaptation are already established research directions. Kim, Seong, and Jung [11] evaluated unsupervised domain-adaptive object detection for construction-site monitoring and reported gains after adapting to target sites. Bharathi et al. [13] applied unsupervised domain adaptation to robot-based construction safety inspection, while Tran et al. [12] combined semisupervised domain adaptation with long-tailed object detection for construction workers and vehicles. More recently, Seong et al. [3] proposed Cross-HNM and evaluated cross-site generalization across 11 sites and five unseen test sites, including corroboration across YOLOv11, Faster R-CNN, and DETR. For PPE specifically, Wang [4] used domain-adaptive Faster R-CNN for non-PPE identification across general-context and construction imagery. These studies demonstrate that both adaptation and generalization across construction domains are active research areas.

The broader machine-learning literature provides a mature basis for interpreting such results. Torralba and Efros [24] demonstrated that dataset bias can materially affect cross-dataset recognition, and Ben-David et al. [27] formalized learning under source/target distribution differences. Domain-adaptation methods subsequently targeted invariant representations or detector alignment [26,28], while robustness work has shown that high benchmark performance does not guarantee transfer under natural distribution change [17,29]. Geirhos et al. [25] described shortcut learning as a general mechanism by which models can exploit benchmark-specific regularities that fail under more challenging conditions. WILDS formalized naturally occurring distribution shifts as a benchmark problem [14]; Ovadia et al. [18] showed that predictive reliability can degrade under dataset shift; and domain-generalization work emphasizes controlled model-selection and evaluation protocols [15,16].

Against this background, the present paper is not framed as the first demonstration of domain shift, nor as a new domain-adaptation or domain-generalization algorithm. Its narrower contribution is a deployment-oriented reliability evaluation for explicit PPE-negative-state classes: under a frozen YOLO11m protocol, can aggregate cross-dataset degradation be distinguished from low in-domain negative-state recall, and do object-level misses persist across three training seeds? The study also reports prespecified strict and conservative split-dependence sensitivities, a supplementary broader similarity-mask analysis, and validation-selected checkpoint sensitivity. It does not establish architecture-independent degradation, source-disjoint generalization, or causal mechanisms.

## 2. Materials and Methods

### 2.1 Study design

The final experiment used a YOLO11m-only, multi-seed, bidirectional cross-domain design. The initial experimental plan included an additional detector architecture; however, incomplete runs were excluded before the final held-out analysis. The reported study therefore includes only the six fully completed YOLO11m runs and does not make architecture-comparison claims.

Two source domains were used:

- Y-PPE-h9-v2;
- Construction-PPE-h9-v2.

Three independent seeds were completed for each source domain: 17, 42, and 2026. Each model was evaluated on the held-out test set of its own source domain and the held-out test set of the alternate domain, producing 12 evaluation cells. Here, zero-shot cross-domain evaluation means that a source-domain model is evaluated on the alternate target domain without any target-domain training, fine-tuning, adaptation, checkpoint reselection, or threshold tuning.

The sequence of harmonization, training, bidirectional evaluation, and post-evaluation diagnostics is summarized in Fig. 1.

**Figure 1.** Experimental workflow for the bidirectional cross-dataset reliability study. The two datasets were harmonized and filtered using annotation-only rules before the six YOLO11m runs. Each final-epoch checkpoint was evaluated in-domain and on the alternate dataset. Post-training diagnostic and sensitivity analyses did not alter the primary checkpoints, labels, or split membership.

### 2.2 Dataset sources, provenance, and harmonized class space

The first source corpus was the localized Y-PPE dataset developed for PPE monitoring in Yemeni development-project environments. The original corpus contains 2,327 annotated images, 16,520 annotated instances, and 17 classes. The thesis documentation describes the primary images as routine field documentation obtained through formal coordination with the Social Fund for Development and partner civil-society organizations, supplemented by a limited number of vetted open-access images for rare/contextual categories. The public Roboflow Universe project currently declares the dataset under CC BY 4.0 [9]. This public license declaration is reported as source-platform metadata; the available study documentation does not provide a separate institutional approval identifier specifically for public redistribution of the primary field images.

The second source was Construction-PPE v1.0.0 from Ultralytics, which contains 1,416 images and 11 source classes and is released under AGPL-3.0 [10].

Because the source ontologies are not identical, the benchmark used a prespecified semantic harmonization procedure before model training. The final shared class order was:

1. person;
2. helmet;
3. gloves;
4. vest;
5. boots;
6. goggles;
7. no_helmet;
8. no_gloves;
9. no_boots.

The mapping retained only classes with sufficiently aligned object/state meaning and localization targets. Y-PPE `No Safety Vest` was excluded because Construction-PPE has no direct `no_vest` class. Construction-PPE `no_goggle` and `none` were excluded because no strict Y-PPE semantic counterparts were established. The three negative-state classes are treated as dataset-defined visual categories; their labels do not independently establish that a worker was violating a site-specific occupational rule.

The retained nine-class mapping and excluded source categories are summarized in Fig. 2.

The primary researcher reports that all images underwent human visual review during dataset preparation, before and after training, and throughout annotation and bounding-box correction. This is an author-attested single-curator review, not an independent two-rater study; inter-rater agreement was not measured. A historical pre-training semantic review documented 108 visual panels (six examples per class per dataset, drawn from training and validation images). Its recorded judgments supported comparable object/state definitions and localization-region types for `no_helmet`, `no_gloves`, and `no_boots`, while contextual equivalence was rated partial. This evidence supports a shared visual ontology but does not establish full contextual equivalence or validate the labels as occupational violations.

A two-step deterministic harmonization and filtering procedure was frozen before model training. The initial ontology mapping preserved every cleaned source image in its original split, mapped only the nine shared classes, dropped nonshared annotation rows, and converted retained Y-PPE polygon annotations to enclosing axis-aligned bounding boxes. This keep-all transformation produced 1,595/459/234 Y-PPE train/validation/test images and 1,077/134/141 Construction-PPE images.

A subsequent conservative filtering step addressed the risk that dropping a nonshared annotation could create false background for a retained class. Critical source relationships were prespecified as Y-PPE `Child`→`Persons`, `No Safety Attire`→`Persons`, and `Soft Hat`→`Hard Hat` or `No Hard Hat`; and Construction-PPE `none`→`Person`. For each critical excluded box E and candidate retained box R, a structural match was accepted if either `IoU(E,R) >= 0.50` or at least 80% of the excluded-box area was contained inside R. A `critical_unmatched` flag was assigned when no candidate satisfied either criterion.

The final image-membership rule excluded an image if it would become empty after nine-class harmonization or if it contained at least one critical unmatched source annotation. If an image contained both shared and nonshared annotations, it was otherwise retained. The same annotation-only rule was applied to train, validation, and test. No model prediction, loss, confidence score, or test metric contributed to membership decisions. However, the author-performed review and later revision-stage supplementary semantic/source-integrity audits did include selected held-out image pixels. These post-training checks did not change the frozen labels, split membership, model selection, or evaluation metrics. Accordingly, the test sets should not be described as fully blind or untouched.

**Table 1. Prespecified image filtering after ontology harmonization.**

| Dataset | Split | Pre-filter images | Excluded | Final images |
|---|---|---:|---:|---:|
| Y-PPE | train | 1,595 | 359 | 1,236 |
| Y-PPE | validation | 459 | 103 | 356 |
| Y-PPE | test | 234 | 48 | 186 |
| Construction-PPE | train | 1,077 | 31 | 1,046 |
| Construction-PPE | validation | 134 | 2 | 132 |
| Construction-PPE | test | 141 | 3 | 138 |

The executed filtering removed 510 of 2,288 Y-PPE images (22.29%) and 36 of 1,352 Construction-PPE images (2.66%), a difference of 19.63 percentage points. It also changed negative-state class support. Relative reductions from the initial ontology-mapping step to final v2 were 43.0%, 34.8%, and 26.0% for no_boots, no_helmet, and no_gloves, respectively, in Y-PPE, compared with 19.1%, 10.9%, and 9.2% in Construction-PPE. These figures describe the effect of whole-image filtering on the retained cohorts; they are not model-performance effects and do not establish a causal contribution to the observed cross-domain gaps.

**Figure 2.** Semantic mapping from the Y-PPE and Construction-PPE source ontologies to the nine-class benchmark. Shared classes were retained only where object/state meaning and localization targets were sufficiently aligned. Nonshared categories were excluded rather than force-mapped. The negative-state classes represent dataset-defined visual categories, not independently validated occupational violations.

The final Y-PPE-h9-v2 derivative contains 9,471 retained shared-class instances and Construction-PPE-h9-v2 contains 9,514. Their frozen manifest fingerprints were `82c08766d5c5e50e93d41d21c4751fd686a3932ea6a8cb24ffd2838d9e30fba8` and `59469299ba67355dbcb0e725851f73d244a7ad6e93522d44601be3c8323d3c14`, respectively. Because the membership rule uses source annotations, the final benchmark should be interpreted as the prespecified **structurally harmonizable subset** of each cleaned source dataset rather than the full source population. Aggregate exclusion counts, filtering summaries, and before/after class-support data remain available in the project repository. The original row-level exclusion manifests were contained in historical workflow artifact 10612876023, which has expired and is no longer retrievable. A recovery attempt on 13 December 2026 did not generate replacement manifests because the current upstream Construction-PPE release asset no longer matches the byte-identical source archive used by the frozen pipeline. No substitute source archive was accepted or used. Accordingly, row-level exclusion manifests are not currently available and are not claimed as recovered. Exact reconstruction requires recovery of the original Construction-PPE source archive with SHA-256 `bef8dcb599aa4e9d9f5e602cb6fa7143d3c84d7f6a0ff40463d7f2a4c2632ccc`.

### 2.3 Model training and reproducibility controls

Only six completed YOLO11m runs were eligible:

- Y_YOLO_s17;
- Y_YOLO_s42;
- Y_YOLO_s2026;
- C_YOLO_s17;
- C_YOLO_s42;
- C_YOLO_s2026.

All six runs followed the same fixed training protocol. Models were initialized from `yolo11m.pt` and trained for exactly 100 epochs at 640 × 640 resolution. The random seeds were 17, 42, and 2026 for each source domain. Physical batch size was 8, worker count was 2, CUDA automatic mixed precision was enabled, online stochastic augmentation was disabled for the primary controlled comparison, and early stopping was disabled. Training was executed on an NVIDIA Tesla T4 under Python 3.13.15, PyTorch 2.11.0+cu128, CUDA runtime 12.8, and Ultralytics 8.4.156.

The optimizer policy used Ultralytics `optimizer=auto` and recorded the resolved framework-native recipe in the training logs. Representative logs from both source domains resolved to AdamW with learning rate 0.000769, momentum 0.9, and weight decay 0.0005 for decayed weight groups. The saved logs for all six runs show the same AdamW resolution. The Y-PPE seed-2026 run resumed from its own `last.pt` checkpoint at epoch 73 after interruption and continued from epoch 74 through epoch 100; its final `results.csv` contains 100 epoch rows. This was a continuation of the same seed-2026 run, not an additional run or seed.

The primary analysis used the final-epoch `last.pt` checkpoint for every run, defining a common terminal checkpoint after the fixed 100-epoch schedule. The validation-selected `best.pt` checkpoint was retained and evaluated separately as a checkpoint-policy sensitivity analysis. These policies answer different questions; the use of `last.pt` does not imply that it is universally optimal or superior. No model was retrained, fine-tuned, adapted, or reselected after held-out evaluation began.

The primary detection-training recipe set all active stochastic detection-augmentation probabilities to zero and supplied an empty custom `augmentations` list; the exact settings and the pinned Ultralytics transform semantics are documented in Supplementary §S3. The saved `augment: false` field is the test-time augmentation setting, not the switch that disables training transforms. No separate standard-augmentation control run was completed during the revision; robustness to a conventional stochastic-augmentation recipe is therefore not established. The study includes one completed detector architecture only; no architecture-independent claim is made.

### 2.4 Frozen held-out evaluation protocol

The held-out evaluation protocol was frozen before the primary test-set evaluation. Evaluation used:

- input resolution: 640;
- no test-time augmentation;
- AP confidence floor: 0.001;
- prediction NMS IoU: 0.70;
- primary AP metrics: mAP50:95, mAP50, and mAP75.

For fixed operating-point reliability analysis:

- confidence threshold: 0.25;
- class-matched detection IoU: 0.50;
- prediction NMS IoU: 0.70.

No threshold was selected or changed after inspecting the test results.

### 2.5 Evaluation outcomes

Average precision and fixed operating-point metrics were treated as complementary. AP-based metrics summarize confidence-ranked detection performance across thresholds, whereas the frozen confidence threshold of 0.25 defines the primary operating point for TP, FP, FN, precision, recall, and F1.

For every evaluation cell, the analysis extracted:

- mAP50:95;
- mAP50;
- mAP75;
- per-class AP50:95;
- fixed-threshold class-level TP, FP, FN, precision, recall, and F1;
- PPE-negative-state-focused false negatives for `no_helmet`, `no_gloves`, and `no_boots`.

For the three negative-state classes, micro recall was calculated as TP/(TP+FN), micro false-negative rate (FNR) as FN/(TP+FN), pooled precision as TP/(TP+FP), and pooled F1 as 2TP/(2TP+FP+FN). Macro recall and macro FNR are unweighted means across the three classes. Precision is undefined when no positive predictions are produced. False positives per image (FPPI) was calculated as FP/(3N_test), where N_test is the number of test images and the factor of three accounts for the three fixed seed models. FPPI is an annotation-relative unmatched-detection count, not an operational alert rate. Seed–object and seed–image opportunities are repeated evaluations by fixed models, not independent workers, images, or sites.

Results across the three seeds were summarized using mean and sample standard deviation.

### 2.6 Domain-generalization gap

For a metric in which higher values are better, the domain-generalization gap was defined as:

`G = M_in - M_cross`

where `M_in` is in-domain performance and `M_cross` is cross-domain performance for the same source training domain and seed. Positive values therefore indicate degradation under domain shift.

Relative mAP50:95 degradation was computed as:

`D_rel (%) = 100 × (M_in - M_cross) / M_in`

### 2.7 Dataset diagnostic and structural audit

A post-training diagnostic audit was performed without model retraining or threshold modification. For each dataset and split, the audit quantified:

- class-instance frequencies;
- maximum-to-minimum nonzero class imbalance ratio;
- safety-class support;
- normalized bounding-box area;
- object-size strata;
- stored image resolution and aspect ratio.

For descriptive scale analysis, normalized box area was grouped into study-specific strata: small (<0.01), medium (0.01–<0.10), or large (≥0.10). These bins are descriptive categories defined for this study and are not the standard COCO object-size categories.

A structural annotation audit covered 1,778 Y-PPE images (9,471 retained objects) and 1,316 Construction-PPE images (9,514 retained objects). It checked label-row validity, exact duplicate annotation rows, same-class overlap, opposite-state overlap, and image/label integrity. No exact duplicate annotation rows or opposite-state pairs meeting the prespecified IoU ≥ 0.50 criterion were found. One byte-identical pair of Y-PPE training images had different boots-box geometry, with matched box IoUs of 0.857 and 0.711. This isolated inconsistency was retained; neither image nor annotation was changed. Structural checks do not establish semantic completeness or source independence.

The supplementary revision-stage review packet comprised 486 unique images. A separate image-level completeness screen covered all 180 planned images (180/180); the 14 previously pending completeness screens yielded one possible negative omission, 11 with no clear negative omission, and two uncertain observations. The structured target-membership review assessed 325/416 selected image–class memberships: 213 were recorded as visually compatible, 56 as uncertain, and 56 as possible localization discrepancies; 91 memberships were not assessed in that specific table. ChatGPT (OpenAI) assisted only with selecting, sorting, and grouping image-review materials; the author personally performed the visual inspection and made all judgments about image content and annotation adequacy. The exact ChatGPT model/version used during the historical image-review sessions was not retained. These are exploratory screening observations, not confirmed annotation errors, independent second-rater judgments, or a dataset-wide prevalence estimate. The audit also recorded 31 candidate image–class label-absence cases across 25 images.

### 2.8 Deterministic consensus false-negative audit

An object-level consensus false negative was defined as a ground-truth PPE-negative-state object missed by all three fixed seed models trained on the same source domain. Examples were selected deterministically rather than by visual cherry-picking. The audit retained the primary confidence, IoU, image-resolution, and final-epoch checkpoint settings and was not used for model selection, threshold tuning, or changes to the frozen results.

A separate image-level endpoint was defined as a class-positive image in which every ground-truth object of that class was missed by all three models. This complete-image consensus-failure endpoint is distinct from the object-level consensus false-negative fraction.

### 2.9 Statistical position and uncertainty estimation

The study uses three independent training seeds per source domain. Mean ± SD and paired seed-level generalization gaps are descriptive summaries of training stochasticity; the seeds are not independent construction sites and their SD should not be interpreted as population uncertainty across deployment environments. The study does not claim causal identification of the mechanism behind domain shift.

For cross-domain negative-state recall and object-level consensus false-negative rates, a post-evaluation image-cluster percentile bootstrap used 10,000 replicates and deterministic seed 20261009. Images were resampled within each transfer direction and safety class, and the same sampled-image multiplicities were applied to all objects in an image. Intervals are conditional on the fixed trained models and observed test-image sampling. When all observed objects were missed, the bootstrap distribution can be degenerate; such a boundary interval is not informative about unseen outcomes and is not interpreted as certainty.

For mAP50:95, a separate image-level bootstrap used 2,000 replicates (seed 20261009). Within each test domain, image draws were conditioned on retaining all nine classes and paired across the three fixed seed models; draws were independent between test domains. These intervals are conditional on the six fitted checkpoints and observed image sampling, not site-level or training-seed-population uncertainty.

For the complete-image consensus-failure endpoint, let m denote the number of class-positive images and d the number of ground-truth objects detected by at least one of the three models. Where the allocation of detected objects to individual images was unavailable, the number q of images with complete consensus failure was partially identified by max(0,m−d) ≤ q ≤ m−I(d>0). We report the feasible q/m range and the envelope of two-sided pointwise 95% Clopper–Pearson intervals over feasible q. These intervals assume independent, exchangeable class-positive images conditional on the fixed models; they do not account for scene/site dependence and are not intervals for the object-level FNR.

### 2.10 Train–test dependence and source-similarity audit

The frozen image-level splits were examined for exact duplication, transformed near-duplication, and potential scene/source dependence. Exact byte-level and decoded-pixel hashes were checked. Candidate visual relationships were screened using perceptual hashes, ORB feature matching with RANSAC homography, and SSIM. Visual similarity was treated as a candidate relationship, not as proof of shared source identity or leakage.

An earlier conservative review identified four Y-PPE test images as transformed near-duplicate derivatives of training images, two additional Y-PPE test images as related-scene cases, and 23 Construction-PPE test images as high-confidence train-related scenes. No exact byte-level cross-split duplicate was found; the single byte-identical image pair in the broader audit was confined to Y-PPE training. Evaluation-only strict and conservative subsets were defined; the six trained checkpoints and evaluation settings remained unchanged. The earlier exact-hash and explicit source-prefix checks remain valid within their original scope and should not be conflated with this broader scene-similarity analysis.

A subsequent full-dataset screen covered all 3,094 images. At the conservative DCT pHash threshold, it identified 27 within-domain multi-split similarity components containing 83 images and nine cross-domain candidate components containing 32 images. ChatGPT (OpenAI) assisted only with selecting, sorting, and grouping the broader contact-sheet review materials; the author personally performed the visual inspection and all judgments. The exact historical ChatGPT model/version was not retained. This was not an independent second-human review. Original source-video, subject, site, and session identifiers were unavailable. One byte-identical image pair occurred within Y-PPE training and had differing boots annotations. The broader similarity candidates therefore indicate unresolved potential scene/source dependence, not confirmed leakage or authenticated source families.

A six-mask archived AP sensitivity analysis used saved per-image prediction matches from the six fixed checkpoints. Because raw box coordinates were not available in those archives, this analysis re-scored saved AP-match records rather than rematching detections. The masks were post hoc fixed-cohort sensitivity analyses; no images were removed from the primary cohort, no labels or split assignments were changed, and no model was retrained.

## 3. Results

### 3.1 Cross-domain degradation

Y-PPE-trained models achieved an in-domain mAP50:95 of 0.291 ± 0.007 and a cross-domain mAP50:95 of 0.121 ± 0.003 on Construction-PPE. The absolute gap was approximately 0.170, corresponding to a 58.4% relative degradation.

Construction-PPE-trained models achieved an in-domain mAP50:95 of 0.252 ± 0.004 and a cross-domain mAP50:95 of 0.082 ± 0.005 on Y-PPE. The absolute gap was again approximately 0.170, with a 67.4% relative degradation.

The degradation was reproduced across all three seeds. Y-PPE-trained mAP50:95 gaps were 0.173, 0.178, and 0.159 for seeds 17, 42, and 2026. Construction-PPE-trained gaps were 0.172, 0.166, and 0.171, respectively.

The separate image-level bootstrap estimated mean in-domain minus cross-domain mAP50:95 gaps of 0.169971 (95% percentile interval 0.135033–0.212810) for Y-PPE-trained models and 0.169680 (0.136881–0.205328) for Construction-PPE-trained models. These intervals are conditional on the six fixed checkpoints and class-presence-conditioned image resampling; they do not represent uncertainty across sites or training-seed populations.

The aggregate in-domain and cross-domain mAP50:95 means are compared in Fig. 3; the paired seed-level gaps are shown in Fig. 4.

**Table 2. Primary in-domain and cross-domain performance (mean ± SD across three seeds).**

| Training domain | Test condition | mAP50:95 | mAP50 | mAP75 | Precision | Recall | F1 |
|---|---|---:|---:|---:|---:|---:|---:|
| Y-PPE | In-domain | 0.291 ± 0.007 | 0.551 ± 0.018 | 0.275 ± 0.009 | 0.881 | 0.516 | 0.651 |
| Y-PPE | Construction-PPE | 0.121 ± 0.003 | 0.293 ± 0.017 | 0.079 ± 0.001 | 0.711 | 0.382 | 0.497 |
| Construction-PPE | In-domain | 0.252 ± 0.004 | 0.467 ± 0.002 | 0.241 ± 0.010 | 0.921 | 0.580 | 0.712 |
| Construction-PPE | Y-PPE | 0.082 ± 0.005 | 0.187 ± 0.011 | 0.057 ± 0.004 | 0.766 | 0.209 | 0.328 |

**Figure 3.** In-domain and cross-domain mAP50:95 for Y-PPE-trained and Construction-PPE-trained YOLO11m models. Bars show the mean across seeds 17, 42, and 2026; error bars show sample standard deviation.

**Figure 4.** Seed-level mAP50:95 domain-generalization gaps, defined as in-domain minus cross-domain performance for the same source-domain seed. Each point represents one of the three fixed seed realizations.

### 3.2 Fixed operating-point reliability

Y-PPE-trained models decreased from mean precision/recall/F1 of 0.881/0.516/0.651 in-domain to 0.711/0.382/0.497 on Construction-PPE.

Construction-PPE-trained models decreased from 0.921/0.580/0.712 in-domain to 0.766/0.209/0.328 on Y-PPE. The particularly large recall loss in this direction indicates that cross-domain degradation manifested strongly as missed detections.

### 3.3 Safety-critical PPE-negative-state classes: in-domain performance versus transfer loss

For Y-PPE-trained models, the three negative-state classes had non-zero in-domain recall but lower recall on Construction-PPE. Mean recall decreased from 0.310 to 0.117 for `no_helmet`, from 0.303 to 0.039 for `no_gloves`, and from 0.367 to 0.000 for `no_boots`. These are observed operating-point transfer losses; they do not by themselves identify the learned representation or the cause of the errors.

The reverse direction differs. Construction-PPE-trained models already had near-floor in-domain recall: 0.027 for `no_helmet`, 0.020 for `no_gloves`, and 0.000 for `no_boots`. Cross-domain recall on Y-PPE was 0.024, 0.015, and 0.000, respectively. The small additional recall differences for `no_helmet` and `no_gloves` under the primary final-epoch policy mean that these results cannot be interpreted primarily as transfer loss; low in-domain operating-point performance is already present.

**Table 3. PPE-negative-state recall at the frozen operating point (mean ± SD across three seeds).**

| Train/Test condition | no_helmet | no_gloves | no_boots |
|---|---:|---:|---:|
| Y-PPE → Y-PPE | 0.310 ± 0.109 | 0.303 ± 0.029 | 0.367 ± 0.033 |
| Y-PPE → Construction-PPE | 0.117 ± 0.031 | 0.039 ± 0.034 | 0.000 ± 0.000 |
| Construction-PPE → Construction-PPE | 0.027 ± 0.000 | 0.020 ± 0.000 | 0.000 ± 0.000 |
| Construction-PPE → Y-PPE | 0.024 ± 0.041 | 0.015 ± 0.007 | 0.000 ± 0.000 |

**Table 4. Separation of in-domain operating-point performance from additional transfer loss.**

| Source training domain | Class | In-domain recall | Cross-domain recall | Additional transfer loss |
|---|---|---:|---:|---:|
| Y-PPE | no_helmet | 0.310 | 0.117 | 0.193 |
| Y-PPE | no_gloves | 0.303 | 0.039 | 0.264 |
| Y-PPE | no_boots | 0.367 | 0.000 | 0.367 |
| Construction-PPE | no_helmet | 0.027 | 0.024 | 0.003 |
| Construction-PPE | no_gloves | 0.020 | 0.015 | 0.005 |
| Construction-PPE | no_boots | 0.000 | 0.000 | 0.000 |

The class-specific recall profile across the four train/test conditions is visualized in Fig. 5.

**Figure 5.** Mean recall for the dataset-defined PPE-negative-state classes no_helmet, no_gloves, and no_boots at the frozen confidence threshold. The in-domain Construction-PPE row is included to distinguish low baseline operating-point recall from additional transfer loss.

### 3.4 Consensus failure across seeds

The deterministic consensus audit showed that many cross-domain PPE-negative-state objects were missed by all three seed realizations of the same architecture and training protocol. This quantifies persistence across the three fixed training realizations; it is not independent replication across architectures, sites, or source populations.

For Y-PPE → Construction-PPE, object-level consensus false-negative rates were:

- `no_helmet`: 31/37 = 83.8%;
- `no_gloves`: 47/51 = 92.2%;
- `no_boots`: 15/15 = 100%.

For Construction-PPE → Y-PPE:

- `no_helmet`: 13/14 = 92.9%;
- `no_gloves`: 85/88 = 96.6%;
- `no_boots`: 30/30 = 100%.

At the primary operating point, `no_boots` had a 100% object-level three-seed consensus false-negative fraction in both transfer directions. In Y-PPE → Construction-PPE this accompanies a recall decrease from 0.367 to 0.000; in Construction-PPE → Y-PPE, `no_boots` was already undetected in-domain.

Image-cluster bootstrap intervals for the non-boundary class outcomes are shown in Table 6. For `no_boots`, all sampled objects were missed, producing degenerate bootstrap distributions; the resulting 0.000–0.000 recall and 1.000–1.000 consensus-FN intervals are not informative about unseen outcomes and are therefore marked as not estimable in Table 6. A distinct image-level complete-failure endpoint with exact interval envelopes is reported separately.

**Table 5. Three-seed consensus false negatives for PPE-negative-state classes.**

| Transfer direction | Class | GT objects | Missed by all three seeds | Consensus FN rate |
|---|---|---:|---:|---:|
| Y-PPE → Construction-PPE | no_helmet | 37 | 31 | 83.8% |
| Y-PPE → Construction-PPE | no_gloves | 51 | 47 | 92.2% |
| Y-PPE → Construction-PPE | no_boots | 15 | 15 | 100.0% |
| Construction-PPE → Y-PPE | no_helmet | 14 | 13 | 92.9% |
| Construction-PPE → Y-PPE | no_gloves | 88 | 85 | 96.6% |
| Construction-PPE → Y-PPE | no_boots | 30 | 30 | 100.0% |

The class-wise three-seed consensus false-negative fractions are visualized in Fig. 6.

**Figure 6.** Cross-domain object-level consensus false-negative fractions for no_helmet, no_gloves, and no_boots. Consensus denotes a ground-truth object missed by all three seed models trained on the same source domain; it indicates persistence across these fixed training realizations, not independent replication across architectures or sites.

**Table 6. Image-cluster bootstrap uncertainty for cross-domain safety outcomes.**

| Transfer direction | Class | Mean recall (95% CI) | Consensus FN rate (95% CI) |
|---|---|---:|---:|
| Y-PPE → Construction-PPE | no_helmet | 0.117 (0.036–0.226) | 0.838 (0.694–0.947) |
| Y-PPE → Construction-PPE | no_gloves | 0.039 (0.007–0.085) | 0.922 (0.848–0.980) |
| Y-PPE → Construction-PPE | no_boots | 0.000 (—) | 1.000 (—) |
| Construction-PPE → Y-PPE | no_helmet | 0.024 (0.000–0.083) | 0.929 (0.750–1.000) |
| Construction-PPE → Y-PPE | no_gloves | 0.015 (0.000–0.034) | 0.966 (0.925–1.000) |
| Construction-PPE → Y-PPE | no_boots | 0.000 (—) | 1.000 (—) |

Note: the em dash indicates a degenerate bootstrap distribution that does not provide an informative interval for unseen outcomes. Table 10 reports a different image-level estimand with exact interval envelopes.

### 3.5 Dataset-side diagnostics

Both frozen derivatives were stored as 640×640 square images, so stored resolution and aspect ratio did not differ across domains.

The training-set maximum-to-minimum nonzero class-frequency ratio was 11.49 in Y-PPE and 21.76 in Construction-PPE, indicating greater class imbalance in the latter.

Safety-class support also differed. Y-PPE contained 113 `no_helmet`, 677 `no_gloves`, and 226 `no_boots` training instances. Construction-PPE contained 352, 403, and 74, respectively.

The strongest object-scale mismatch occurred for `no_boots`. Y-PPE training contained approximately 30.5% small, 21.2% medium, and 48.2% large `no_boots` instances. Construction-PPE contained approximately 77.0% small and 23.0% medium `no_boots` instances and no large instances. However, object size alone cannot account for all observed failures: Construction-PPE-trained models missed all 30 Y-PPE test `no_boots` objects, including 6 small, 10 medium, and 14 large objects.

The structural audit covered 3,094 frozen images in total. It found no exact duplicate annotation rows or opposite-state overlaps meeting IoU ≥ 0.50, but it identified one byte-identical pair within Y-PPE training with different boots-box geometry (matched IoUs 0.857 and 0.711). The separate image-level completeness screen covered all 180 planned images (180/180); the 14 previously pending screens yielded one possible negative omission, 11 with no clear negative omission, and two uncertain observations. The supplementary target-membership review, based on author-led visual inspection with ChatGPT assistance limited to selecting, sorting, and grouping review images, assessed 325/416 selected image–class memberships (213 compatible, 56 uncertain, 56 possible localization discrepancies); 91 memberships were not assessed in that supplementary table. The 31 candidate label-absence records across 25 images were textually absent from the original label files, but are not confirmed missing annotations. These observations do not provide a dataset-wide annotation-error rate or establish causal effects on detector performance.

### 3.6 Dependence and similarity-mask sensitivity analysis

The earlier conservative split-dependence review identified four Y-PPE test images as transformed near-duplicate derivatives of training images, two additional Y-PPE test images as related-scene cases, and 23 Construction-PPE test images as high-confidence train-related scenes. These categories were not treated as interchangeable: related-scene similarity is not by itself proof of shared source identity or leakage.

Under the strict sensitivity scenario, which removed only the four confirmed Y-PPE near-duplicate test derivatives, the Y-PPE-trained in-domain mAP50:95 changed from 0.291 to 0.287, while Y-PPE → Construction-PPE remained 0.121. The resulting gap was 0.166 (57.8% relative). Construction-PPE-trained in-domain mAP50:95 remained 0.252 and cross-domain Y-PPE performance was 0.083, giving a gap of 0.169 (67.2% relative).

Under the conservative train-scene exclusion, Y-PPE-trained in-domain mAP50:95 was 0.289 and cross-domain Construction-PPE performance was 0.108, yielding a gap of 0.181 (62.6% relative). Construction-PPE-trained in-domain performance decreased to 0.224 after removing train-related Construction-PPE test scenes, while cross-domain Y-PPE performance was 0.084, yielding a gap of 0.140 (62.6% relative).

A subsequent broader similarity screen of all 3,094 images identified 27 within-domain multi-split candidate components (83 images) and nine cross-domain candidate components (32 images). Source-video, subject, site, and session identifiers were unavailable, and the candidate groups have not been independently authenticated. The earlier exact-hash/source-prefix PASS remains valid within its narrower scope; the broader screen does not automatically establish leakage or invalidate that earlier result. It does, however, mean that source/scene-level independence cannot be certified.

A separate six-mask archived AP sensitivity analysis retained a positive mean in-domain–cross-domain mAP50:95 gap in both directions under every examined mask. The full-cohort gaps were 0.169971 for Y-PPE training and 0.169680 for Construction-PPE training; under the union mask they were 0.188396 and 0.119477, respectively. Thus, the direction of the aggregate gap persisted, but its magnitude was sensitive to the candidate mask. These post hoc archived-match scores are not the primary fixed-operating-point evaluation box rematching, source-disjoint test scores, or evidence that the candidate similarities caused the observed performance changes.

For the union of 60 candidate test images, deterministic finite-cohort allocation bounds based on the frozen primary counts gave pooled negative-state FNR ranges of 0.936667–0.966667 for Y-PPE → Construction-PPE and 0.986877–0.997375 for Construction-PPE → Y-PPE. These are not confidence intervals or measured subset scores; they show only that removing the flagged candidate images from the fixed cohort cannot, by itself, eliminate the observed miss burden. No physical images were removed from the primary evaluation, and no retraining or split reassignment was performed.

### 3.7 Validation-selected checkpoint sensitivity

A separate sensitivity analysis evaluated the validation-selected `best.pt` checkpoint from each of the six completed training runs under the unchanged held-out evaluation settings. No retraining, target-domain adaptation, threshold tuning, or test-informed checkpoint selection was performed.

For Y-PPE-trained models, mean in-domain mAP50:95 increased from 0.291 ± 0.007 with `last.pt` to 0.312 ± 0.006 with `best.pt`, while cross-domain Construction-PPE performance changed only from 0.121 ± 0.003 to 0.122 ± 0.002. The resulting `best.pt` domain gap was 0.191, corresponding to an approximately 61.0% relative reduction from in-domain performance. The seed-level `best.pt` gaps were 0.187, 0.197, and 0.188 for seeds 17, 42, and 2026, respectively.

For Construction-PPE-trained models, mean in-domain mAP50:95 increased from 0.252 ± 0.004 to 0.269 ± 0.002 and cross-domain Y-PPE performance increased from 0.082 ± 0.005 to 0.099 ± 0.005. The resulting `best.pt` gap was 0.170, or approximately 63.3% relative. Seed-level gaps remained positive at 0.167, 0.167, and 0.177.

The class-level interpretation was more checkpoint-sensitive than the aggregate result. For Y-PPE-trained models, `best.pt` retained negative-state transfer losses: `no_helmet` 0.262 → 0.117, `no_gloves` 0.458 → 0.046, and `no_boots` 0.433 → 0.000. For Construction-PPE-trained models, `best.pt` increased in-domain `no_helmet` and `no_gloves` recall to 0.198 and 0.092, while cross-domain recall on Y-PPE was 0.000 and 0.011; `no_boots` remained 0.000 in both domains. Thus, the aggregate gap persisted under both checkpoint policies, whereas the in-domain versus transfer decomposition for some classes depended on checkpoint policy.

**Table 7. Validation-selected `best.pt` sensitivity summary (mean ± SD across three seeds).**

| Training domain | Test domain | mAP50:95 | Fixed-point recall | Fixed-point F1 | no_helmet recall | no_gloves recall | no_boots recall |
|---|---|---:|---:|---:|---:|---:|---:|
| Y-PPE | Y-PPE | 0.312 ± 0.006 | 0.596 ± 0.030 | 0.682 ± 0.010 | 0.262 ± 0.149 | 0.458 ± 0.046 | 0.433 ± 0.067 |
| Y-PPE | Construction-PPE | 0.122 ± 0.002 | 0.419 ± 0.018 | 0.507 ± 0.010 | 0.117 ± 0.041 | 0.046 ± 0.011 | 0.000 ± 0.000 |
| Construction-PPE | Construction-PPE | 0.269 ± 0.002 | 0.694 ± 0.021 | 0.708 ± 0.010 | 0.198 ± 0.113 | 0.092 ± 0.060 | 0.000 ± 0.000 |
| Construction-PPE | Y-PPE | 0.099 ± 0.005 | 0.344 ± 0.013 | 0.384 ± 0.014 | 0.000 ± 0.000 | 0.011 ± 0.000 | 0.000 ± 0.000 |

### 3.8 Additional fixed-point and diagnostic reliability measures

The primary fixed-operating-point counts were further summarized across the three negative-state classes. The pooled metrics show that cross-domain micro recall was 0.0615 for Y-PPE → Construction-PPE and 0.0126 for Construction-PPE → Y-PPE. Both cross-domain directions had zero worst-class recall because `no_boots` recall was zero. The C→Y pooled precision of 1.000 is based on only five true positives and 391 false negatives and should not be interpreted as reliable detection. FPPI is the number of unmatched object predictions per image per fixed model relative to the annotation reference; it is not an operational alarm rate.

**Table 8. Class-specific safety metrics at the primary fixed operating point.**

| Train → Test | Class | TP | FP | FN | Recall | FNR | Precision | F1 | FPPI |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Y → Y | no_helmet | 13 | 5 | 29 | 0.30952 | 0.69048 | 0.72222 | 0.43333 | 0.00896 |
| Y → Y | no_gloves | 80 | 29 | 184 | 0.30303 | 0.69697 | 0.73394 | 0.42895 | 0.05197 |
| Y → Y | no_boots | 33 | 7 | 57 | 0.36667 | 0.63333 | 0.82500 | 0.50769 | 0.01254 |
| C → C | no_helmet | 3 | 10 | 108 | 0.02703 | 0.97297 | 0.23077 | 0.04839 | 0.02415 |
| C → C | no_gloves | 3 | 4 | 150 | 0.01961 | 0.98039 | 0.42857 | 0.03750 | 0.00966 |
| C → C | no_boots | 0 | 1 | 45 | 0.00000 | 1.00000 | 0.00000 | 0.00000 | 0.00242 |
| Y → C | no_helmet | 13 | 39 | 98 | 0.11712 | 0.88288 | 0.25000 | 0.15951 | 0.09420 |
| Y → C | no_gloves | 6 | 99 | 147 | 0.03922 | 0.96078 | 0.05714 | 0.04651 | 0.23913 |
| Y → C | no_boots | 0 | 18 | 45 | 0.00000 | 1.00000 | 0.00000 | 0.00000 | 0.04348 |
| C → Y | no_helmet | 1 | 0 | 41 | 0.02381 | 0.97619 | 1.00000 | 0.04651 | 0.00000 |
| C → Y | no_gloves | 4 | 0 | 260 | 0.01515 | 0.98485 | 1.00000 | 0.02985 | 0.00000 |
| C → Y | no_boots | 0 | 0 | 90 | 0.00000 | 1.00000 | — | 0.00000 | 0.00000 |

Note: precision is undefined (—) when no positive predictions are produced.

**Table 9. Pooled negative-state reliability at the primary fixed operating point.**

| Train → Test | Micro recall | Micro FNR | Macro recall | Macro FNR | Precision | F1 | FPPI |
|---|---:|---:|---:|---:|---:|---:|---:|
| Y → Y | 0.31818 | 0.68182 | 0.32641 | 0.67359 | 0.75449 | 0.44760 | 0.07348 |
| C → C | 0.01942 | 0.98058 | 0.01554 | 0.98446 | 0.28571 | 0.03636 | 0.03623 |
| Y → C | 0.06149 | 0.93851 | 0.05211 | 0.94789 | 0.10857 | 0.07851 | 0.37681 |
| C → Y | 0.01263 | 0.98737 | 0.01299 | 0.98701 | 1.00000 | 0.02494 | 0.00000 |

The full pooled seed-object and seed-image denominators and TP/FP/FN counts are provided in Supplementary Table S6.

The 103 Y→C and 132 C→Y pooled object opportunities underlying the consensus-miss fractions are not independent observations; each object is evaluated by three fixed seed models. The corresponding pooled consensus missed fractions were 93/103 (0.90291) and 128/132 (0.96970).

The archived AP-match threshold diagnostic was calculated by filtering saved post-NMS AP-match flags, not by rematching boxes at each confidence threshold. Between confidence 0.25 and 0.001, Y→C micro recall increased from 0.06796 to 0.11974 while FPPI increased from 0.36473 to 1.27536; C→Y recall increased from 0.01515 to 0.03788 while FPPI increased from 0.00000 to 0.08602. Because this diagnostic filters saved post-NMS AP-match flags rather than rematching raw boxes at each confidence threshold, it is reported as a separate sensitivity analysis and is not directly interchangeable with the primary fixed-point counts in Tables 8–9. No test-set threshold was selected.

A focused CPU geometry diagnostic examined all 20 test images containing `no_boots` (45 annotated objects) using the six fixed models. At confidence 0.001, no same-class predicted box overlapped a `no_boots` annotation at IoU ≥ 0.50 in either cross-domain direction. No non-person prediction overlapped at IoU ≥ 0.10 in 27/45 Y→C and 72/90 C→Y object–model opportunities. Boots predictions overlapped at IoU ≥ 0.50 in 0/45 and 6/90 opportunities, respectively. These nonexclusive overlap indicators are not a one-to-one error taxonomy and do not identify causal mechanisms; the CPU prediction protocol is distinct from archived AP matching.

**Table 10. Complete-image three-seed consensus-failure endpoint and exact interval envelope.**

| Direction | Class | GT objects | Class-positive images (m) | Complete-failure images (q) | Observed q/m range | 95% exact interval/envelope |
|---|---|---:|---:|---:|---:|---:|
| Y → C | no_helmet | 37 | 23 | 17–22 | 0.739–0.957 | 0.516–0.999 |
| Y → C | no_gloves | 51 | 22 | 18–21 | 0.818–0.955 | 0.597–0.999 |
| Y → C | no_boots | 15 | 5 | 5 | 1.000 | 0.478–1.000 |
| C → Y | no_helmet | 14 | 12 | 11 | 0.917 | 0.615–0.998 |
| C → Y | no_gloves | 88 | 45 | 42–44 | 0.933–0.978 | 0.817–0.999 |
| C → Y | no_boots | 30 | 15 | 15 | 1.000 | 0.782–1.000 |

Here, a complete-failure image is a class-positive image in which every ground-truth object of that class is missed by all three models. The feasible q range reflects unavailable per-image allocation of detected objects for some classes. The interval/envelope is a pointwise two-sided Clopper–Pearson interval or its envelope over feasible q, conditional on independent exchangeable class-positive images and fixed models; it is not an object-level FNR interval or a site-level interval. The observed 5/5 and 15/15 `no_boots` complete-failure samples therefore have intervals extending below 1 rather than implying certainty about future images.

The inference-resolution comparison evaluated the six original checkpoints at 640 and 960 pixels on class-positive subsets. For Y-PPE-trained models evaluated on the 15 Y-PPE images containing `no_boots`, precision, recall, and F1 decreased at 960 pixels. Only the nominal paired precision interval excluded zero; all 15 leave-one-image-out point differences were negative. Other source/test combinations retained zero true positives at both resolutions. This is an exploratory inference-only diagnostic, not a training-resolution or data intervention.

**Table 11. Inference-resolution sensitivity for Y-PPE-trained models on Y-PPE `no_boots`-positive images.**

| Metric | 640 px | 960 px | Difference (960−640) | Nominal paired 95% image-bootstrap interval |
|---|---:|---:|---:|---:|
| Precision | 0.9167 | 0.7059 | −0.2108 | [−0.3744, −0.0447] |
| Recall | 0.3667 | 0.2667 | −0.1000 | [−0.2949, 0.0889] |
| F1 | 0.5238 | 0.3871 | −0.1367 | [−0.3338, 0.0822] |

The resolution comparison used 100,000 paired image-cluster bootstrap draws over 15 positive images, pooling the three fixed checkpoints and using the same sampled image multiplicities at both resolutions. The intervals are nominal, metric-wise, and conditional on these 15 images and fixed models; only the precision interval excludes zero. The contrast was not used to select an operating resolution.

## 4. Discussion

The results show a substantial difference between in-domain detection and cross-dataset reliability under the evaluated YOLO11m protocol. The primary final-epoch analysis produced mean mAP50:95 gaps of approximately 0.17 in both directions, with positive paired seed-level gaps across the three training realizations. The image-level bootstrap supports positive gaps conditional on the fitted models and observed image sampling. Validation-selected `best.pt` checkpoints also retained positive aggregate gaps. The six archived similarity-mask sensitivities preserved the direction of the aggregate gap, but the magnitude varied materially, particularly for Construction-PPE training. The evidence therefore supports an aggregate cross-dataset performance difference under the evaluated fixed protocol, not a claim of source-independent generalization.

The negative-state results reveal a second issue beyond aggregate mAP. Y-PPE-trained models had non-zero in-domain recall and lower recall after transfer, particularly for `no_gloves` and `no_boots`. Construction-PPE-trained models had near-floor in-domain recall for these classes under the primary final-epoch policy. The `best.pt` analysis improved in-domain `no_helmet` and `no_gloves` recall but did not remove their cross-domain weakness; `no_boots` remained at zero recall under both checkpoint policies. These observations distinguish low in-domain operating-point performance from additional transfer loss, but they do not identify whether failures arise from representation learning, confidence calibration, localization, annotation policy, or other factors.

The dataset-side diagnostics identify plausible correlates rather than causes. Construction-PPE had lower `no_boots` training support and no large training instances under the study-specific scale bins. However, cross-domain misses also occurred for medium and large target objects. The focused geometry audit found no same-class overlap at IoU ≥ 0.50 for cross-domain `no_boots` predictions at confidence 0.001, but its nonexclusive overlap indicators are not a complete error decomposition. The inference-resolution comparison did not improve the observed metrics in the small Y-PPE positive-image subset. Neither diagnostic isolates class imbalance, visibility, annotation semantics, or architecture as a causal mechanism.

The annotation evidence supports a bounded account of label harmonization. The original dataset underwent author-performed single-curator human review and iterative correction. The historical 108-panel review supported comparable visual object/state definitions and localization regions for the three negative-state classes, but contextual equivalence was partial. Later structural auditing and author-led visual screening, with ChatGPT assistance limited to selecting, sorting, and grouping review materials, identified candidate discrepancies and uncertain cases; these do not establish a dataset-wide annotation-error rate or prove that candidate textually absent labels were required. Accordingly, the negative-state labels are interpreted as dataset-defined visual categories rather than independently validated occupational violations.

The source-dependence evidence also requires qualification. Earlier strict and conservative sensitivity analyses and the broader six-mask archived AP analysis preserved a positive mean gap, but the broader similarity screen identified candidate within- and cross-domain scene relationships that have not been authenticated against original video, subject, site, or session identifiers. Similarity candidates are not confirmed leakage, but they prevent certification of source/scene-disjoint test data. Some test-image pixels were reviewed during post-training source/semantic audits; these checks did not alter the frozen test cohort or model decisions, but the test set should not be characterized as blind or untouched.

For safety-oriented interpretation, the object-level metrics provide a description of detector outputs relative to the available annotations. FPPI is not a field alarm rate, and the study did not measure worker-level compliance, incident reduction, alert latency, or prospective site performance. External-domain and class-specific validation remain necessary before any operational claims.

### 4.1 Limitations

This study includes one completed detector architecture, YOLO11m, two harmonized datasets, and three training seeds per source domain. The original experimental plan also considered RF-DETR, but no completed RF-DETR runs were available for the final held-out analysis and no additional architecture comparison was completed during revision. The results do not establish architecture-independent transfer degradation. The primary recipe disabled online stochastic augmentation, and no separate standard-augmentation control was completed. A controlled training/data intervention addressing imbalance or annotation filtering was also not completed. The 640-to-960 input-size comparison is an exploratory inference-only sensitivity analysis and does not fulfill a training/data intervention. Consequently, the study does not establish robustness to standard training augmentation or causally attribute the observed degradation to class imbalance, annotation semantics, object scale, visibility, or model architecture.

The original annotations underwent author-performed single-curator human review during dataset preparation and iterative correction. No independent second-rater assessment or inter-rater agreement is available. The historical pre-training 108-panel review supported object-definition and localization-region comparability but rated contextual equivalence as partial. The supplementary target-membership review, based on author-led visual inspection with ChatGPT assistance limited to selecting, sorting, and grouping review images, assessed 325/416 selected image–class memberships; 91 were unassessed in that supplementary table, not necessarily unreviewed during original curation. A separate 180/180 image-level completeness screen was completed; the 14 previously pending screens yielded one possible negative omission, 11 with no clear negative omission, and two uncertain observations. The target-membership and completeness-screen denominators are distinct. The 56 uncertain and 56 possible localization flags, together with 31 candidate textually absent image–class labels across 25 images, are screening observations rather than confirmed annotation errors or dataset-wide prevalence estimates. The one byte-identical Y-PPE training-image pair with different boots-box geometry was retained unchanged. ChatGPT (OpenAI) assisted only with organizing historical image-review materials; the author performed all visual judgments. The exact model/version was not retained, so the organizational step cannot be reproduced at model-version level. This assistance is not independent annotation adjudication and does not support a validated error-rate estimate.

The full-dataset similarity screen identified candidate within-domain and cross-domain components, but original source-video, subject, site, and session identifiers were unavailable. These candidate relationships have not been independently authenticated. The earlier exact-hash/source-prefix checks remain valid within their original scope, while broader source/scene independence remains unproven. The test set was not changed after the audit, but selected held-out image pixels were examined during post-training semantic and source-integrity screening. The test sets therefore should not be described as blind, untouched, or source-disjoint. The six-mask archived AP sensitivity preserved the direction of the aggregate gap but showed that its magnitude was mask-sensitive.

The mAP50:95 bootstrap intervals are conditional on the six fitted checkpoints and class-presence-conditioned image resampling. The safety-class bootstrap intervals are conditional on the fixed models and observed image samples. The exact image-level complete-failure endpoint assumes independent exchangeable class-positive images; none of these procedures estimates uncertainty across sites or source populations. The archived AP-match threshold diagnostics and the primary fixed-operating-point counts use different matching procedures and must remain separate. Raw box coordinates were not available in the archived AP files for a full rematching audit.

Although the held-out test cohorts contain 186 Y-PPE and 138 Construction-PPE images, support for the three PPE-negative-state classes is much smaller. For Y-PPE → Construction-PPE, the class-positive support is 23 `no_helmet`, 22 `no_gloves`, and five `no_boots` images (37, 51, and 15 objects, respectively). For Construction-PPE → Y-PPE, support is 12, 45, and 15 images (14, 88, and 30 objects, respectively). The 10,000 image-bootstrap replicates quantify resampling conditional on these observed image cohorts and fixed models; they do not create additional independent test images. The exact image-level intervals are correspondingly broad for sparse classes, including 0.478–1.000 for 5/5 and 0.782–1.000 for 15/15 `no_boots` complete-failure images. These results describe the evaluated filtered cohorts and do not establish stable class-specific population rates or site-level generalization.

The filtering procedure uses source annotation metadata to restrict the benchmark to a structurally harmonizable subset. Although the membership rule was frozen before training and did not use model predictions or test metrics, it changes the composition of the evaluated population. The unequal exclusion rates (22.29% for Y-PPE and 2.66% for Construction-PPE) and the larger reductions in the three negative-state class supports in Y-PPE may affect cohort representativeness and cross-dataset comparability. These are descriptive consequences of the filtering procedure; the study did not isolate a causal effect of filtering on detector performance. Absolute performance estimates therefore apply to the filtered benchmark cohorts, not to every image in the original source datasets. The original row-level exclusion manifests are not currently retrievable, so exact image-level reconstruction of the exclusions remains a provenance limitation; aggregate exclusion counts, filtering summaries, class-support changes, and final dataset fingerprints remain available.

Finally, no worker-level compliance, operational alert rate, false-alarm burden, incident reduction, or alert-latency outcome was measured. Object-level detection metrics should not be interpreted as evidence of operational safety effectiveness.

### 4.2 Future work

Future work should test:

- source/video/site-grouped splits using authenticated acquisition metadata;
- independent annotation adjudication with a documented box-convention guide and inter-rater agreement;
- preregistered multi-domain training and balanced sampling or safety-class reweighting;
- standard augmentation and other controlled training interventions;
- additional detector architectures;
- additional geographically and visually distinct construction datasets; and
- prospective site-level evaluation emphasizing class-specific recall, false negatives, false alarms, and alert latency.

## 5. Conclusion

Under the evaluated fixed YOLO11m protocol, aggregate mAP50:95 decreased substantially when models were transferred between the two harmonized PPE datasets. Positive mean gaps persisted across three training seeds, under validation-selected checkpoint sensitivity, and across the six examined archived similarity masks, although the magnitude of the gap was mask-sensitive. Image-level bootstrap intervals quantify uncertainty conditional on the fitted models and observed image sampling, not across sites or source populations.

The three dataset-defined PPE-negative-state classes showed low operating-point recall, with particularly persistent `no_boots` misses. The results distinguish non-zero in-domain recall followed by transfer loss in some Y-PPE-trained models from near-floor in-domain performance in Construction-PPE-trained models. Annotation and source audits strengthen the provenance description but do not establish complete contextual equivalence or source/scene independence. The study does not identify causal failure mechanisms, establish architecture-independent generalization, demonstrate robustness to standard training augmentation, or measure operational safety outcomes. These findings support external-domain, class-specific validation as a necessary evaluation step, not a claim of deployment readiness.

## Data and Code Availability

The experimental code, frozen protocols, dataset fingerprints, evaluation scripts, and analysis workflow are available in the public GitHub repository EZZALDEEN049/Y-PPE-Detection-RFDETR (https://github.com/EZZALDEEN049/Y-PPE-Detection-RFDETR), with the current reviewer-revision working materials maintained on the revision/stage14 branch. Aggregate exclusion counts, filtering summaries, the before/after class-support table, and final dataset fingerprints are retained in the repository. The original row-level exclusion manifests from workflow artifact 10612876023 are not currently retrievable because the artifact has expired. A recovery attempt on 13 December 2026 did not recreate the manifests because the current upstream Construction-PPE release asset differs from the byte-identical source archive required by the frozen pipeline; no substitute dataset was used. We therefore do not claim that row-level exclusion manifests are currently available. Exact reconstruction requires recovery of the original source archive with SHA-256 bef8dcb599aa4e9d9f5e602cb6fa7143d3c84d7f6a0ff40463d7f2a4c2632ccc. Source-image access remains subject to the licensing and governance terms of the originating datasets.

## Declarations

**Funding:** This research received no external funding.

**Competing interests:** The author declares that he has no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.

**Author contributions:** Ezzaldeen Nabil Ghaleb Obadi Al-Tayar: Conceptualization; Methodology; Software; Validation; Formal analysis; Investigation; Data curation; Writing - original draft; Writing - review and editing; Visualization; Project administration.

**Ethics and image governance:** The Y-PPE corpus used secondary images originally captured during routine field monitoring in Yemeni development projects. The source study documents that acquisition occurred in the researcher's professional safety-monitoring context, that geographic and personal metadata were removed before analysis, and that the AI workflow was framed as a safety-management and decision-support tool rather than punitive surveillance. The source documentation reports alignment with Taiz University guidelines for responsible research. No formal ethics approval or exemption identifier is stated in the available source materials. The public Y-PPE project page declares CC BY 4.0; the historical source record for Construction-PPE v1.0.0 identifies AGPL-3.0. Because the original byte-identical Construction-PPE archive is not currently retrievable, its embedded license notice and any separate third-party rights cannot be independently rechecked. The six manuscript figures are original diagrams/plots and do not reproduce source dataset photographs. No separate institutional authorization for redistribution of original source images is documented in the available project records; source-image access and any redistribution remain subject to the originating dataset licenses and applicable privacy/consent requirements.

**Declaration of generative AI and AI-assisted technologies in the manuscript preparation process**

During the preparation of this work, the author used ChatGPT (OpenAI) to assist with literature organization and synthesis, manuscript organization and drafting, language editing, consistency checking, and organization of image-review materials. For the image-review workflow, ChatGPT assistance was limited to selecting, sorting, and grouping images; the author personally conducted the visual inspection and made all judgments concerning image content and annotation adequacy. The author reviewed and edited the AI-assisted suggestions and remains fully responsible for the accuracy and integrity of the manuscript, including its factual claims, references, analyses, interpretations, and conclusions.

## References

1. Vukicevic AM, Petrovic M, Milosevic P, et al. A systematic review of computer vision-based personal protective equipment compliance in industry practice: advancements, challenges and future directions. *Artificial Intelligence Review*. 2024;57:319. doi:10.1007/s10462-024-10978-x.
2. Barlybayev A, Milosz M, Amangeldy N, Li G, Razakhova B, Tazhibay A, Nazyrova A, Lamasheva Z. Systematic Review of Computer-Vision Technologies for Personal Protective Equipment Compliance Monitoring. *Computers*. 2026;15(6):388. doi:10.3390/computers15060388.
3. Seong J, Kim HS, Jung HJ. Improving cross-site generalization in construction object detection via hard negative mining. *Automation in Construction*. 2026;182:106761. doi:10.1016/j.autcon.2026.106761.
4. Wang S. Domain-adaptive faster R-CNN for non-PPE identification on construction sites from body-worn and general images. *Scientific Reports*. 2026;16:4793. doi:10.1038/s41598-026-35148-7.
5. Wang S, Kim H, Yeo J, et al. YOLOv10-based multi-scale variant object detection for multi-category PPE non-compliance monitoring on construction sites. *Scientific Reports*. 2026;16:24591. doi:10.1038/s41598-026-53052-y.
6. Ahmad HM, Rahimi A. SH17: A dataset for human safety and personal protective equipment detection in manufacturing industry. *Journal of Safety Science and Resilience*. 2025;6(2):175–185. doi:10.1016/j.jnlssr.2024.09.002.
7. Ferdous M, Ahsan SMM. PPE detector: a YOLO-based architecture to detect personal protective equipment (PPE) for construction sites. *PeerJ Computer Science*. 2022;8:e999. doi:10.7717/peerj-cs.999.
8. Nath ND, Behzadan AH, Paal SG. Deep learning for site safety: Real-time detection of personal protective equipment. *Automation in Construction*. 2020;112:103085. doi:10.1016/j.autcon.2020.103085.
9. SoftyYemen. ALTAYYAR/Y-PPE object-detection dataset. Roboflow Universe. Public project page; CC BY 4.0 license declaration. Accessed 2026-10-08.
10. Dalvi M, Singh N, Bhingarde S, Chalke K. Construction-PPE: Personal Protective Equipment Detection Dataset. Ultralytics; version 1.0.0; AGPL-3.0. 2025.
11. Kim HS, Seong J, Jung HJ. Optimal domain adaptive object detection with self-training and adversarial-based approach for construction site monitoring. *Automation in Construction*. 2024;158:105244. doi:10.1016/j.autcon.2023.105244.
12. Tran DQ, Jeon Y, Aboah A, Bak J, Park M, Park S. Leveraging Semisupervised Learning for Domain Adaptation: Enhancing Safety at Construction Sites through Long-Tailed Object Detection. *Journal of Construction Engineering and Management*. 2025;151(1):04024190. doi:10.1061/JCEMD4.COENG-15259.
13. Bharathi VV, Prieto SA, Garcia de Soto B, Teizer J. Automating Construction Safety Inspections using Robots and Unsupervised Deep Domain Adaptation by Backpropagation. In: *Proceedings of the 41st International Symposium on Automation and Robotics in Construction (ISARC 2024)*. 2024:855–862. doi:10.22260/ISARC2024/0111.
14. Koh PW, Sagawa S, Marklund H, et al. WILDS: A Benchmark of in-the-Wild Distribution Shifts. In: *Proceedings of the 38th International Conference on Machine Learning*. PMLR. 2021;139:5637–5664.
15. Gulrajani I, Lopez-Paz D. In Search of Lost Domain Generalization. *International Conference on Learning Representations*. 2021.
16. Zhou K, Liu Z, Qiao Y, Xiang T, Loy CC. Domain Generalization: A Survey. *IEEE Transactions on Pattern Analysis and Machine Intelligence*. 2023;45(4):4396–4415. doi:10.1109/TPAMI.2022.3195549.
17. Recht B, Roelofs R, Schmidt L, Shankar V. Do ImageNet Classifiers Generalize to ImageNet? In: *Proceedings of the 36th International Conference on Machine Learning*. PMLR. 2019;97:5389–5400.
18. Ovadia Y, Fertig E, Ren J, et al. Can You Trust Your Model's Uncertainty? Evaluating Predictive Uncertainty Under Dataset Shift. *Advances in Neural Information Processing Systems*. 2019;32.
19. Fang Q, Li H, Luo X, Ding L, Luo H, Rose TM, An W. Detecting non-hardhat-use by a deep learning method from far-field surveillance videos. *Automation in Construction*. 2018;85:1–9. doi:10.1016/j.autcon.2017.09.018.
20. Wu J, Cai N, Chen W, Wang H, Wang G. Automatic detection of hardhats worn by construction personnel: A deep learning approach and benchmark dataset. *Automation in Construction*. 2019;106:102894. doi:10.1016/j.autcon.2019.102894.
21. Chen S, Demachi K. Towards on-site hazards identification of improper use of personal protective equipment using deep learning-based geometric relationships and hierarchical scene graph. *Automation in Construction*. 2021;125:103619. doi:10.1016/j.autcon.2021.103619.
22. Xiong R, Tang P. Pose guided anchoring for detecting proper use of personal protective equipment. *Automation in Construction*. 2021;130:103828. doi:10.1016/j.autcon.2021.103828.
23. Wang Z, Wu Y, Yang L, Thirunavukarasu A, Evison C, Zhao Y. Fast Personal Protective Equipment Detection for Real Construction Sites Using Deep Learning Approaches. *Sensors*. 2021;21(10):3478. doi:10.3390/s21103478.
24. Torralba A, Efros AA. Unbiased Look at Dataset Bias. In: *Proceedings of the IEEE Conference on Computer Vision and Pattern Recognition*. 2011:1521–1528. doi:10.1109/CVPR.2011.5995347.
25. Geirhos R, Jacobsen JH, Michaelis C, et al. Shortcut learning in deep neural networks. *Nature Machine Intelligence*. 2020;2:665–673. doi:10.1038/s42256-020-00257-z.
26. Chen Y, Li W, Sakaridis C, Dai D, Van Gool L. Domain Adaptive Faster R-CNN for Object Detection in the Wild. In: *Proceedings of the IEEE Conference on Computer Vision and Pattern Recognition*. 2018:3339–3348. doi:10.1109/CVPR.2018.00352.
27. Ben-David S, Blitzer J, Crammer K, Kulesza A, Pereira F, Vaughan JW. A theory of learning from different domains. *Machine Learning*. 2010;79:151–175. doi:10.1007/s10994-009-5152-4.
28. Ganin Y, Ustinova E, Ajakan H, Germain P, Larochelle H, Laviolette F, Marchand M, Lempitsky VS. Domain-Adversarial Training of Neural Networks. *Journal of Machine Learning Research*. 2016;17(59):1–35.
29. Taori R, Dave A, Shankar V, Carlini N, Recht B, Schmidt L. Measuring Robustness to Natural Distribution Shifts in Image Classification. *Advances in Neural Information Processing Systems*. 2020;33:18583–18599.
30. Wang S, Park S, Kim J, Kim J. Safety Helmet Monitoring on Construction Sites Using YOLOv10 and Advanced Transformer Architectures with Surveillance and Body-Worn Cameras. *Journal of Construction Engineering and Management*. 2025;151(11):04025186. doi:10.1061/JCEMD4.COENG-16760.
31. Wang S. Automated non-PPE detection on construction sites using YOLOv10 and transformer architectures for surveillance and body worn cameras with benchmark datasets. *Scientific Reports*. 2025;15:27043. doi:10.1038/s41598-025-12468-8.
