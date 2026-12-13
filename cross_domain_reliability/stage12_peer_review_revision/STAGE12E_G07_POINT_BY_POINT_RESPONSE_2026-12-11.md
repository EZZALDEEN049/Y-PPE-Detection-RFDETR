# Point-by-point response to the reviewers
**Manuscript:** RINENG-D-26-23702  
**Title:** Cross-Domain Reliability of YOLO11m for Safety-Critical PPE Monitoring: A Multi-Seed Bidirectional Evaluation  
**Target journal:** Results in Engineering  
**Status:** Working rebuttal aligned to the current G06 Markdown source; exact page/line anchors are pending final document regeneration, author approval, and resolution/acceptance of the explicitly unfulfilled experimental requests.

**Page/line convention:** The previously line-numbered G06 v3 Word/PDF predates the latest manuscript revisions. Section and table anchors below are authoritative for this working draft; exact page/line anchors will be refreshed only after the final editable Word file and rendered PDF are regenerated and checked.

Dear Editor,

We thank the Editor and the reviewers for their detailed assessment. We have revised the manuscript to clarify the scope of the contribution, strengthen the literature comparison, document the dataset harmonization and annotation-review evidence, add uncertainty and safety-oriented analyses, and narrow interpretations that were not supported by controlled experiments.

The revised manuscript remains a YOLO11m-only, bidirectional multi-seed case study. We have not completed an additional detector-architecture comparison, a standard-augmentation training control, or a controlled training/data intervention. We therefore identify these requests as experimentally unfulfilled rather than implying that diagnostic analyses are substitutes for the requested experiments. Similarly, we distinguish the author's original single-curator review from independent second-rater validation, and we do not claim full contextual label equivalence or source-disjoint test sets.

The current working manuscript is the G06 Markdown source in the `revision/stage12` branch. The previous editable Word/PDF v3 has not yet been regenerated after the latest revisions to G06 and Supplementary Methods. Therefore, this response uses section/table anchors rather than asserting that the old page/line references remain valid.

---

## Reviewer 1

### R1.1 — Research gap and scientific contribution

**Original comment**

> The research gap and scientific contribution should be clarified more explicitly. Cross-domain generalization and domain adaptation have already been extensively investigated in construction-site object detection. The authors should explain how the proposed bidirectional evaluation differs from previous studies and clarify its methodological contribution beyond applying an existing YOLO11m architecture to two datasets.

**Response**

We agree. The revised Introduction no longer frames the work as a new detection architecture, a domain-adaptation method, or the first demonstration of domain shift in construction monitoring. Instead, it defines the study's narrower contribution through explicit reliability estimands: bidirectional in-domain versus cross-domain mAP50:95 gaps across three fixed training seeds; separation of low in-domain negative-state recall from additional transfer loss; object-level three-seed consensus misses; and sensitivity to checkpoint policy and candidate split/source dependence.

The manuscript now distinguishes this evaluation question from prior work focused on detector development or target-domain adaptation. It also states that the conclusions are specific to the evaluated YOLO11m protocol and the two filtered datasets.

**Changes in manuscript:** Introduction, contributions, and §1.1; Abstract and Conclusion.  
**Status:** Addressed by revised framing.  
**Final page/line:** Section-based anchors: Abstract; Introduction contributions; §1.1; Conclusion. Exact page/line anchors will be refreshed after regeneration of the final line-numbered G06 PDF.

### R1.2 — Dataset harmonization, annotation consistency, and filtering

**Original comment**

> The consistency of the dataset harmonization procedure should be examined more carefully. Although the authors harmonize nine PPE classes across two datasets, differences in annotation policies and class definitions may influence the reported detection performance. The authors should provide stronger evidence that the same PPE states are annotated consistently across datasets, particularly for no_helmet, no_gloves, and no_boots.

**Response**

We agree that matching class names alone does not establish semantic equivalence across datasets. We used a prespecified nine-class ontology based on object/state definitions and localization targets, excluded source categories without defensible one-to-one counterparts, and converted retained Y-PPE polygon annotations to enclosing axis-aligned bounding boxes. The historical pre-training semantic audit comprised 108 visual panels sampled from training and validation images. For no_helmet, no_gloves, and no_boots, the recorded class-level assessments supported comparable object/state definitions and localization-region extents, while contextual equivalence was only partial. A complete Construction-PPE annotation manual was not established in the audit. The primary researcher also attests that every image underwent human visual review and iterative annotation/bounding-box correction. This was a single-curator process, not independent multi-rater validation; no inter-rater agreement is claimed. We therefore interpret the negative-state categories as dataset-defined visual states, not fully context-validated occupational violations.

