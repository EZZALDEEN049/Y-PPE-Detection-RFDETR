# Cross-Resolution Consistency of Target-Matched Perturbation Sensitivity Maps for Personal Protective Equipment Detection

**Author:** Ezzaldeen Al-Tayar

*V43-08 Array consolidated working manuscript — incorporates V41-I reference corrections, v2 archive evidence and tau-b citation; not approved for submission pending author and external governance gates.*

## Abstract

**Background.** Perturbation-based explanations of personal protective equipment (PPE) detections may change with spatial resolution and occlusion design. **Objective.** We quantified cross-resolution agreement of target-matched sensitivity maps from an unchanged RF-DETR Small detector. **Methods.** Detection was assessed on 459 development-exposed original validation images. An initial exploratory experiment compared 8×8 and 4×4 maps for ten detections in eight images. A separately prespecified extension evaluated 48 eligible, reference-matched detections across 24 validation images using signed, area-normalized responses. Spearman correlation, Kendall tau-b and top-four region overlap quantified agreement. Eight images were used for a blur-fill control; a twelve-target subset was selected for sensitivity-ranked and ten seeded random-order comparisons. **Results.** Internal object-level detection micro-F1 was 0.8706. In the extension, 45/48 targets produced estimable cross-resolution coefficients; mean Spearman correlation was 0.6490, mean Kendall tau-b 0.5197 and mean top-four overlap 66.7%. Image-balanced Spearman correlation was 0.6508, with a descriptive image-resampling interval of 0.595–0.704. In 14 valid paired operator comparisons, mean Spearman correlation was 0.6943 under gray fill and 0.4811 under blur fill. Eleven of twelve curve-selected targets yielded 264 valid deletion/insertion areas under the curve (AUCs); ranked AUCs favored sensitivity over random orders for all eleven targets, but deletion reached its discrete floor in ten, limiting discrimination. **Conclusions.** Cross-resolution consistency is measurable but varies by target and occlusion operator. These results apply to eligible detections from one detector; they do not establish reliability across all PPE detection outcomes, explanation fidelity, site generalization, or worker-level compliance.

**Keywords:** personal protective equipment; RF-DETR; explainable artificial intelligence; perturbation sensitivity; spatial robustness; object detection

## 1. Introduction

Visual screening of protective helmets, vests, gloves, masks and safety footwear can assist engineering inspection in complex construction environments. However, detecting a PPE category alone cannot establish whether an individual worker has the equipment required for a particular task. Object-detector predictions may also appear visually plausible without establishing what image evidence determines the model's score.

The author's related conference publications cover an RF-DETR-based PPE decision-support system [1], a conceptual explainable/trustworthy PPE framework [2], BIM-integrated PPE safety vision [3], and a YOLOv11m/RF-DETR comparison [4], as indicated by their bibliographic records and publicly indexed abstracts. The present study is distinct in its narrowly defined analysis of target-matched perturbation-response consistency across spatial resolutions. It does not introduce a newly trained detector, a new detector architecture, a worker-compliance experiment, or a BIM implementation. RF-DETR is an established detector architecture [5].

Research on selective explanations addresses the trade-off between explanation accuracy and computational cost [6]. Context-aware PPE systems can include person–item associations, symbolic rules and second-stage verification [7–9]. Qualitative and quantitative analysis of PPE-specific visual explanations has also appeared [10]. Hence, neither a PPE detector, an explanation heatmap, nor the idea of selective verification is itself a novel claim here.

Black-box explanation evaluation builds on meaningful perturbation [11], randomized input sampling [12], and model-randomization sanity checks [13]. D-RISE [14] constructs detector explanations using randomized masks and a localization-and-category similarity score. A directly relevant industrial object-detection study in *Results in Engineering* introduced D-MFPP and assessed black-box explanation methods and detector-oriented perturbation metrics [15]. BODEM uses hierarchical coarse-to-fine random masking to refine object-detection saliency [16], whereas D-CRISP combines reusable image-agnostic random masks with image-specific segmentation-derived perturbations to generate multiscale explanations [17]. These are explanation-generation approaches, not direct tests of cross-resolution rank consistency under fixed-target and fill-operator controls. Recent work has also broadened object-detection explanations beyond perturbation maps: IntegraXAI combines instance-specific gradient heatmaps with NMF-derived semantic concepts and Sobol sensitivity analysis across DETR, YOLOv5, and Faster R-CNN [18], while [19] formulate a detection-loss-based importance score and discuss sensitivity to masking parameters and upsampling. These studies show that parameter dependence and explanation evaluation are recognized issues; therefore, we do not claim that explanation robustness is unstudied. Our narrower endpoint is the descriptive agreement of signed, target-matched region rankings after exact spatial registration between fixed 8×8 and 4×4 regular grids, and its dependence on the occlusion-fill operator. The present study neither implements these methods as direct comparators nor claims superior faithfulness, localization, or semantic interpretability. [20] illustrate why explanation methods require quantitative benchmarking rather than visual plausibility alone. A recent systematic overview of PPE computer-vision work [21] highlights limitations of current deployment and validation evidence. These studies motivate transparent target-response diagnostics rather than claims of attribution ground truth.

**Novelty relative to previously disseminated work.** Table 1 gives a deliberately conservative comparison based on publication titles, publisher/indexed bibliographic metadata, and publicly available abstracts for [1]–[4], not a claim that their complete texts or underlying datasets were independently audited. No numerical result, detailed method, dataset split, or performance claim from [1]–[4] is used as evidence in the present study. Shared-resource provenance and any image/text overlap remain matters for author certification and are not inferred from bibliographic records.

| Reference (number) | Main previously reported scope | Distinction in the present study |
|:--|:--|:--|
| [1] | RF-DETR-based real-time PPE decision-support system (publisher abstract) | Uses a fixed, previously established detector checkpoint; studies cross-resolution perturbation-response agreement |
| [2] | Conceptual explainable and trustworthy RF-DETR/PPE decision-support framework; abstract describes a proposed validation plan | Reports measured cross-resolution response-map agreement; does not attribute completed empirical results to [2] |
| [3] | BIM-integrated explainable vision for PPE safety (title and indexed bibliographic record) | No BIM integration or BIM-based outcome is claimed in the present study |
| [4] | YOLOv11m versus RF-DETR PPE detector comparison (title and indexed bibliographic record) | Holds one existing RF-DETR Small checkpoint fixed; does not conduct a new architecture comparison |
| [15], D-MFPP | Black-box object-detection explanations and detector-oriented perturbation evaluation | No claim of D-MFPP superiority; tests signed cross-grid *matched-instance rank consistency* and gray/blur operator dependence |
| [17], D-CRISP | Hybrid random and segmentation-derived perturbations for multiscale object-detector explanations | Does not propose or benchmark a hybrid explainer; quantifies agreement of fixed-detector response maps across two regular-grid resolutions and fill operators |
| [18], IntegraXAI | Instance-specific heatmaps integrated with semantic concept attribution and Sobol sensitivity analysis | No concept discovery or cross-architecture comparison; examines spatial consistency for one fixed RF-DETR checkpoint |
| [16], BODEM | Hierarchical coarse-to-fine random masking for black-box object-detection explanations | Does not introduce a hierarchical masking method; evaluates target-matched rank agreement between fixed 8×8 and 4×4 perturbation maps |
| [19] | Detection-loss-based perturbation importance score and deletion analysis; identifies masking-parameter and upsampling sensitivity | Does not propose a new detection-loss score; measures descriptive cross-grid spatial rank agreement and fill-operator dependence |
| Present study (V34A/V38-B) | Frozen 10-target exploratory study plus separate 48-target extension | Primary descriptive endpoint: 16-region signed-density rank agreement, three undefined maps retained, and prespecified operator/random-order controls |