The structural audit covered 1,778 Y-PPE images (9,471 retained objects) and 1,316 Construction-PPE images (9,514 retained objects). It found no exact duplicate annotation rows or opposite-state overlaps meeting IoU ≥ 0.50. It identified one byte-identical image pair within Y-PPE training with differing boots-box geometry (matched IoUs 0.857 and 0.711); both records were retained unchanged.

The supplementary revision-stage review packet comprised 486 unique images. The structured AI-assisted target-membership table assessed 325/416 selected image–class memberships (213 compatible, 56 uncertain, and 56 possible localization discrepancies); 91 memberships were not assessed in that specific table. A separate image-level completeness screen was completed for all 180 planned images (180/180). The 14 previously pending completeness screens yielded one possible negative omission, 11 with no clear negative omission, and two uncertain observations. The audit recorded 31 candidate image–class label-absence cases across 25 images. These are screening observations, not confirmed annotation errors or a dataset-wide prevalence estimate. The archived audit record does not identify the specific AI tool, model/version, or developer used for the exploratory visual screening; these outputs are therefore non-reproducible diagnostic candidates, not a validated annotation method.

The final annotation-only filtering rule was applied consistently to train, validation, and test before model training. It excluded 510/2,288 Y-PPE images (22.29%) and 36/1,352 Construction-PPE images (2.66%). The unequal filtering also changed negative-class support: no_boots, no_helmet, and no_gloves decreased by 43.0%, 34.8%, and 26.0%, respectively, in Y-PPE, compared with 19.1%, 10.9%, and 9.2% in Construction-PPE. These changes may affect cohort representativeness. The final benchmark therefore represents the structurally harmonizable subsets of the source datasets, not their complete source populations. The filtering decisions used source annotation metadata and geometry, not model predictions or test metrics; we do not attribute the observed performance differences causally to filtering.

The original row-level exclusion manifests were contained in historical workflow artifact 10612876023, which has expired and is no longer retrievable. A recovery attempt on 13 December 2026 did not generate replacement manifests because the current upstream Construction-PPE release asset no longer matches the byte-identical source archive used by the frozen pipeline. No replacement source was accepted or used. Accordingly, the row-level manifests are not currently available and are not claimed as recovered. Exact row-level reconstruction remains conditional on recovery of the original source archive with its recorded SHA-256 fingerprint.

Selected held-out image pixels were examined during later post-training semantic/source-integrity audits. These checks did not change frozen labels, split membership, model selection, or primary evaluation metrics. Full contextual equivalence and source/scene independence remain unresolved limitations.

**Changes in manuscript:** §2.2 and §4.1; Data and Code Availability; Supplementary Methods §§S1–S2, S7, and S12; Supplementary Tables S1–S3 and Figure 2.

**Status:** Addressed within the available evidence and explicitly stated limitations. Full contextual/policy-level equivalence and independent second-rater agreement are not established. The original row-level exclusion manifests remain unavailable and are not claimed as recovered.

**Final page/line:** Section-based locations are provided above. Exact page/line anchors will be refreshed after regeneration of the line-numbered G06 PDF.
### R1.3 — Recent PPE literature and suggested studies

**Original comment**

> The literature review should be strengthened by incorporating additional recent studies on deep-learning-based PPE monitoring on construction sites. Although the authors discuss several relevant studies, the review does not sufficiently address recent investigations involving different object detection architectures, image acquisition sources, and their implications for detection reliability under varying construction-site conditions.  
>
> In this regard, the authors are encouraged to cite and critically discuss the following studies: 1) Safety Helmet Monitoring on Construction Sites Using YOLOv10 and Advanced Transformer Architectures with Surveillance and Body-Worn Cameras, 2) Automated Non-PPE Detection on Construction Sites Using YOLOv10 and Transformer Architectures for Surveillance and Body-Worn Cameras with Benchmark Datasets.  
>
> These studies are particularly relevant because they investigate different detection architectures and camera perspectives, which may offer useful insights into the effects of image acquisition conditions and dataset characteristics on detection performance. The authors should critically discuss the relevant findings rather than merely adding citations. In particular, they should explain how differences in camera perspectives, datasets, and detection architectures may influence cross-domain generalization and the reliability of safety-critical PPE monitoring. Such discussion would strengthen the scientific foundation of the manuscript and help clarify its contribution relative to existing research.

**Response**

We have added both suggested studies as references [30] and [31] and discussed their relevance in §1.1. The revised text explains that the first study evaluates safety-helmet monitoring using surveillance and body-worn imagery and compares convolutional and transformer backbones within YOLOv10. The second extends to multiple dataset-defined non-PPE categories and examines multiple camera/data sources and transformer backbones.

We do not compare their reported performance numerically with the present results because the datasets, class definitions, annotation policies, model protocols, and evaluation settings differ. We also explicitly avoid treating the second study's non-shoes category as semantically equivalent to the present no_boots class. The discussion positions these studies as complementary evidence on acquisition viewpoint, architecture, and category-specific detection rather than as directly comparable cross-domain estimands.

**Changes in manuscript:** §1.1 and References [30]–[31]; the related-work discussion also retains the construction-domain and domain-adaptation literature.  
**Status:** Addressed in the working manuscript.  
**Final page/line:** Section-based anchors: §1.1 and References [30]–[31]. Exact page/line anchors will be refreshed after regeneration of the final line-numbered G06 PDF.

### R1.4 — Interpretation of safety-critical false negatives and possible mechanisms

**Original comment**

> The interpretation of safety-critical false-negative results should be strengthened. The manuscript reports extremely low recall for certain PPE-negative classes, even within the training domain. For example, Construction-PPE-trained models exhibit zero in-domain recall for no_boots. The authors should investigate whether these failures are primarily associated with class imbalance, annotation inconsistencies, insufficient visual information, or model limitations. Additional class-specific error analysis would strengthen the interpretation.

**Response**

We agree that class-specific safety failures require interpretation beyond aggregate detection metrics. At the frozen operating point, Construction-PPE-trained models produced no true-positive no_boots detections either in-domain (0 TP, 45 FN opportunities) or on Y-PPE (0 TP, 90 FN opportunities). Y-PPE-trained models achieved 33 TP and 57 FN opportunities in-domain, but no true positives on Construction-PPE (0 TP, 45 FN opportunities). The three-seed consensus audit further showed that all 15 Y-PPE-to-Construction-PPE and all 30 Construction-PPE-to-Y-PPE no_boots objects were missed by all three seeds in the respective transfer directions.

The dataset audit identified lower Construction-PPE no_boots training support (74 versus 226 instances) and a different size distribution (77.0% small, 23.0% medium, and no large training instances, compared with 30.5% small, 21.2% medium, and 48.2% large in Y-PPE). These are plausible correlates, but they are not sufficient explanations: all 30 no_boots objects in the Construction-PPE-to-Y-PPE test set were missed across small, medium, and large bins, including 14 large objects. Construction-PPE no_helmet also had substantially higher training support (352 instances) but near-floor in-domain recall.

The structural annotation audit found no exact duplicate annotation rows or opposite-state overlaps at IoU >= 0.50, although one byte-identical Y-PPE training-image pair had differing boots-box geometry. The supplementary AI-assisted screening remains exploratory, and no independent second-rater agreement is available. We therefore cannot identify annotation inconsistency as the primary cause.

The focused geometry diagnostic found no same-class no_boots overlap at IoU >= 0.50 in either cross-domain direction at confidence 0.001. Increasing inference resolution from 640 to 960 did not recover cross-domain no_boots true positives; the paired analysis on 15 Y-PPE positive images showed lower point estimates at 960, with only the nominal precision interval excluding zero. These diagnostics do not establish that the targets were visually unobservable, because systematic visibility and occlusion measurements were not performed.

The archived AP-match threshold diagnostic filters saved post-NMS AP-match flags rather than rematching raw boxes at each confidence threshold. It is therefore reported as a separate sensitivity analysis and is not treated as interchangeable with the primary fixed-point evaluation. No unsupported seed-class recall-disagreement count is reported.

Finally, only YOLO11m was completed in the current comparative experiment. No additional architecture or controlled training/data intervention was completed. Consequently, the study cannot determine whether the failures are primarily attributable to class imbalance, annotation semantics, insufficient visual information, or architecture-specific limitations. We have revised the interpretation to present support and scale differences as plausible correlates, not causal findings, and identify controlled interventions and additional architectures as future work.

**Changes in manuscript:** §§3.3, 3.5, 3.6, 3.8, and 4; Tables 8–11; Supplementary Methods §§S7 and S13.  
**Status:** Partially addressed. The class-specific and diagnostic evidence is now reported with bounded interpretation; a controlled training/data intervention and causal error decomposition were not completed.  
**Final page/line:** Section-based anchors are listed above. Exact page/line anchors will be refreshed after regeneration of the final line-numbered G06 PDF.
### R1.5 — Boundary-aware uncertainty for sparse and clustered outcomes

**Original comment**