*Table 1. Conservative scope comparison based on bibliographic records and publicly indexed abstracts for [1]–[4]; it is not a full-text or dataset-level audit and is not a direct performance benchmark.*

The present study uses an existing author-curated Y-PPE research resource and an unchanged hosted RF-DETR Small checkpoint. The corpus inventory and current analysis inputs are documented in the study's own archived manifests and audit records; detailed historical performance values or collection procedures from [1] or [4] are not repeated here because the complete proceedings texts were not part of this reference audit. The present 459-image current-reference evaluation and target-matched cross-grid perturbation analyses are reported as distinct, development-exposed diagnostic endpoints, not as a new dataset, a new training result, or an independent-site validation. This distinction does not itself establish image-reuse permissions, data ownership, or authorship rights.

The study addresses the following empirical question: **When the detector, target instances and source images remain fixed, how consistent are target-matched occlusion-response rankings at 8×8 versus 4×4 spatial resolutions?** An exploratory study with fixed targets and a larger, subsequently prespecified diagnostic extension are reported separately because their source selection and image transport differ. We combine a current-reference detection audit with instance-matched perturbation curves, exact spatial registration and perturbation-operator controls. Our contributions are:

1. An auditable 459-image current-label object-detection evaluation of the unchanged 17-class model, including predeclared metadata-risk cohort sensitivities.
2. A frozen-target, black-box perturbation protocol and numerical AUC checks for ten selected detections with explicit random and inverse ordering comparators, including null/ambiguous-target handling.
3. Exact-pixel alignment of paired 8×8 and 4×4 sensitivity maps, producing signed, area-normalized rank correlations and top-region agreement with reproducible image-derived figures.
4. A separately frozen 48-target, 24-image diagnostic extension with image-balanced resampling uncertainty, ten seeded random-rank baselines, two occlusion-fill operators, explicit missing-result accounting and a predefined 6,000-call limit.

These contributions concern detector behavior under specified perturbations. They do **not** demonstrate that the explanation is a causal mask, that a PPE object belongs to a given person, that a worker is compliant, or that an intervention reduces occupational risk.

## 2. Materials and methods

### 2.1. Data and fixed detector

The author-curated source corpus has 2,327 images and 16,520 object annotations, while its Clean17 research derivative has 2,288 images. The study uses the existing 17-class RF-DETR Small checkpoint (Roboflow identifier `altayyar-0oflt-lafos-qqauz/2`) without updating parameters, classes or annotation files. Earlier detector benchmark results are background rather than new outcomes. The study's present original-source validation cohort is formed from 459 identified images with 3,471 contemporary author-curated ground-truth objects. The reference annotations were curated by one annotator and may include labels initially generated with model assistance.

All image/annotation splits and the protected Test boundary were preserved. The current Validation cohort originates from data exposed to earlier model-development activity and may contain source-family relationships across splits. Accordingly, metrics are **internal object-level diagnostic evaluations**, not evidence of independent construction-site generalization.

### 2.2. Detection endpoint and sensitivity cohorts

Inference was performed on the 459 original-source images using the unchanged hosted model at confidence threshold 0.20 and provider overlap setting 0.50. Predictions were mapped to original image coordinates and matched greedily, in descending confidence order with deterministic tie-breaks, to the highest-IoU *unused reference box of the same class* at IoU ≥0.50. Unmatched predictions and annotations were counted as false positives and false negatives, respectively. Precision, recall and F1 use pooled box counts, not per-image averages. With TP, FP and FN denoting true positives, false positives and false negatives, respectively, the pooled metrics are

$$
P=\frac{TP}{TP+FP}.\qquad (1)
$$

$$
R=\frac{TP}{TP+FN}.\qquad (2)
$$

$$
F_1=\frac{2PR}{P+R}=\frac{2TP}{2TP+FP+FN}.\qquad (3)
$$

We separately report M0 (all 459), M1 (448, removing an initial source-risk subset) and M2 (367, removing additional metadata flags). M2 should not be interpreted as independently verified to be free of data leakage.

### 2.3. Frozen target selection for perturbation tests

The perturbation programme used ten prespecified target detections in eight original images (four Train and four Valid), all previously exposed during model development. Two images contribute more than one target. The targeted instance was matched after each perturbation to its original bounding box by same class and IoU ≥0.50; absent matches received zero score under the frozen convention. Ambiguous same-class matches with similar IoUs were flagged and left undefined. The original threshold and overlap settings remained fixed. Target responses cannot be treated as independent site-level observations.

A5 and A6 are target-selection strategies: each selected eight target slots, **six of which are the same physical target detections**; the remaining two in each arm differ. Their selected-slot averages therefore cannot be treated as paired randomized intervention effects or as a fair global algorithm comparison.

### 2.4. Single-step target perturbation

Under the archived Gaussian experiment, a target-box blur was compared with its unperturbed baseline, plus a prespecified control box where available. In a separate black-fill experiment, the target region was removed from the original image or alone retained against a black background. The latter is a *single-step sufficiency* probe and not a progressive insertion-AUC experiment. The original model was never retrained and no Test split was used in these tests.

### 2.5. 8×8 cell occlusion and progressive deletion/insertion

An 8×8 grid was formed over each original source image, with exact floor-derived pixel bounds. Each cell was replaced individually by neutral gray RGB(127,127,127), and detector outputs were shared among targets within an image. Target sensitivity was computed as unperturbed confidence minus matched perturbed target confidence. Values could be negative and were not set to zero for spatial analysis.

For each rankable target, the grid cell order was (i) descending observed sensitivity, (ii) one reproducible SHA-256-target-ID-seeded random permutation and (iii) the inverse-sensitivity ranking. Deletion successively replaced image areas with a Gaussian-blurred version; insertion progressively restored original pixels into the blurred image. Both directions were evaluated at eleven cumulative points (0–100% of cells). The score was normalized by the target's unperturbed confidence and clipped to [0,1] according to the frozen curve protocol; trapezoidal AUC used *actual pixel-area fractions*, not nominal fractions. Lower deletion AUC and higher insertion AUC were defined as favorable *perturbation responses*, not verified explanation truth.

The archived 8×8 accounting records 1,068 model calls: eight original baselines, eight blurred endpoints, 512 image-cell calls and 540 intermediate progressive-curve calls. The 512 cell calls yielded 640 target-cell records because multiple targets share images. All ten maps were rankable and all 60 planned AUCs were available.

### 2.6. Paired 4×4 robustness and spatial registration

The exact ten targets and eight source-image identities were reused for a 4×4 analysis without resampling targets or repeating original baselines. This follow-up used 496 hosted detector calls (eight new blur endpoints, 128 cell calls, 360 intermediate curve calls). It generated 40 curves (saliency and seeded-random order, each in deletion and insertion directions); 39 AUCs were valid. A target's 4×4 saliency-deletion curve was invalidated by an ambiguous match at the second deletion point, and its AUC was left **null**, not imputed.

Each 4×4 region was matched by exact pixel coordinates to the corresponding four 8×8 subregions. Signed score drop was divided by its cell's original-image pixel-area fraction. The four fine values were pooled as an area-weighted mean and compared with the directly occluded coarse region's normalized value. Over the sixteen aligned regions per target, Spearman ρ [22] (average ranks for ties), Kendall τ-b [25] (tie-aware) and overlap of the four top-ranked regions were computed. Ties in the top-four ranking were resolved in row-major order; negative sensitivities remained in the comparisons. Spatial coefficients are descriptive summaries on dependent cells and targets; no cell-level independence test was performed.

### 2.7. Auditing, compute accounting and reporting

The numerical archives include fixed target IDs, per-image source identity records, per-region score records, trapezoidal curve points and summary calculations. The V38-B extension additionally preserved new source-raw and EXIF-canonical RGB fingerprints; original historical V26 raw-byte hashes were not available for retrospective byte equality. Independent checking scripts reproduced target identifiers, AUCs, cell-area geometry and rank coefficients. This establishes **numeric reproducibility of the saved experiment**, not independent verification of photographic publication rights, person–PPE relationships, or causal explanations. Hosted API round-trip time includes service and network overhead and is not presented as detector-only runtime, energy use or carbon emissions.

OpenAI ChatGPT (OpenAI) assisted with research-code drafting and refinement, reproducibility checks, literature organization and reference checking, data-derived plotting-script preparation, and manuscript organization and language drafting/editing. The exact model-version identifiers for some historical code and manuscript sessions were not consistently retained in the project record; the Figure 4 caption identifies GPT-6.2 for the explanatory schematic. The numerical analyses use Python, NumPy and SciPy, the inference runner uses Pillow for image handling, and the plots are rendered with Matplotlib from archived numerical values. The executable scripts, inputs, deterministic selection and random-seed conventions—not chatbot output—define the numerical reproduction procedure. ChatGPT did not generate or alter primary research photographs or numerical measurements. The author remains responsible for independently checking all code, sources, analysis, interpretation and final manuscript content.

### 2.8. Prespecified V38-B diagnostic extension and perturbation-operator control

Following the exploratory experiment, a separate V38-B protocol was specified and fixed before additional model calls. Archived predictions and same-class current-author annotations from 459 original-source Validation records were screened using baseline confidence ≥0.55, box width/height ≥16 pixels, relative area ≥0.03%, and class-exact IoU ≥0.50. A deterministic selection algorithm using hash-based tie-breaking chose **48 exact detection IDs in 24 distinct source images** (two different PPE categories per image) from an eligible pool, covering **11 categories** with four or five selected targets per category. Targets previously used in the exploratory V30 cohort or flagged V23 pilot were excluded from this extension. Selection was conditional on the earlier detector outputs and was not independent sampling; all 24 images were development-exposed Validation, and field-site-family independence is unverified. The frozen selection record identified 225 eligible source images among the 459 historical Validation records after screening and exclusions, including minimum image dimensions of 320 pixels in width and 240 pixels in height. The 48 selected archived V26 baseline confidences ranged from 0.5959 to 0.9325 (median 0.8463), and their class-exact reference IoUs ranged from 0.5267 to 0.9464 (median 0.7889). These are eligibility descriptors, not new inference results. The estimand is conditional on eligible, correctly matched detections; it excludes false negatives, unmatched false positives and subthreshold or undersized candidates, and is not a representative estimate of explanation reliability across all PPE detection outcomes.

The same unchanged hosted RF-DETR Small checkpoint and confidence/overlap settings (0.20/0.50) were used. Matching required the original class and box intersection over union (IoU) of at least 0.50; when the two best eligible IoUs differed by at most 0.03, the match was classified as ambiguous. The frozen baseline check rejected confidence drift greater than 0.08 relative to the archived V26 target, rather than widening thresholds. Original image identity was checked against new raw and orientation-corrected RGB hashes, with EXIF orientation applied before constructing pixel masks; one image required orientation correction. All baseline, perturbed, and progressively modified images in the extension were transmitted as JPEG at quality 95 with 4:4:4 chroma sampling, rather than in the earlier PNG format. This fixed lossy wire format was recorded before live execution after an unperturbed PNG size-limit preflight. Because image encoding and sample selection differed, historical V34 and prospective V38-B estimates are **not pooled or interpreted as paired improvements**.

Each of the 24 images underwent 64 separate one-cell occlusions on the 8×8 grid and 16 on the 4×4 grid, using neutral gray (RGB 127). Inference outputs were shared across the two targets in each image; these repeated observations are not statistically independent. Response was original matched-target confidence minus perturbed matched-target confidence; negative changes were retained. Absent target matches were zero-scored under the frozen convention; ambiguous same-class matches were marked undefined rather than imputed. A zero target score denotes the absence of a qualifying matched detection under the fixed inference-output and IoU thresholds. It does not necessarily indicate a zero internal model response or complete absence of visual evidence for the target. For each coarse region, we compared the directly measured coarse signed response divided by the region's exact pixel-area fraction with the **sum of the four corresponding fine-cell signed responses divided by that same coarse-region area fraction**. This sum-of-responses analysis preserves the V34A normalized-density convention; it must not be interpreted as physical equivalence of single-cell and joint multi-cell occlusion. Tie-aware Spearman rho and Kendall tau-b used sixteen registered regions per target; deterministic row-major tie-breaking defined overlap of the top four signed-density regions.


For implementation, let $s_0(t)$ for the baseline target-matched score and $s_{c}^{(g)}(t)$ for its score after individually occluding cell $c$ of grid $g$. The signed response is

$$
\Delta^{(g)}_{c}(t)=s_0(t)-s^{(g)}_{c}(t).\qquad (4)
$$

If $a_c$ is the exact coarse-cell pixel count and $a_{\mathrm{img}}$ is image pixel count, define $A_c=a_c/a_{\mathrm{img}}$. A coarse 4×4 region $c$ corresponds to a set $\mathcal C(c)$ of four exactly registered 8×8 cells. The *two distinct measurements* compared are

$$
S^{(4)}_c(t)=\frac{\Delta^{(4)}_c(t)}{A_c}.\qquad (5)
$$

$$
S^{(8\to4)}_c(t)=\frac{\sum_{j\in\mathcal C(c)}\Delta^{(8)}_j(t)}{A_c}.\qquad (6)
$$

The second expression equals the area-weighted average of fine-cell density values when child-cell areas partition the coarse area exactly; it is **not** a physically equivalent joint four-cell perturbation. Sixteen signed region pairs per target are ranked using average ranks for ties; Spearman rho, Kendall tau-b and top-four overlap quantify this *conditional perturbation-response agreement*. Missing/ambiguous matched target scores remain undefined. Coarse occlusion may induce nonlinear response interactions that no algebraic area normalization removes.

For a prespecified set of **12 targets from 12 different images**, 8×8 deletion and insertion orders included sensitivity sorting and ten SHA-256-seeded random permutations per target. A 4×4 sensitivity order was also tested. Eleven equally spaced cumulative percentages produced area-aware AUC, where **lower deletion and higher insertion AUC** are favorable *within-protocol* responses. Endpoints were shared, and each sequence used nine intermediate hosted calls. A target was not replaced after any map or matching failure. On a separate fixed subset of eight images (16 selected targets), one-cell occlusions were repeated with Gaussian-blurred fill (Gaussian radius in pixels: max(3, round(0.01 × min(image width, image height), 3)), shared across both grids); gray-fill versus blur-fill comparisons were reported only when **both** paired maps were valid.

A journaled one-time executor recorded the model attempt index on disk **before** each remote call, used a single HTTPS request without automatic retries, and enforced a hard upper bound of 6,000 attempted calls. All 4,984 recorded attempts succeeded; request accounting, 48 frozen IDs and all intermediate outputs were independently rechecked against the immutable stored ledger. The prespecified primary summary was the equal-image mean Spearman correlation; the target-weighted mean was also reported. Descriptive uncertainty was summarized using 5,000 deterministic bootstrap resamples of **image-level averages**, rather than treating the two targets or sixteen regions per image as independent sampling units. Resulting percentile ranges are **descriptive within a purposively selected, development-exposed cohort**, not independent-site population confidence intervals. The analysis has 24 image clusters, 48 selected target instances and repeated within-target perturbation records; the 4,984 hosted requests measure computation, not independent statistical observations. Sample size was fixed by the purposive diagnostic design and call budget, not a formal population power calculation. No population-level significance test or generalization claim is made. As a secondary mathematical sensitivity analysis, let V denote estimable targets, N=48 the frozen denominator, and m=3 the undefined coefficients. If each undefined coefficient could be assigned any hypothetical value in [−1,1], the target-weighted mean of the completed set is bounded by