> The statistical uncertainty analysis should be strengthened, particularly for classes with very few observations. Table 6 reports confidence intervals of 1.000-1.000 for the consensus false-negative rates of no_boots. However, these intervals result from bootstrap samples in which every observed instance was missed and should not imply certainty about performance on unseen data. The authors should consider uncertainty methods that appropriately handle boundary estimates and small clustered samples and clarify the limitations of the current bootstrap approach.

**Response**

We agree. The revised manuscript no longer presents the degenerate no_boots object-level bootstrap intervals as informative uncertainty intervals. The point estimates remain, but the degenerate confidence-interval entries are marked as non-informative. We added a distinct complete-image three-seed consensus-failure endpoint and report exact two-sided Clopper–Pearson intervals or envelopes over feasible image-level failure counts.

For no_boots, complete-failure observations were 5/5 class-positive images for Y-PPE → Construction-PPE (95% interval 0.478–1.000) and 15/15 for Construction-PPE → Y-PPE (0.782–1.000). We explicitly state that this is a different image-level estimand, conditional on the fixed models and an independent/exchangeable-image assumption; it is not an object-level FNR interval and does not resolve scene/site dependence. Separately, a 2,000-replicate image-level bootstrap was completed for mAP50:95, with class-presence-conditioned image resampling.

**Changes in manuscript:** §§2.9, 3.1, 3.4, and 3.8; Tables 6 and 10; Supplementary Methods §S8.  
**Status:** Addressed within the stated conditional estimands and limitations.  
**Final page/line:** Section-based anchors: §§2.9, 3.1, 3.4, and 3.8; Tables 6 and 10; Supplementary Methods §S8. Exact page/line anchors will be refreshed after regeneration of the final line-numbered G06 PDF.

---

## Reviewer 2

### R2.1 — Innovation and analytical contribution

**Original comment**

> The study's innovation needs to be highlighted more and compared more clearly with existing research on cross-domain object detection. The author has already discussed the research progress in the field in the introduction, but hasn't fully explained what new analytical capabilities the evaluation framework proposed in this paper adds compared to existing studies.

**Response**

We agree that the contribution must be distinguished from prior work on construction-site detection, domain adaptation, and cross-site generalization. The revised Introduction now discusses the two reviewer-suggested YOLOv10 studies [30,31], which compare detector backbones across surveillance and body-worn camera perspectives and extend evaluation to multiple PPE-negative categories. It also discusses Cross-HNM [3], which proposes a cross-site hard-negative-mining method and evaluates generalization across multiple construction sites and detector architectures, alongside prior domain-adaptation studies [4,11–13]. These studies establish that architecture comparison, target adaptation, and cross-site generalization are active research directions. Because their datasets, class definitions, annotation policies, and evaluation protocols differ, the manuscript does not make direct numerical performance comparisons.

The present study makes a narrower evaluation-oriented contribution rather than proposing a new detector or domain-adaptation algorithm. Its analytical design combines: (i) bidirectional zero-shot in-domain versus cross-domain mAP50:95 gaps; (ii) three fixed training seeds per source domain; (iii) explicit separation of low in-domain PPE-negative-state recall from additional cross-domain recall loss; (iv) class-specific and three-seed consensus-miss analysis; and (v) checkpoint-policy and split/source-dependence sensitivity analyses. This combination makes it possible to distinguish aggregate transfer degradation from safety-class failures that are already present in-domain, while showing whether the observed patterns persist across the completed seed realizations and sensitivity checks.

The manuscript also states the limits of this contribution: the experiment includes only YOLO11m and two filtered datasets, and it does not establish architecture-independent degradation, source-disjoint generalization, or causal mechanisms. We therefore describe the contribution as a bounded reliability-evaluation design, not as a new general-purpose evaluation framework or a new detection method.

**Changes in manuscript:** Abstract; Introduction contributions; §1.1 and References [3], [4], [11]–[13], [30], and [31]; Conclusion.  
**Status:** Addressed by revised framing and explicit comparison with the relevant detection, adaptation, and cross-site-generalization literature. No new detector or adaptation algorithm is claimed.  
**Final page/line:** Section-based anchors: Abstract; Introduction contributions; §1.1; Conclusion. Exact page/line anchors will be refreshed after regeneration of the final line-numbered G06 PDF.
### R2.2 — Additional detector architecture

**Original comment**

> Just using the YOLO11m model for experiments isn't enough to fully support the universality of the research conclusions. Although the author has made it clear that the results don't represent other detection architectures, the paper's research topic involves the cross-domain reliability of PPE detection systems, and it's hard to tell based on just a single model whether the performance drop observed is model-independent.

**Response**

We agree that a single architecture cannot establish model-independent degradation. No additional architecture comparison was completed for the final held-out analysis. The original plan considered RF-DETR, but no completed RF-DETR runs were available for inclusion in the final comparison. We have therefore narrowed the manuscript title, Abstract, contribution statements, Discussion, and Conclusion to the evaluated YOLO11m protocol and explicitly state that architecture-independent transfer degradation is not established.

This is a scope limitation, not a substitute for the requested additional-architecture experiment.

**Changes in manuscript:** §§2.1, 3.7, 4.1, and Conclusion.  
**Status:** Experimentally unfulfilled; scope and limitation disclosed.  
**Final page/line:** Section-based anchors: §§2.1, 3.7, and 4.1; Conclusion. Exact page/line anchors will be refreshed after regeneration of the final line-numbered G06 PDF.

### R2.3 — Dataset category mapping and labeling consistency

**Original comment**

> Dataset category mapping and labeling consistency issues can seriously affect cross-domain experiment results, so more thorough validation is needed.

**Response**

We agree that category-name correspondence alone is insufficient to validate cross-dataset labeling consistency. The revised manuscript and supplementary methods report complementary checks: a prespecified nine-class ontology and explicit exclusions; a historical 108-panel semantic audit; author-attested single-curator image review and iterative annotation correction; a structural audit of both final filtered cohorts; and separate image-level and image–class supplementary screening.

The historical semantic audit supported comparable object/state definitions and localization-region extents for the three negative-state categories, but contextual equivalence was only partial. The structural audit covered 3,094 images and 18,985 retained objects, found no exact duplicate annotation rows or opposite-state overlaps at IoU ≥ 0.50, and disclosed one residual duplicate-image boots-box discrepancy. The supplementary screening assessed 325/416 selected image–class memberships and completed the planned image-level completeness screen for 180/180 images. The AI-assisted screening remains exploratory because its tool/model/version/developer were not preserved. These procedures provide bounded supporting evidence; they do not establish complete annotation-policy equivalence, independent inter-rater reliability, or a dataset-wide annotation-error rate.

We also report the unequal filtering effects and their implications for the representativeness of the final benchmark cohorts. The detailed quantitative account and remaining limitations are provided in the response to Reviewer 1, Comment 2. Selected held-out image pixels were inspected only during later post-training audits and did not alter labels, splits, model selection, or primary metrics. The final interpretation is restricted to the structurally harmonizable subsets of the two datasets.

**Changes in manuscript:** §2.2, §4.1, and Data and Code Availability; Supplementary Methods §§S1–S2, S7, and S12; Supplementary Tables S1–S3 and Figure 2.

**Status:** Addressed within the available evidence and explicitly stated limitations. Complete contextual equivalence and independent second-rater agreement are not claimed.

**Final page/line:** Section-based locations are provided above. Exact page/line anchors will be refreshed after regeneration of the line-numbered G06 PDF.
### R2.4 — Small test samples and sparse class support

**Original comment**

> Both datasets have a small number of samples, and some key categories don't have enough test samples, which might affect the stability of the conclusions.

**Response**

We agree that the effective support for class-specific conclusions is substantially smaller than the total test-set size. The held-out cohorts contain 186 Y-PPE and 138 Construction-PPE images, but the three PPE-negative-state categories occur in the following numbers of class-positive images and annotated objects:

| Transfer direction | Class | Positive images | GT objects |
|---|---|---:|---:|
| Y-PPE → Construction-PPE | no_helmet | 23 | 37 |
| Y-PPE → Construction-PPE | no_gloves | 22 | 51 |
| Y-PPE → Construction-PPE | no_boots | 5 | 15 |
| Construction-PPE → Y-PPE | no_helmet | 12 | 14 |
| Construction-PPE → Y-PPE | no_gloves | 45 | 88 |
| Construction-PPE → Y-PPE | no_boots | 15 | 30 |

Table 6 retains the image-cluster bootstrap intervals for mean recall and three-seed consensus false-negative rate. The no_boots bootstrap distributions are degenerate because all observed objects were missed; G06 correctly marks those intervals as non-informative rather than interpreting them as certainty. The 10,000 bootstrap replicates do not increase the number of independent class-positive test images.

To provide boundary-aware uncertainty for a different, explicitly defined endpoint, Table 10 reports the complete-image consensus-failure event and pointwise exact Clopper–Pearson interval/envelopes. For no_boots, the observed complete-failure samples are 5/5 images (95% interval 0.478–1.000) and 15/15 images (0.782–1.000). For no_helmet and no_gloves, the complete-failure image counts are partially identified because the archived aggregate outputs do not retain the per-image allocation of detected objects; Table 10 therefore reports feasible q/m ranges and interval envelopes. This image-level endpoint is not an object-level recall/FNR interval.