$$
\bar{\rho}_{\min}=\frac{\sum_{i\in V}\rho_i-m}{N},\qquad
\bar{\rho}_{\max}=\frac{\sum_{i\in V}\rho_i+m}{N}.\qquad (7)
$$

These are range-based hypothetical completion bounds for the target-weighted mean only, not a confidence interval, imputation, proof that a coefficient exists for an ambiguous map, or a replacement for the primary equal-image analysis.

## 3. Results

### 3.1. Detection evaluation on original-source validation images

All 459 image IDs and inference records were successfully joined to the current reference. The detector produced 4,103 boxes against 3,471 annotations, resulting in 3,297 true positives, 806 false positives and 174 false negatives on the M0 cohort. The complete 17-class distribution and the original per-image matching ledger are archived in the reproducibility material; Table 2 summarizes the three evaluated cohorts.

| Cohort | Study size | TP / FP / FN | Micro precision / recall / F1 |
|:--|:--|:--|:--|
| M0 | 459 images; 3,471 GT; 4,103 predictions | 3,297 / 806 / 174 | 0.8036 / 0.9499 / 0.8706 |
| M1 | 448 images; 3,433 GT; 4,063 predictions | 3,261 / 802 / 172 | 0.8026 / 0.9499 / 0.8701 |
| M2 | 367 images; 3,049 GT; 3,618 predictions | 2,894 / 724 / 155 | 0.7999 / 0.9492 / 0.8682 |

*Table 2. Prespecified current-source Validation cohorts and class-exact IoU≥0.50 results. M1 and M2 are metadata-based sensitivity groups, not independently acquired test cohorts.*

The small differences among the cohort estimates indicate limited sensitivity to the specified filtering rules; it does not prove that scene-level dependence or model-development exposure is absent. Supplementary File S2 reports all 17 M0 classes: the unweighted macro-F1 recalculated from the exact class counts is 0.8678, with individual F1 values spanning 0.7763 (No Safety Boots) to 0.9378 (Hard Hat). The No Safety Boots category has precision 0.6746 and recall 0.9140; No Gloves has precision 0.7281 and recall 0.9390. These differences highlight class-specific limitations of visual screening. The negative-category labels are annotation categories, not person-specific violations; neither false-positive nor false-negative boxes can be translated directly into false safety alerts or missed worker violations.

### 3.2. Single-step perturbation responses

Gaussian blur of the ten frozen target boxes led to loss of the matched target in **9/10** cases under the frozen class/IoU matching rule. Black-fill target-box deletion led to **10/10** losses, while target-only insertion retained the matched detection in **7/10** cases. The other three insertion failures involved the three smallest target boxes, but the sample is too small to establish a general causal relationship with object size. These probes quantify sensitivity of selected detector outputs, not occupation-specific risk or visual explanation correctness.

### 3.3. Progressive deletion/insertion results and random comparator

The 8×8 experiment yielded ten rankable maps and 60 valid eleven-point progressive curves. Aggregate arm-selected AUCs appear in Table 3.

| Arm (eight target slots) | Deletion AUC (saliency / random) ↓ | Insertion AUC (saliency / random) ↑ | Favorable saliency slots (D / I) |
|:--|:--|:--|:--|
| A5 | 0.496288 / 0.635836 | 0.944195 / 0.800164 | 6/8 / 8/8 |
| A6 | 0.397182 / 0.619275 | 0.871354 / 0.752773 | 7/8 / 7/8 |

*Table 3. Descriptive target-selection-arm AUCs. The six common targets are reused, so arm means do not identify selection-policy superiority.*

Across the ten **unique** targets, the sensitivity-ranked order yielded more favorable AUCs than the single fixed random order for **8/10 deletion targets** (one tie and one unfavorable) and **9/10 insertion targets**. These observed favorable directions do **not** justify a claim of superiority to a distribution of random baselines, to other attribution methods or to actual human explanations. The inverse ordering is deterministically related to the sensitivity order and is not an independent comparator. The overlap of target IDs between A5 and A6 and the heterogeneity of deletion/insertion directions prevent identification of one superior selective strategy.

### 3.4. Repeating target perturbations at 4×4 resolution

All ten targets produced rankable 4×4 maps. Of 40 planned curves, 39 AUCs were valid; one ambiguous saliency-deletion target was not scored. The sensitivity-ranked order yielded more favorable AUCs than its single seeded-random comparator in **8/9 scorable deletion cases** and **10/10 insertion cases**. The saliency-minus-random advantage changed direction between spatial resolutions for three of nine deletion comparisons and one of ten insertion comparisons. The signed 4×4-minus-8×8 saliency AUC difference was mean −0.021799 for the nine valid deletion pairs, and mean −0.017560 for ten insertion pairs. These results indicate direction-dependent perturbation-response consistency, not invariant causal explanation performance.

### 3.5. Direct 8×8-to-4×4 spatial alignment

All ten exact-target map pairs passed identity, area partition and value-conservation checks. Each comparison was made over sixteen registered coarse regions, using both directly computed coarse sensitivity and the area-weighted 8×8 sensitivity aggregation (Table 4).

| Target-level spatial summary | Value |
|:--|--:|
| Number of frozen targets / original images | 10 / 8 |
| Mean Spearman ρ | 0.5416 |
| Median Spearman ρ | 0.5656 |
| Range of Spearman ρ | 0.2295–0.6794 |
| Mean Kendall τ-b | 0.4239 |
| Median Kendall τ-b | 0.4384 |
| Mean top-four region overlap | 2.6 of 4 = 65% |
| Targets with 3/4 overlap | 8 |
| Targets with 2/4 overlap | 1 |
| Targets with 0/4 overlap | 1 |

*Table 4. Exact-pixel aligned map agreement; values are descriptive, with no independent-site statistical inference.*

Figure 1 summarizes the ten historical target comparisons. The most discrepant target, historical target H04 (Face Masks), had approximately ρ=0.2295, τ-b=0.1514 and **zero** shared top-four regions. The nonzero mean correlation therefore does not support treating the 8×8 and 4×4 explanations as spatially interchangeable.

![Figure 1. Target-level Spearman ρ, Kendall τ-b and overlap of the four highest signed-sensitivity regions when the same original detections are analyzed at 8×8 and 4×4 resolution. Map values are derived from archived score-drop ledgers, not human-labeled attribution ground truth. Ten corresponding paired heatmaps are available as Supplementary Figures S1–S10.](../results-in-engineering/artwork-publication/r5/Figure_1.pdf)

### 3.6. Enlarged 48-target diagnostic extension (V38-B)

The one-time prospective extension completed **24/24 images and 48/48 fixed targets**, under the original detector checkpoint, with **4,984 successful hosted inference requests** and no provider failures, retraining or Test access. All image IDs, target IDs and the sequential write-ahead call ledger were independently checked. Three target maps contained ambiguous same-class matching regions; **45/48** yielded estimable paired spatial statistics. The missing rank coefficients were not imputed as zero, and the targets were not replaced. Table 5 summarizes the extension endpoints.

| V38-B endpoint | Result | Denominator / interpretation |
|:--|--:|:--|
| Frozen image / target set | 24 images / 48 targets | All retained, development-exposed Valid |
| Rankable cross-resolution target maps | 45 | 3/48 undefined for ambiguous regions |
| Target-weighted mean Spearman rho | **0.6490** | 45 estimable targets |
| Image-balanced mean Spearman rho | **0.6508** | 24 image-level aggregates |
| Exploratory 95% image-resampling interval for rho | **0.595–0.704** | 5,000 resamples; descriptive, not site-population CI |
| Target-weighted mean Kendall tau-b | **0.5197** | 45 estimable targets |
| Mean top-four overlap | **2.667 of 4 (66.67%)** | 45 estimable targets |
| Zero top-four overlap | **0** | Within the 45 estimable extension targets only |
| Successful hosted model attempts | **4,984/4,984** | Author-approved hard ceiling 6,000 |

*Table 5. Independent analysis of frozen V38-B execution. The 48-target selected cohort and the earlier ten-target cohort use different image selections and transport encodings; values are not combined. Missing coefficients remain null.*

The three non-estimable target maps came from the categories **No Safety Vest** (one ambiguous 8×8 response), **Safety Vests** (four ambiguous 8×8 and four ambiguous 4×4 responses), and **Hard Hat** (two ambiguous responses at each grid). The targets were prespecified in the selection manifest and their exclusion from numeric rank averaging is a consequence of the matching protocol, not a discretionary image removal. Individual target rows, ambiguity statuses and original exact match data remain available in the numeric supplement. Figure 2 displays the extension's descriptive target and category distributions.

**Distributional and clustered sensitivity check.** Across the 45 valid rho values, the median was **0.6873**, with Q1–Q3 **0.5147–0.8118**, observed range **−0.0176–0.9265**, and **11/45 values <0.50** (descriptive threshold, not a prespecified failure rule). The unweighted mean recomputed after excluding each source image in turn (all targets from that image) ranged from **0.6410 to 0.6649** over 24 iterations. This leave-one-image-out range assesses the influence of individual selected images; it is **not** a confidence interval for new project sites. The three non-estimable map pairs may reflect nonrandom missingness, so the reported 45-target mean applies conditionally to cases with identifiable target responses. Applying Eq. (7) to all 48 frozen targets yields hypothetical completion bounds **0.5459–0.6709** using the unrounded 45-target mean (0.6489788814589973). The primary reported estimates and undefined statuses remain unchanged. The bounds do not establish a population interval or resolve target identity.

![Figure 2. Cross-resolution signed-density rank agreement for 45 estimable detections in the 48-target development-exposed Validation extension. The distribution and category summaries are descriptive. Three ambiguity-flagged detections (T05, T30 and T47) remain in the study denominator; crosses in the separate undefined-status strip are not numerical correlation values. Class bars show observed ranges, not confidence intervals.](../results-in-engineering/artwork-publication/r5/Figure_2.pdf)

The archived gray-fill map records contain 45 LOST target-cell outcomes among 3,072 fine-grid records (1.46%) and 52 among 768 coarse-grid records (6.77%); ambiguous outcomes numbered 7 and 6, respectively. These are dependent target-cell records (48 targets × 64 or 16 cells), not independent trials or counts of distinct images. The contrast is descriptive: the larger coarse masks and fixed output and matching thresholds may jointly influence the frequency of non-matches. The comparison cannot isolate threshold effects from changes in detector response.

### 3.8. Exploratory raw-score non-additivity residual

A post hoc analysis of the archived perturbation responses examined whether the score drop from masking a coarse 4×4 region equalled the sum of the score drops from masking its four corresponding fine 8×8 child regions. For each coarse region, the signed residual was defined as the coarse-region score drop minus the sum of the four child-cell score drops; target-level mean absolute error (MAE) was then averaged over the 16 aligned regions. This raw-score-scale diagnostic was evaluated for 45 gray-fill targets (720 regions) and 15 blur-fill targets (240 regions), with 14 targets paired across the same eight images.

The mean target MAE was 0.02379 for gray fill and 0.01635 for blur fill in their respective available sets. In the 14 paired targets, mean MAE was 0.01833 for gray fill and 0.01551 for blur fill; the mean paired difference (blur minus gray) was −0.00283, with an image-block bootstrap interval of −0.01774 to 0.00619 (5,000 resamples; seed 426301). The interval includes zero. Opposite signs between coarse and summed fine responses occurred in 169/720 gray-fill regions and 69/240 blur-fill regions when both responses were nonzero; using the additional absolute-response threshold of 0.01, the corresponding counts were 20/176 and 7/53. These are descriptive sensitivity summaries, not independent cell-level tests.

This analysis is post hoc and secondary. The residual is measured on the raw score scale, not the area-normalized density scale, and compares a single coarse-region perturbation with the sum of four separate child-cell perturbations. It is therefore a joint-versus-singleton response discrepancy conditional on the detector outputs, matching rules and perturbation protocol—not a causal interaction decomposition or a test of additive feature contributions. The smaller unpaired blur-fill MAE cannot establish that blur is preferable; response amplitude can mechanically affect absolute residual magnitude. The paired comparison is also inconclusive at the image-block bootstrap level. Full denominators, matching-only sensitivity and sign summaries are reported in Supplementary File S2.

### 3.7. Fixed alternative-occlusion and repeated-random controls

Among the eight prespecified blur-fill images (16 targets), 15 yielded estimable blur-fill map correlations, and 14 yielded estimable correlations under both fill operators. In these 14 *paired* cases, the mean rho was **0.6943** under neutral gray occlusion versus **0.4811** under Gaussian-blur fill, giving a descriptive mean paired difference (blur minus gray) of **−0.2132**; ten of the fourteen paired values were lower under blur fill and four higher. The unpaired 15-target blur-fill mean was 0.5088 and should **not** be subtracted from the 45-target gray-fill mean. This sensitivity to the replacement operator is a measured methodological limitation, not an alternative-explainer benchmark.

**Paired-operator distribution.** In these 14 valid paired targets spanning eight images, the median within-target change (blur rho minus gray rho) was **−0.1765**. Recomputing the paired mean after removing all observations from one image at a time produced **−0.2480 to −0.1787** across the eight image-cluster deletions; this is descriptive sensitivity analysis, not an external-project confidence interval. Image clustering and the different valid denominators for 14 paired, 15 blur-valid and 45 overall gray-valid targets are retained.

One of the twelve prespecified progressive-curve targets could not proceed because its 8×8 map contained an ambiguous region; **eleven targets** yielded **264/264 numerically valid** AUC curves (11 targets × 24 curves). In these eleven targets, the sensitivity-ranked sequence had more favorable deletion AUC than the *mean of ten seeded random orders* for 11/11 targets, and more favorable insertion AUC for 11/11. The mean saliency-minus-random-mean AUC difference was **−0.4084 for deletion** (lower is favorable) and **+0.3720 for insertion** (higher is favorable). These comparisons use related perturbations to construct and evaluate the ranking, so they do not establish an independent attribution-faithfulness benchmark or superiority to a published XAI algorithm. Table 6 summarizes the operator and random-order controls; Figure 3 displays the paired operator coefficients and curve contrasts.

| V38-B control / outcome | Result | Relevant denominator |
|:--|:--|:--|
| Valid gray/blur paired map rankings | 14 / 16 | Eight selected images, two targets each |
| Paired mean rho, gray → blur | 0.6943 → 0.4811 | Same 14 targets |
| Paired mean rho difference, blur − gray | −0.2132 | Descriptive; no causal attribution |
| Targets with lower rho under blur | 10 / 14 | Four targets increased |
| Valid progressive-curve target sets | 11 / 12 | One blocked, not substituted |
| Valid deletion/insertion AUC curves | 264 / 264 run | 24 sequences × 11 targets |
| Saliency favorable to mean of ten random orders | 11/11 deletion; 11/11 insertion | AUCs on the same frozen target set |
| Mean AUC difference, saliency − random mean | −0.4084 deletion; +0.3720 insertion | Favorable direction differs |

*Table 6. Operator-ablation and repeated random-order diagnostics. These are perturbation-protocol measurements with dependence between a ranking and its measurement; no claim of causal saliency correctness or method-wide superiority follows.*

![Figure 3. Paired Gaussian-blur versus neutral-gray cross-grid Spearman agreement for 14 valid paired operator checks (left; dashed line denotes equality) and saliency minus the mean of ten seeded random AUCs for 11 scorable targets in deletion and insertion directions (right). A lower deletion AUC and higher insertion AUC are favorable under this protocol. Descriptive patterns do not establish independent attribution correctness.](../results-in-engineering/artwork-publication/r5/Figure_3.pdf)