The exact image-level intervals assume independent exchangeable class-positive images conditional on the three fixed models. Original site, session, and source-scene identifiers are unavailable, so that independence assumption cannot be empirically established and site/scene-level uncertainty is not quantified. No additional test images or independent sites were added. The revision therefore improves denominator transparency and uncertainty reporting, but it cannot remove sparse support or establish stable population rates; conclusions remain limited to the evaluated filtered cohorts.

**Changes in manuscript:** §§2.9, 3.4, 3.8, and 4.1; Tables 6 and 10; Supplementary Methods §S8.3.  
**Status:** Partially addressed through image-level denominator reporting and boundary-aware uncertainty. Sparse external support and unmeasured site/scene dependence remain.  
**Final page/line:** Section-based anchors: §§2.9, 3.4, 3.8, and 4.1; Tables 6 and 10; Supplementary Methods §S8.3. Exact page/line anchors will be refreshed after regeneration of the final line-numbered G06 PDF.
### R2.5 — Targeted experiments to identify performance-drop factors

**Original comment**

> The reasons for the drop in the model's cross-domain performance aren't fully understood yet, and more targeted experiments are needed. The author analyzed the potential reasons for the drop in cross-domain performance based on metrics like dataset category distribution, target scale, and class imbalance. However, the current analysis mainly stays at the level of statistical description and can't clearly pinpoint how different factors specifically affect the model's performance.

**Response**

We agree that the descriptive dataset-side diagnostics do not isolate causal effects. One targeted inference-time comparison was completed: the six fixed YOLO11m checkpoints were evaluated at 640 and 960 pixels on the 15 Y-PPE test images containing `no_boots` (30 annotated objects), with three fixed seeds and paired image-cluster resampling. For the Y-trained/Y-PPE subset, pooled TP decreased from 33 to 24, FP increased from 3 to 10, and FN increased from 57 to 66; recall decreased from 0.3667 to 0.2667, precision from 0.9167 to 0.7059, and F1 from 0.5238 to 0.3871.

The recovered 90-row image × seed × resolution table was independently audited at the count level. The independent 100,000-draw paired image-cluster intervals reported in Table 11 and Supplementary Table S7 are: precision difference −0.2108 (95% CI −0.3744 to −0.0447), recall difference −0.1000 (−0.2949 to 0.0889), and F1 difference −0.1367 (−0.3338 to 0.0822). Only the nominal precision interval excludes zero. The estimates are conditional on 15 image clusters and three fixed checkpoints; the original notebook source and prediction-to-ground-truth matching were not independently replayed. Other source/test combinations retained zero true positives at both input sizes.

This is an exploratory inference-resolution sensitivity analysis, not a training-resolution, object-scale, augmentation, class-reweighting, oversampling, annotation-repair, or other training/data intervention. The geometry and confidence-threshold diagnostics are also descriptive and do not provide causal identification. No matched sampling, reweighting, standard-augmentation control, or controlled training/data intervention was completed. The revised Discussion and Limitations therefore state that the contribution of class imbalance, scale, visibility, annotation semantics, and training choices remains unresolved.

**Changes in manuscript:** §§3.5, 3.6, 3.8, and 4.1; Tables 8–11; Supplementary Methods §§S7 and S13.  
**Status:** Partially addressed. One inference-time sensitivity comparison is available; the requested controlled training/data intervention remains unfulfilled.  
**Final page/line:** Section-based anchors: §§3.5, 3.6, 3.8, and 4.1; Tables 8–11; Supplementary Methods §§S7 and S13. Exact page/line anchors will be refreshed after regeneration of the final line-numbered G06 PDF.
### R2.6 — Near-zero recall and learning-failure interpretation

**Original comment**

> The recall rate for some categories is close to zero, and we need to further investigate the reasons for the learning failure. Such a low recall rate indicates that the model hasn't effectively learned with the current training setup.

**Response**

We agree that near-zero recall represents a serious detector-level failure at the evaluated operating point and requires careful interpretation. However, recall alone does not establish that the model failed to learn a visual representation. The results show different patterns by training domain. For Y-PPE-trained models, `no_boots` recall was 0.367 ± 0.033 in-domain and 0.000 on Construction-PPE under the primary final-epoch policy; the validation-selected `best.pt` sensitivity gave 0.433 ± 0.067 in-domain and 0.000 cross-domain. For Construction-PPE-trained models, `no_boots` recall was 0.000 both in-domain and cross-domain under both `last.pt` and `best.pt`. Thus, the evidence distinguishes additional transfer failure for Y-PPE training from near-zero in-domain operating-point performance for Construction-PPE training; it does not support one uniform causal explanation.