**Retrospective deletion-curve audit.** We conducted an additional retrospective audit of the archived progressive perturbation responses. All 264 stored AUC values were recomputed from the archived response records for 11 evaluable targets in 11 images; one of the 12 intended targets was blocked. For 10 of the 11 evaluable targets, both fine- and coarse-grid saliency deletion lost the matched detection at the first nonzero modification fraction, with the operational score remaining zero at every subsequent point. Consequently, the corresponding deletion AUCs were determined by the first sampled modification fraction and trapezoidal interpolation. This sampling-dependent floor limits discrimination between rankings that induce early detection loss. It does not establish causal localization accuracy.

## 4. Discussion

### 4.1. Engineering value of the measured evidence

The study's engineering contribution is not a new PPE detector architecture. It is a reproducible evaluation demonstrating why a single visually plausible heatmap may be insufficient evidence for the reliability of a deployed computer-vision screening result. Even when the detector and target are unchanged, the occlusion granularity affects local evidence rankings. The initial ten-target cohort's 65% mean top-four overlap is informative as a descriptive test of sensitivity, but zero overlap for an individual target illustrates how a reviewer could be directed to different image regions.

The object-level F1 of 0.8706 characterizes performance against the **current** annotated reference at a fixed box-matching rule. It cannot be equated to worker-level compliance accuracy, an externally validated safety-effectiveness measure or the historical published Roboflow mAP benchmark. The current annotations are single-curator and the original validation sources are not proven acquisition independent, limiting conclusions about generalization.

The historical experiment used one frozen random ordering per target; the subsequent V38-B extension used **ten frozen random orders** for each of eleven scorable targets. In each cohort, the ranked response is measured with the same perturbation mechanism that helped construct that ranking. Favorable deletion/insertion AUCs are therefore *within-protocol response diagnostics*, not independent explanation ground truth, verified causal reliance, or a head-to-head comparison against D-MFPP/D-RISE. Ambiguous target matches were retained as missing endpoints. In the extension, both grid-specific sensitivity-ranked deletion curves reached the discrete sampling floor for ten of eleven evaluable targets. AUC therefore offers limited discrimination between rankings that induce operational detection loss by the first sampled nonzero modification fraction; the archived results do not distinguish what occurs before that point. Future studies should report first-loss area fractions and per-point matching status alongside AUC.

**Practical engineering interpretation (not a validated intervention).** A safety reviewer using a visual heatmap to prioritize human inspection should treat a change in high-ranked image regions across plausible grid/fill settings as a *stability warning*, rather than assuming one displayed map identifies a true failure cause. A conservative workflow would compare at least two perturbation settings, document changed regions, and defer any person-specific PPE compliance judgment to context-appropriate human/occupational review. Figure 4 places the measured cross-grid diagnostic within a proposed human-supervised inspection workflow. Ineligible, missing or ambiguous detections require further review rather than an inferred absence of PPE. For eligible detections, cross-grid and fill-operator agreement can be documented as a diagnostic signal, not a compliance clearance. No validated agreement cutoff or automated decision rule is proposed. All paths require a qualified human safety assessment of person–equipment association, task-specific requirements, visibility, site rules and equipment suitability before any intervention or clearance; this assessment was not tested. We have **not** measured how this proposed workflow affects inspection time, injury rates, acceptance decisions or site-level outcomes.

![](../results-in-engineering/artwork-publication/r5/Figure_4.pdf)

*Figure 4. Proposed human-supervised PPE inspection workflow showing the position of the studied target-matched map-consistency diagnostic. Conceptual illustration only; the complete workflow, decision thresholds, human-review performance and safety outcomes were not validated. Conceptual vector schematic prepared with OpenAI ChatGPT (GPT-6.2) assistance.*

### 4.2. What the larger extension adds—and does not prove

The 48-target extension increased the number of studied PPE classes, images and detection instances while retaining a fixed detector and explicit per-image score accounting. Among the 45 estimable maps, mean cross-grid Spearman rho was 0.6490 and top-four overlap was 66.7%; three prespecified targets were non-estimable after ambiguity detection. This provides broader descriptive coverage of resolution-dependent responses than the initial ten targets, but the apparent higher mean rho cannot be interpreted as an experimental improvement over V34. The sample, selected target distributions and JPEG compression protocol differ. The data do not establish independence across acquisition sites.

A separate post hoc raw-score residual analysis found that coarse-region score drops were not generally equal to the sum of their four fine-cell singleton score drops. This residual is an operational discrepancy between different perturbation configurations, not a causal interaction term or a decomposition of feature contributions. Its paired gray/blur mean difference was small and its image-block bootstrap interval included zero; consequently, it does not support selecting one fill operator or asserting an additive response model. We retain it as a secondary exploratory diagnostic rather than modifying the primary cross-resolution rank-agreement endpoint.

The matched operator comparison provides an additional caution: the gray-to-blur change decreased average cross-resolution rho by 0.2132 among 14 paired cases. Apparent spatial "stability" therefore depends on **how perturbations are inserted into an image**, not only on the grid size. Gaussian blur and gray replacement introduce different out-of-distribution image content and boundary artifacts. The paired differences motivate operator-robustness reporting rather than selecting a single attractive heatmap. The favorable AUC differences relative to random orders provide an internal check of the measured detector response; they are not proof that those regions are semantically or causally correct. The 24 selected images still share development exposure and may not represent independent construction sites.

### 4.3. Interpretation of the A5–A6 target-selection comparison

A5 and A6 each contain eight target slots, with **six identical target detections**. The observed arm-average differences therefore depend on which two arm-specific targets each selector includes. A5 has higher mean insertion AUC and A6 lower deletion AUC in 8×8, so neither strategy can be declared superior overall. The study did not include a worker-level intervention to assess false clearance, a controlled human-review trial, or an independent-site field deployment, so selective routing remains a framework hypothesis rather than a proven safety-improving policy.

### 4.4. Methodological boundaries and future tests

The original exploratory experiment was deliberately bounded to ten targets in eight images; V38-B expands diagnostic coverage to 48 prespecified detections in 24 development-exposed Validation images and adds ten random rankings and an operator control. Nevertheless, the study lacks a truly acquisition-independent site-level cohort, a human-labeled explanation-reference standard, a comparable D-RISE/D-MFPP runtime arm, an independent multimethod faithfulness experiment, and outcome-linked human safety verification. The 24-image bootstrap interval remains exploratory; the secondary missing-coefficient bounds are not a confidence interval. No formal power analysis was used for this purposive diagnostic experiment; a genuinely independent-source design with source-clustered uncertainty is still necessary for population generalization. Source-image permissions and identifiable-worker constraints may limit raw-image redistribution and must be disclosed without claiming rights not established by the author.

The study isolates grid resolution within a single fixed RF-DETR Small checkpoint, rather than estimating architecture-independent behavior. Its conclusions cannot be transferred to other checkpoints, YOLO detectors, deployment settings or resolutions without additional controlled tests. Only two grid sizes were evaluated; neither monotonicity across resolutions nor an optimal grid size is established. The observed cross-grid and gray/blur contrasts do not isolate JPEG compression effects, because the historical and extension cohorts also differ in selection. The progressive curves use a related perturbation mechanism to the one used to construct the sensitivity ranking, so their advantage over random orders is an internal response diagnostic rather than an independent faithfulness measure. No human explanation annotations or expert localization ground truth were collected; agreement between maps does not establish their correctness. A zero target score denotes the absence of a qualifying matched detection under the fixed inference-output and IoU thresholds. It does not necessarily indicate a zero internal model response or complete absence of visual evidence for the target. Threshold censoring, displacement or class changes, and provider output filtering may all contribute to LOST outcomes; the archived outputs cannot distinguish these mechanisms or recover below-threshold scores. A lower-threshold replay would require a prospectively controlled new experiment. The versioned hosted checkpoint identifier documents the model used, but neither downloadable weights nor immutable future availability of the provider endpoint, preprocessing or runtime is established. The archived numerical analysis can be repeated offline; end-to-end inference reproducibility remains conditional on access to the original model and environment.

The measured hosted request round-trip reflects networking and service overhead, not detector compute latency or electrical energy consumption. No worker-to-equipment association reference or task-specific PPE requirement was evaluated, and no safety outcome was measured. Accordingly, the study does not validate a real-time safety-enforcement system.

## 5. Conclusion

The unchanged 17-class PPE detector achieved micro-F1=0.8706 on 459 current-source, development-exposed Validation images at class-exact IoU≥0.50. The historical ten-target 8×8/4×4 study had mean Spearman ρ=0.5416 and 65% top-four overlap, including a zero-overlap target. A separately frozen 24-image, 48-target diagnostic extension yielded 45 estimable map pairs (mean Spearman ρ=0.6490; Kendall tau-b=0.5197; top-four overlap 66.7%) and retained three ambiguity-flagged, unscorable targets. In 14 paired cases, changing neutral-gray to blur-filled perturbations decreased the average cross-resolution rho by 0.2132, indicating **both spatial grid and occlusion operator dependence**. Eleven targets yielded favorable internal sensitivity-order versus ten-random AUC margins, but deletion-floor saturation in ten limits ranking discrimination; these outcomes are not an independent attribution-faithfulness benchmark. The estimates concern a selected set of qualifying detections, not missed objects or all detector outputs, and cannot be generalized across architectures or untested spatial resolutions. The study provides a reproducible quantitative assessment of conditional, target-specific sensitivity-map consistency; it does not demonstrate independent-site generalization, causal explanation validity, worker-level PPE compliance, or safety benefits.

## Declarations and availability

**Ethics and image governance.** This study is a retrospective computational analysis of the existing Y-PPE image corpus. The author reports that personally captured field photographs were originally collected during routine field monitoring in Yemeni development projects by the researcher in his professional occupational-safety role; no new participants were recruited, no additional photographs were collected, and no intervention was performed for the present study. The source study describes removal of geographic and personal metadata before analysis and frames the AI application as a proactive safety-management and decision-support tool rather than punitive surveillance. The author reports that individuals agreed to photography at the time of capture and that the relevant organizations permitted research use. Separate research-specific informed consent was not obtained. The source documentation reports alignment with Taiz University guidance for responsible research, but no formal ethics approval identifier or documented institutional waiver/exemption is available in the materials reviewed; no formal approval or exemption is therefore claimed. The M0 reference includes 31 annotations labelled Child across 22 images; these labels do not establish the number or verified ages of distinct individuals. Guardian permissions were not available where applicable. No raw photographs or potentially identifying source material are intended for public release; publication figures and shared outputs are to be restricted to non-identifying, rights-cleared derived material. Earlier corpus documentation identifies selected open-source imagery; no ownership of third-party photographs is asserted. [RELEASE GATE: source-specific rights, applicable ethical requirements and actual release contents remain to be resolved; no institutional approval or waiver is inferred.]

**Funding:** This research was self-funded by the author and received no specific research grant. Hosted inference used the author's Roboflow Research Plan, which included 50 monthly credits as non-cash computational/platform support. The author confirms that Roboflow had no role in study design, analysis or the decision to publish, beyond providing its platform and credits.

**Declaration of competing interests:** The author declares no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper. The non-cash Roboflow Research Plan support is disclosed in the funding statement and must also be entered in the publisher's declaration-of-interests workflow as applicable.

**Author contributions (CRediT):** Ezzaldeen Al-Tayar: Conceptualization, Data curation, Formal analysis, Investigation, Methodology, Software, Validation, Visualization, Resources, Project administration, Writing – original draft, Writing – review & editing.