The three-seed consensus audit found that all 15 `no_boots` objects in Y-PPE → Construction-PPE and all 30 objects in Construction-PPE → Y-PPE were missed by all three fixed seeds. The focused geometry diagnostic found no same-class predicted box overlapping a `no_boots` annotation at IoU ≥ 0.50 in either cross-domain direction at confidence 0.001. The 640-versus-960 inference-resolution comparison did not recover cross-domain true positives, and the `best.pt` checkpoint sensitivity did not remove the zero cross-domain `no_boots` recall.

These are persistent output-level failures under the evaluated datasets, checkpoints, matching rules, and thresholds. They do not identify whether the underlying cause is representation learning, confidence calibration, localization, object visibility/scale, annotation semantics, or another factor. The current evidence contains no direct representation-level probing or controlled training/data intervention. We therefore describe the detector failure without claiming that the model learned no useful features or that a specific learning mechanism has been identified.

**Changes in manuscript:** §§3.3, 3.4, 3.5, 3.7, 3.8, and 4; Tables 3–8; Supplementary Methods §S13.  
**Status:** Partially addressed. The output-level failure is corroborated across seeds, checkpoint policies, confidence/geometry diagnostics, and inference resolution; the causal learning-failure mechanism remains unestablished.  
**Final page/line:** Section-based anchors: §§3.3–3.5, 3.7–3.8, and 4; Tables 3–8; Supplementary Methods §S13. Exact page/line anchors will be refreshed after regeneration of the final line-numbered G06 PDF.
### R2.7 — Safety-oriented evaluation metrics

**Original comment**

> The evaluation metrics for cross-domain reliability are still not comprehensive enough, and it's recommended to add performance analysis that meets actual safety monitoring needs.

**Response**

We added class-specific and pooled negative-state precision, recall, FNR, F1, and false positives per image (FPPI) at the frozen primary operating point (confidence 0.25; class-matched IoU 0.50; NMS IoU 0.70). The cross-domain pooled negative-state micro recall was 0.0615 for Y-PPE → Construction-PPE and 0.0126 for Construction-PPE → Y-PPE, with corresponding micro FNR values of 0.9385 and 0.9874; worst-class recall was zero in both directions because `no_boots` recall was zero.

The paired precision/recall interpretation is important for safety: Construction-PPE → Y-PPE pooled precision is 1.000, but this is based on only five true positives alongside 391 false negatives and must not be interpreted as reliable detection. The corresponding micro recall is 0.0126 and F1 is 0.0249. FPPI is defined as unmatched object predictions divided by the three seed-model evaluations of the test images (FP/[3 × N_test]); it is an annotation-relative object-level measure, not a field alarm rate.

Table 8 reports class-specific TP/FP/FN, precision, recall, FNR, F1, and FPPI; Table 9 reports pooled micro/macro measures. Supplementary Table S6 supplies the full seed-object and seed-image denominators and pooled TP/FP/FN counts. Three-seed consensus missed fractions and the separately caveated confidence diagnostic provide additional failure characterization. The archived reconciled count table was checked against the stated formulas: all 16 fixed-point class/pooled rows reproduce their reported recall, FNR, precision, F1, and FPPI from TP/FP/FN and seed-image denominators.

These measures improve object-detection-level safety reporting but do not constitute operational validation. The study did not measure worker-level compliance, event-level or time-based alarm rates, operational false-alarm burden, alert latency, incident reduction, or prospective site performance. The revised manuscript does not claim these outcomes.

**Changes in manuscript:** §§2.4–2.5, 3.8, and 4.1; Tables 8 and 9; Supplementary Table S6.  
**Status:** Addressed at the object-detection evaluation level. Operational/field validation was not performed and is not claimed.  
**Final page/line:** Section-based anchors: §§2.4–2.5, 3.8, and 4.1; Tables 8 and 9; Supplementary Table S6. Exact page/line anchors will be refreshed after regeneration of the final line-numbered G06 PDF.
### R2.8 — Standard training controls and last.pt versus best.pt

**Original comment**

> The model training setup might affect the reliability of the experiment results, so we need to add control experiments with the standard training strategy. At the same time, we should explain more clearly why we chose last.pt as the main evaluation weight instead of the more commonly used best.pt from the validation set.

**Response**