**Data availability:** The *PPE Cross-Resolution Reproducibility Archive*, version 2, is publicly recorded in Zenodo (https://doi.org/10.5281/zenodo.25508469) [24]. The version-specific v2 record identifies the deposited archive as `PPE_Cross_Resolution_v2.zip`. The author-provided Zenodo record capture lists the archive size as 778.5 kB and MD5 `192b56d3c3f439e77a58fe90e3d3898b`; the separately audited archive matches that MD5 and displayed size, and all 43 payload files match the archive's SHA-256 manifest. Offline reproduction scripts for the archived numerical summaries and diagnostic checks completed successfully. The deposit excludes original photographs and source-identifying records. The record specifies MIT for original analysis code and CC BY 4.0 only for eligible derived numerical data; third-party materials, figures and accompanying prose are not automatically covered. The v1 version remains available at https://doi.org/10.5281/zenodo.24489644; v2 is cited here because it includes the updated diagnostic archive. These checks establish archive integrity and reproducibility of the included derived records, not rights to redistribute source photographs or a guarantee of independent hosted-inference replay.

**Code availability:** Analysis scripts, documentation, dependency information and derived numerical records are included in the version 2 Zenodo archive [24]. The archive's offline reproduction and diagnostic scripts were executed successfully against the archived files. This reproduces the archived derived analyses and does not reproduce hosted detector inference. The unchanged detector checkpoint was accessed through Roboflow; its original weights and offline inference equivalence are not distributed with the archive. The MIT license applies only to original analysis code that the author is entitled to license; third-party assets and detector weights are excluded.

**Prior dissemination and originality:** The four related 2025/2026 conference publications are disclosed and cited as related work [1]–[4]. The comparison in this manuscript is intentionally limited to their bibliographic records and publicly indexed abstracts; it does not claim full-text verification or a dataset-level overlap audit. This article reports current-reference object-detection auditing and cross-resolution perturbation measurements, not a new detector-training or dataset-development claim. The sole author confirms that no other researcher contributed to this particular article at a level requiring authorship, that the author has rights to reuse shared research resources, that there are no other related publications known to the author, and that the current cross-grid results have not previously been published as a research article. The derived reproducibility materials have been made available through the documented Zenodo deposit. The manuscript was previously submitted to Results in Engineering and transferred to Array. Current exclusive consideration must be confirmed before approval of the transferred submission. All four prior extracted texts were screened against the earlier V40 working manuscript for exact contiguous text matches of at least 12 normalized words (excluding current bibliography); none were detected in that limited screening. [FINAL CHECK REQUIRED: complete figure reuse/provenance and final text review; this limited extracted-text screen is not a plagiarism certificate or independent proof of resource rights.]

## Supplementary material

Supplementary File S1 preserves the **historical** ten-target signed-sensitivity alignments and ten data-derived paired-grid maps (Figures S1–S10). **Supplementary File S2** summarizes the separately frozen 48-target extension, the three ambiguous-map outcomes, 11-class subgroups, 14 matched operator controls and the 11-target randomized-curve experiment, with a reproducible reference to the immutable execution and audit ledgers. The extension remains a separate analysis of development-exposed data and is not pooled with S1.

## Declaration of generative AI and AI-assisted technologies in the manuscript preparation process

During the preparation of this work, OpenAI ChatGPT was used to support manuscript organization, language drafting and editing, literature-reference checks, research-code drafting and data-derived figure scripting based on the author's experimental archives, and drafting the conceptual vector workflow schematic (Figure 4; GPT-6.2). Generated draft text, code and visualizations were subject to reproducible numerical and document-quality checks, but those checks do not replace the author's independent scientific judgment. No primary research photos were created or edited with generative-image tools for this manuscript. The author has authorized disclosure of the actual AI-assisted activities described here and in the Methods. The author reports having reviewed part, but not all, of the AI-assisted material. The author remains responsible for independently reviewing and approving the complete final manuscript and all AI-assisted material before submission; this declaration does not substitute for that approval.

## References

[1] E. Al-Tayar, M. A. Saeed, and A. Saif, “AI-driven RF-DETR decision system for real-time PPE monitoring in Yemen's development projects,” in *Proc. 2025 Int. Conf. Decision Aid Sci. Appl. (DASA)*, 2025, pp. 204–208, doi: 10.1109/DASA68193.2025.11499131.

[2] E. Al-Tayar, S. A. Al-Azazi, and M. A. Saeed, “X-RF-DETR: A framework for explainable and trustworthy PPE decision support,” in *Proc. 2025 Int. Conf. Decision Aid Sci. Appl. (DASA)*, 2025, pp. 1048–1052, doi: 10.1109/DASA68193.2025.11498849.

[3] E. Al-Tayar, S. A. Al-Azazi, A. Ali, and A. M. Alawag, “BIM-integrated explainable vision for real-time PPE safety in Yemen's construction sector,” in *Proc. 2026 6th Int. Conf. Emerging Smart Technol. Appl. (eSmarTA)*, 2026, doi: 10.1109/ESMARTA70636.2026.11652079.

[4] E. Al-Tayar, S. A. Al-Azazi, M. A. Saeed, A. Ali, and A. Hassan, “PPE detection in Yemeni construction sites: YOLOv11m vs. RF-DETRs,” in *Proc. 2026 6th Int. Conf. Emerging Smart Technol. Appl. (eSmarTA)*, 2026, doi: 10.1109/ESMARTA70636.2026.11652190.

[5] I. Robinson, P. Robicheaux, M. Popov, D. Ramanan, and N. Peri, “RF-DETR: Neural architecture search for real-time detection transformers,” in *Proc. Int. Conf. Learn. Represent. (ICLR)*, 2026. [Online]. Available: https://proceedings.iclr.cc/paper_files/paper/2026/hash/5bed8703db85ab27dc32f6a42f8fbdb6-Abstract-Conference.html

[6] L. M. Paes, D. Wei, and F. P. Calmon, “Selective explanations,” in *Adv. Neural Inf. Process. Syst.*, vol. 37, pp. 55562–55590, 2024, doi: 10.52202/079017-1765.

[7] A. Bouguessa, I. Bekki, M. A. Daoud, and S. A. M. Mostefaoui, “A hybrid perception–reasoning architecture for context-aware personal protective equipment compliance assessment,” *Eng. Appl. Artif. Intell.*, vol. 181, pt. 7, Art. no. 115725, 2026, doi: 10.1016/j.engappai.2026.115725.

[8] W. Yi, W. Xu, and Y. Tan, “Regulation-aligned PPE compliance assessment for work-at-height using visual relationships and scene graph reasoning,” *Adv. Eng. Inform.*, vol. 74, Art. no. 104612, 2026, doi: 10.1016/j.aei.2026.104612.

[9] B. Vaghani, “Construction safety AI that knows what it doesn't see: A Sentry–Judge hybrid for PPE absence detection,” *Front. Built Environ.*, vol. 12, Art. no. 1976288, 2026, doi: 10.3389/fbuil.2026.1976288.

[10] M. Di Renzo, F. Niro, P. Agnello, M. Petyx, F. Martinelli, M. Cesarelli, A. Santone, and F. Mercaldo, “On vision transformer explainability for personal protective equipment detection: A qualitative and quantitative analysis,” *J. Imaging*, vol. 12, no. 5, Art. no. 195, 2026, doi: 10.3390/jimaging12050195.

[11] R. C. Fong and A. Vedaldi, “Interpretable explanations of black boxes by meaningful perturbation,” in *Proc. IEEE Int. Conf. Comput. Vis. (ICCV)*, 2017, doi: 10.1109/ICCV.2017.371.

[12] V. Petsiuk, A. Das, and K. Saenko, “RISE: Randomized input sampling for explanation of black-box models,” in *Proc. Brit. Mach. Vis. Conf. (BMVC)*, Paper 151, 2018. [Online]. Available: https://arxiv.org/abs/1806.07421

[13] J. Adebayo, J. Gilmer, M. Muelly, I. Goodfellow, S. Hardt, and B. Kim, “Sanity checks for saliency maps,” in *Adv. Neural Inf. Process. Syst.*, vol. 31, pp. 9525–9536, 2018. [Online]. Available: https://proceedings.neurips.cc/paper/2018/hash/294a8ed24b1ad22ec2e7efea049b8737-Abstract.html

[14] V. Petsiuk, R. Jain, V. Manjunatha, V. I. Morariu, A. Mehra, V. Ordonez, and K. Saenko, “Black-box explanation of object detectors via saliency maps,” in *Proc. IEEE/CVF Conf. Comput. Vis. Pattern Recognit. (CVPR)*, 2021, pp. 11443–11452, doi: 10.1109/CVPR46437.2021.01128.

[15] A. Andres, A. Martinez-Seras, I. Laña, and J. Del Ser, “On the black-box explainability of object detection models for safe and trustworthy industrial applications,” *Results Eng.*, vol. 24, Art. no. 103498, 2024, doi: 10.1016/j.rineng.2024.103498.

[16] M. Moradi, K. Yan, D. Colwell, M. Samwald, and R. Asgari, “Model-agnostic explainable artificial intelligence for object detection in image data,” *Eng. Appl. Artif. Intell.*, vol. 137, pt. B, Art. no. 109183, 2024, doi: 10.1016/j.engappai.2024.109183.

[17] A. Andres and J. Del Ser, “D-CRISP: Explaining object detectors by combining randomized and segment-based perturbations,” in *ECAI 2025: 28th Eur. Conf. Artif. Intell.*, *Front. Artif. Intell. Appl.*, vol. 413, pp. 217–224, 2025, doi: 10.3233/FAIA250809.

[18] M. I. Khalid, J.-X. Mi, G. Ali, T. Ali, M. Hijji, M. Ayaz, and Zia-ur-Rehman, “Interpretable object detection via integrated heatmap, concept attribution, and Sobol sensitivity analysis,” *Inf. Sci.*, vol. 738, Art. no. 123133, 2026, doi: 10.1016/j.ins.2026.123133.

[19] R. Zieni, F. Picard, L. Belmerhnia, G. Spathoulas, W. Quadrini, and P. Giudici, “Explainability metrics for object detection models,” in *Explainable Artificial Intelligence. xAI 2026*, *Commun. Comput. Inf. Sci.*, vol. 3180, pp. 191–206, 2027, doi: 10.1007/978-3-032-45476-8_10.

[20] S. Hooker, D. Erhan, P.-J. Kindermans, and B. Kim, “A benchmark for interpretability methods in deep neural networks,” in *Adv. Neural Inf. Process. Syst.*, vol. 32, pp. 9737–9748, 2019. [Online]. Available: https://proceedings.neurips.cc/paper/2019/hash/fe4b8556000d0f0cae99daa5c5c5a410-Abstract.html

[21] A. Barlybayev, M. Milosz, N. Amangeldy, G. Li, B. Razakhova, A. Tazhibay, A. Nazyrova, and Z. Lamasheva, “Systematic review of computer-vision technologies for personal protective equipment compliance monitoring,” *Computers*, vol. 15, no. 6, Art. no. 388, 2026, doi: 10.3390/computers15060388.

[22] C. Spearman, “The proof and measurement of association between two things,” *Am. J. Psychol.*, vol. 15, no. 1, pp. 72–101, 1904, doi: 10.2307/1412159.

[23] M. G. Kendall, “A new measure of rank correlation,” *Biometrika*, vol. 30, nos. 1–2, pp. 81–93, 1938, doi: 10.1093/biomet/30.1-2.81.

[24] E. Al-Tayar, *PPE Cross-Resolution Reproducibility Archive*, version 2, Zenodo, 2026, doi: 10.5281/zenodo.25508469. [dataset]

[25] M. G. Kendall, “The treatment of ties in ranking problems,” *Biometrika*, vol. 33, no. 3, pp. 239–251, 1945, doi: 10.1093/biomet/33.3.239.