We agree that the training recipe and checkpoint policy are separate sources of methodological sensitivity. The six completed YOLO11m runs used the same core configuration: 100 epochs, 640-pixel input, batch size 8, two workers, deterministic seeds 17/42/2026 per source domain, pretrained `yolo11m.pt`, AMP, no early stopping, and `optimizer=auto`. All six training logs resolve `optimizer=auto` to AdamW with learning rate 0.000769, momentum 0.9, and weight decay 0.0005 for decayed parameter groups. The Y-PPE seed-2026 run resumed from its own `last.pt` at epoch 73 and continued through epoch 100; its final results file contains 100 epoch rows, so this is a resumed continuation of the same run, not an additional seed.

The primary detection-training recipe disabled the active stochastic detection transforms by setting their probabilities to zero and using `augmentations: []`. We clarify the Ultralytics 8.4.156 semantics in Supplementary §S3: the saved `augment: false` field is a test-time augmentation setting, whereas the training transform pipeline is selected by `mode='train'` and controlled by the individual transform probabilities. `auto_augment` and `erasing` are classification-only settings and do not apply to these detection runs.

The primary analysis uses `last.pt` as the common terminal checkpoint after the fixed 100-epoch schedule. `best.pt` is a separate validation-selected checkpoint policy. The completed Stage 11D sensitivity evaluation contains all 12 train/test cells across the six validation-selected checkpoints; its status record confirms 12 cells, no training, and no test-informed tuning. All six seed-level mAP50:95 gaps remained positive under `best.pt`. The mean `best.pt` gaps were 0.191 for Y-PPE training and 0.170 for Construction-PPE training, compared with positive gaps under `last.pt`. This supports persistence of the aggregate transfer gap across checkpoint policies; it does not establish that `last.pt` is universally superior. The original contemporaneous reason for choosing `last.pt` was not preserved in the run records, so we present the final-epoch rationale as the current methodological distinction rather than inventing a historical motivation.

No separate standard-augmentation control run was completed. The `best.pt` sensitivity analysis changes checkpoint policy only; it is not a standard-augmentation or training-recipe control. Robustness to a conventional stochastic-augmentation recipe therefore remains experimentally untested.

**Changes in manuscript:** §§2.3, 3.7, and 4.1; Table 7; Supplementary Methods §§S3 and S9.  
**Status:** Partially addressed. Training configuration and checkpoint sensitivity are documented and audited; standard-augmentation control remains experimentally unfulfilled.  
**Final page/line:** Section-based anchors: §§2.3, 3.7, and 4.1; Table 7; Supplementary Methods §§S3 and S9. Exact page/line anchors will be refreshed after regeneration of the final line-numbered G06 PDF.
---

## Remaining author and submission gates

1. Confirm whether ChatGPT also assisted with statistical/code review, data interpretation, or preparation of reviewer responses during manuscript preparation. The current generative-AI declaration covers manuscript organization, language editing, and consistency checking; broaden it if that wording does not capture the full use.
2. Approve the transparent limitation that the archived exploratory AI-assisted visual-screening record does not preserve the specific tool, model/version, or developer. If that limitation is not acceptable, remove the AI-screening results from the submission and revise the R1.2/R2.3 response accordingly; do not infer a model version.
3. Approve the scope-limited disposition of the experimentally unfulfilled requests: R2.2 (additional architecture), the controlled training/data intervention component of R2.5, and the standard-augmentation control component of R2.8.
4. Confirm the final data/code availability links and the exact supplementary-file inventory in Editorial Manager.
5. Confirm from institutional/source records whether an ethics approval or exemption identifier exists. The current manuscript states that no formal identifier is present in the available source materials; do not invent one.
6. Retain the full original reviewer comments above and obtain author approval of the final rebuttal.

Tables 8–11 remain in the main manuscript because they provide the safety-oriented and diagnostic results added in direct response to the reviewers. Supplementary Tables S1–S7 provide the extended mapping, support, per-seed, checkpoint, denominator, and resolution details.

**Submission status:** R1.2 and R2.3 are closed as reviewer-response items within the available evidence and explicitly disclosed limitations. R1.4 remains partially addressed; the revised response does not claim causal identification of the safety-critical failures. R1.5 is addressed within the stated conditional estimands and limitations. R2.1 is addressed by revised framing and comparative positioning. R2.4, R2.5, R2.6, and R2.8 remain partially addressed; R2.7 is addressed at the object-detection evaluation level. R2.2, the controlled training/data intervention component of R2.5, and the standard-augmentation control component of R2.8 remain experimentally unfulfilled. Exact page/line anchors must be refreshed after regeneration of the final line-numbered G06 PDF; author approval and the remaining submission gates are still pending.
