# SRAC-PPE targeted literature screening log — 28 December 2026

**Purpose:** update the closest-work and novelty boundary for the SRAC-PPE manuscript.  
**Search cut-off:** 28 December 2026.  
**Review type:** targeted, source-led screening; **not PRISMA**, not an exhaustive Scopus/Web of Science search, and not a global novelty certification.

## Search concepts and representative queries
1. “2026 PPE worker-level compliance uncertainty selective verification risk calibration construction site domain shift Sentry Judge”
2. “2026 PPE detection domain generalization cross-site construction object detection multi-seed calibration worker-level evaluation”
3. “conformal risk control selective classification distribution shift finite sample risk guarantees abstention limited calibration labels computer vision”
4. Exact-title/DOI searches for Sentry–Judge, TCSS-Net, Akhazhanov et al., Seong et al., CA4PPE, regulation-aligned scene-graph PPE, detector calibration, and weighted Learn-Then-Test.

## Primary sources inspected and relevance

| Work | Primary source | Evidence inspected | Relevance and limitation |
|---|---|---|---|
| Barlybayev et al. (2026), PPE computer-vision systematic review | https://www.mdpi.com/2073-431x/15/6/388 | Publisher full text/metadata, publication date, review scope and risk-of-bias results | Broad PPE literature baseline; not a direct risk-control method. |
| Akhazhanov et al. (2026), person-crop calibration and operational robustness | https://www.mdpi.com/2075-5309/16/17/3536 | Publisher full text, abstract, methods, data split, calibration and limitations | Direct overlap in repeated training, temperature scaling, video-level splits and operational-condition evaluation; quantitative evaluation excludes upstream worker-detector errors. |
| Vaghani (2026), Sentry–Judge PPE absence detection | https://www.frontiersin.org/journals/built-environment/articles/10.3389/fbuil.2026.1976288/full | Publisher full text, methods, results and limitations | Very close selective worker-level PPE verification competitor. Original article page links to a correction notice accepted 18 Dec 2026; corrected text was not exposed in the inspected correction page. |
| Vaghani correction notice (2026) | https://doi.org/10.3389/fbuil.2026.2099389 | Publisher correction page and acceptance date | Final corrected article must be checked before relying on exact numerical values. |
| Zhang (2026), TCSS-Net worker-level underground PPE safety | https://www.frontiersin.org/journals/earth-science/articles/10.3389/feart.2026.1878141/full | Publisher full text, methods, uncertainty module, worker-level results and limitations | Very close worker-level uncertainty/risk/review competitor; paper reports empirical calibration and decision metrics, not the SRAC-specific simultaneous FC/UC certification protocol identified here. |
| Seong et al. (2026), cross-site construction object detection | https://www.sciencedirect.com/science/article/pii/S0926580526000026 | Publisher/indexed abstract and institutional publication record | Establishes cross-site detection across 11 sites and five unseen test sites; not worker-level PPE risk control. |
| Wang et al. (2026), multi-category PPE non-compliance detection | https://www.nature.com/articles/s41598-026-53052-y | Publisher/search-indexed abstract and external-test description | Establishes PPE detection and external-site evaluation on two unseen construction sites; detection metrics are not worker-level risk guarantees. |
| Bouguessa et al. (2026), CA4PPE | https://www.sciencedirect.com/science/article/pii/S0952197626020099 | Publisher abstract and bibliographic record | Context-aware perception, scene recognition and symbolic PPE rules. |
| Yi et al. (2026), regulation-aligned scene graphs | https://www.sciencedirect.com/science/article/pii/S1474034626003046 | Publisher abstract and institutional bibliographic record | Worker/PPE relations, rule-graph alignment and structured compliance outputs. |
| Huseljic et al. (2025), object-detector uncertainty calibration | https://link.springer.com/article/10.1007/s11263-024-02219-z | Publisher abstract and bibliographic metadata | Calibration under distribution changes and treatment of missing object predictions. |
| Angelopoulos et al. (2024), Conformal Risk Control | https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html | Official ICLR paper record and abstract | General risk-control theory; not PPE-specific. |
| Angelopoulos et al. (2025), Learn-Then-Test | https://doi.org/10.1214/24-AOAS1998 | Publisher/institution bibliographic record and abstract | Established finite-sample risk calibration and multiple-testing framing. |
| Almeida et al. (2025), high-probability risk control under covariate shift | https://proceedings.mlr.press/v266/almeida25a.html | Official PMLR full record and abstract | Weighted LTT under covariate shift; general ML applications, not PPE-specific. |
| Author's previous PPE publications | IEEE DOI records listed in AUTHOR_PUBLICATION_AUDIT_2026-12-28.md | Prior project bibliography and publisher records | Required overlap controls; cannot be reused as new SRAC results. |

## Inclusion logic
Included when a work directly addresses one or more of: PPE detection/non-compliance, worker-level compliance, worker–PPE association, uncertainty/calibration, selective review, construction-site domain generalization, task/policy context, or finite-sample risk control.

## Exclusion / caution logic
- Generic object detection papers without construction/PPE or risk-control relevance were not added to the core matrix.
- Secondary indexes were used for discovery/cross-checking, not as substitutes for primary publisher records.
- Abstract-only sources are not used to make claims about methods/results beyond the accessible abstract.
- Reported metrics are attributed to their authors and are not independently reproduced.
- The search does not establish that no other directly relevant work exists.

## Reproducibility and next search gate
For a journal submission, repeat the search in Scopus and Web of Science with documented databases, exact query strings, date range, filters, duplicate removal, screening decisions, and DOI verification. Expand the search through citation chaining from TCSS-Net, Sentry–Judge, CA4PPE, Akhazhanov et al., and the risk-control papers. Do not call the current screening a systematic review.


## 29 December 2026 — new direct competitor and publisher supplement audit

| Work | Primary source | Evidence inspected | Relevance and limitation |
|---|---|---|---|
| Feng, Wang & Chen (2026), worker-centered PPE compliance and safety-constrained selective review | https://www.mdpi.com/2076-3417/16/22/11324 ; DOI https://doi.org/10.3390/app162211324 | Full publisher HTML, abstract, introduction, related work, methods, risk-selection description, results, discussion, tables and version notes. Publisher notes show an updated HTML/PDF/XML uploaded 23 November 2026 and supplementary file uploaded 15 November 2026. | Direct competitor: independent worker/ownership annotations, one-owner association, missed-person coverage, correctness ranking, fixed 20% review quota, safety-constrained selective relation review, and external Construction-PPE evaluation. Its reported SC-SRR target is false-compliance fraction among automatic decisions; its image-cluster-robust SE bound is described as an internal selection criterion rather than a post-selection 95% or cross-site guarantee. It is not numerically comparable with SRAC FC/UC. |
 
### Estimand and inferential comparison (main article only)

Feng et al. describe false compliance among automatic decisions and a cluster-robust standard-error upper-bound criterion used during joint search over risk-priority weights and thresholds. The article explicitly limits the interpretation: the bound is not a post-selection 95% guarantee and not a distribution-free or cross-site guarantee. The publisher article separately reports missed people and worker-detection coverage, so missed-person accounting itself is not novel.

SRAC v1.0 defines conditional risks among true required-helmet violations: FC=P(CLEAR|V), UC=P(CLEAR or UNDETECTED or NOT_REQUIRED|V), with erroneous NOT_REQUIRED included as an uncontained outcome. The denominators differ from a false-compliance fraction among all automatic decisions. SRAC's proposed fixed finite threshold family, independent acquisition-component violation sampling and exact one-sided Clopper–Pearson/Bonferroni bounds are also a different inferential construction. This distinction is potentially meaningful only if SRAC's independence, exchangeability, policy provenance, complete worker inventory and independent mandate adjudication are actually satisfied. It does not establish superiority or broad novelty.

### Supplementary file access status

The current publisher article page visibly lists a ZIP supplementary document of 10,679 KB, and the article's figure caption directs paired image-cluster intervals to Supplementary S4. The article's supplementary section and version notes confirm the file exists. However, the accessible page extraction does not expose a direct download anchor/URL and attempts to open/download the apparent publisher endpoints were unsuccessful. The ZIP contents and S4 intervals were therefore **not inspected**. Keep this item OPEN; do not describe the supplement as reviewed.

### Required manuscript changes

- Update the claim-evidence matrix: worker-level decisions, ownership, missed-worker accounting and selective review are established prior contributions.
- Compare the exact denominators, selection procedure, inferential unit, multiplicity treatment and post-selection validity before asserting a distinct risk-control contribution.
- Remove any broad claim that existing PPE work lacks safety-constrained selective decisions or risk bounds.
- If no defensible contribution remains after full supplement review and source-database search, reposition SRAC-PPE as a prespecified target-site evaluation/replication study or stop the novelty claim.


## 29 December 2026 — supplementary access re-attempt and exact status

A fresh inspection of the live MDPI article page confirms that the publisher currently exposes a “ZIP-Document (ZIP, 10679 KB)” under Supplementary Material (article page lines 202–205 in the web inspection record). The article version-notes page records the supplementary upload on 15 November 2026. The page's visible supplementary reference and in-text S4 reference resolve back to the article anchor rather than exposing a downloadable URL in the accessible page representation. The publisher's conventional /s1 route was inaccessible, and a candidate mdpi-res.com/d_attachment/.../applsci-16-11324-s001.zip endpoint could not be opened. No archive was downloaded; no S1–S4 content has been inspected. The candidate URL is not treated as verified.

This re-attempt does not change the competitor analysis or the novelty decision. The full main article remains reviewed; the paired image-cluster intervals and any supplementary details remain an open evidence item. To close it, obtain the ZIP through the publisher's actual download control in a browser or provide the downloaded ZIP directly; then inspect the archive manifest and every S-file, with priority to S4.


## 29 December 2026 — additional 2026 primary-publisher literature review

### Akhazhanov et al. (2026), Buildings 16(17), 3536

Akhazhanov, S., Sarsembayeva, A., Bibalayev, O., Omarov, A., Bekov, M., Mikhailov, D., & Zhamaladinova, Z. (2026). *Multi-Label PPE Classification from Construction-Site Person Crops: Calibration, Reproducibility, and Operational Robustness*. Buildings, 16(17), 3536. https://doi.org/10.3390/buildings16173536.

The full publisher HTML, Methods, Results and Discussion were inspected. The study uses a YOLO26s person detector followed by a MobileNetV3 multi-label classifier, 1,807 images and 7,580 worker crops from one construction site. Its train/validation/test partitions use distinct video recordings acquired at different camera locations; crops are generated after source-level partitioning. Three independently trained seeds are evaluated. Per-attribute thresholds are chosen on validation data and temperature scaling is fitted using validation binary cross-entropy; ECE is evaluated on test data. It stratifies performance by 5/10/30 m camera distance, worker density and camera exposure.

Important findings for SRAC: probability calibration, reproducibility, video-level leakage prevention and acquisition-condition robustness are already represented in current PPE literature. For helmets, mean ECE changed only from 0.1112 to 0.1110 after temperature scaling; calibration worsened for gloves and masks. The authors report limited negative support for boots (33) and limited positive support for masks (30), explicitly warning against treating those attribute results as validated capabilities. The pipeline's quantitative classifier experiments use manually cropped ground-truth worker boxes, even though the full detector-classifier sequence was implemented; automatic detection may still miss worker crops. It does not establish the SRAC conditional FC/UC simultaneous finite-sample certification, but it substantially narrows generic claims about calibrated PPE monitoring and operational robustness.

### Zhang (2026), TCSS-Net, Frontiers in Earth Science

Zhang, Z. (2026). *Visual detection of workers’ personal protective equipment for underground construction safety management*. Frontiers in Earth Science, 14, 1878141. https://doi.org/10.3389/feart.2026.1878141.

The full publisher article was inspected, including Methods §§3.3–3.4 and reported experiments. TCSS-Net already integrates person-centric anatomical topology, worker-equipment association, visibility and degradation uncertainty, Monte Carlo epistemic uncertainty, worker-level risk decisions, explicit manual review, and an uncertainty-calibration loss. Its ablations compare manual review and uncertainty components; its reported comparison includes ECE, Brier score, NLL and review rate. Therefore uncertainty-aware worker-level risk decisions, visibility/degradation-aware abstention and human review are not standalone SRAC novelties.

The main article reports a TCSS-Net false alarm rate of 7.6%, ECE 0.034, Brier score 0.109, NLL 0.392 and manual-review rate 8.9%. These are source-reported results, not independently reproduced and not directly comparable with SRAC's conditional helmet-violation FC/UC estimands. The paper addresses underground multi-PPE perception, not the registered one-site helmet-specific risk certification question. Its broader methodological overlap nevertheless makes a broad "first uncertainty-aware PPE decision system" claim untenable.

### Akhtamov et al. (2026), Scientific Reports 16, 30945

Akhtamov, A., Ryu, J. H., Park, Y.-H., Uddin, M. A., & Nasridinov, A. (2026). *A lightweight pose-guided fusion approach for accurate safety helmet compliance monitoring on edge devices*. Scientific Reports, 16, 30945. https://doi.org/10.1038/s41598-026-66580-4.

The accessible publisher-indexed full text and official Zenodo code record were inspected. The method uses a shared YOLO11 backbone for helmet detection and head-related pose, and reports cross-dataset evaluation on SHWD and SHEL5K without fine-tuning, plus edge-device evaluation on Jetson platforms. It therefore directly addresses pose-guided helmet localization, cross-dataset transfer and deployment efficiency. It does not provide the SRAC conditional FC/UC simultaneous finite-sample decision certification. The official implementation is archived at https://doi.org/10.5281/zenodo.21504747.

### Zhang et al. (2025), Automation in Construction 171, 105987

Zhang, Y., Huang, S., Qin, J., Li, X., Zhang, Z., Fan, Q., & Tan, Q. (2025). *Detection of helmet use among construction workers via helmet-head region matching and state tracking*. Automation in Construction, 171, 105987. https://doi.org/10.1016/j.autcon.2025.105987.

Publisher abstract and highlights inspected. The system combines YOLOv9, YoloPose and StrongSORT; matches helmet boxes to head regions and uses temporal information to update worker helmet state. The reported self-built dataset accuracy is 98.89%. This establishes prior work on worker-level helmet matching and temporal state tracking; it does not establish calibrated conditional FC/UC risk bounds.

### Literature positioning consequence

The combined 2025–2026 evidence now rules out generic novelty claims for: PPE detection, person-centric worker decisions, helmet-head association, temporal tracking, uncertainty estimation, temperature scaling/ECE, human review, camera-distance robustness, cross-dataset helmet evaluation and edge deployment.

The only remaining candidate contribution is narrow and conditional: a prespecified *joint conditional FC/UC risk certification* for required-helmet violations, with missed index workers and erroneous NOT_REQUIRED included in UC, using a fixed threshold family and simultaneous exact upper limits under a defensible sampling model. This is not yet demonstrated as novel or superior. It must be compared directly with TCSS-Net's worker-level safety decisions and Feng et al.'s SC-SRR risk-selection procedure, and validated under the registered independence/exchangeability assumptions. If the target-site design cannot satisfy these conditions, reposition as a one-site empirical evaluation/replication study.

**Scope of this search:** targeted primary-publisher review, not a systematic review and not a substitute for authenticated Scopus/Web of Science searches.


### Dong, Hao & Shinnou (2026), fixed-sequence confidence-interval calibration

Dong, S., Hao, X., & Shinnou, H. (2026). *Fixed-Sequence Confidence-Interval Calibration for Finite-Sample Selective Risk Control*. Stats, 9(5), 109. https://doi.org/10.3390/stats9050109.

The full publisher Methods and threshold-selection sections were inspected. CIC defines an acceptance-conditioned error risk, uses one-sided Hoeffding or exact Clopper–Pearson upper confidence bounds over a pre-specified ordered threshold sequence, and stops at the first uncertified candidate. Under iid calibration and deployment samples, it states finite-sample high-probability control for the returned data-dependent threshold without requiring monotonic risk across thresholds. Its experiments concern selective question answering with LLMs, not PPE.

This is a direct methodological comparator to SRAC's post-hoc selective threshold certification. The registered SRAC protocol uses a fixed finite grid of nine thresholds, separate FC and UC endpoints, Bonferroni allocation across the two risks and nine candidate thresholds, and a calibration/test separation. CIC uses a fixed-sequence procedure and a single acceptance-conditioned error target in its principal formulation. The two approaches differ in multiplicity handling, risk dimension, outcome construction and application, but SRAC cannot claim the generic idea of finite-sample selective risk certification, Clopper–Pearson threshold screening, or no-feasible-threshold abstention as new. The SRAC contribution, if any, is the PPE-specific dual conditional FC/UC risk construction and its validated acquisition/worker sampling and runtime-policy separation—not a new statistical theorem.

The article's iid calibration/deployment assumption also reinforces the need to justify SRAC's component-level superpopulation/exchangeability interpretation. A fixed finite site frame sampled without replacement does not automatically satisfy the same iid model. The comparison is methodological and does not establish that the registered SRAC Bonferroni construction is stronger or weaker than CIC's fixed-sequence method.


## 29 December 2026 — expanded primary-publisher competitor screening

### Domain-adaptive non-PPE detection on construction sites

Wang, S. (2026). *Domain-adaptive Faster R-CNN for non-PPE identification on construction sites from body-worn and general images*. Scientific Reports, 16, 4793. https://doi.org/10.1038/s41598-026-35148-7.

The full PMC/publisher-indexed article was inspected. It uses a general-context source dataset and a fully labelled construction-site target dataset, with image-level and instance-level adversarial domain classifiers attached to Faster R-CNN. The reported best ResNet-152 configuration reaches 86.84% mAP on construction-site test imagery at approximately 33 FPS. Importantly, the target domain is fully labelled and contributes to training; this is not an unsupervised target-domain setting. It is direct prior work on domain-adaptive non-PPE detection and limited target-site imagery, but it does not report the SRAC conditional worker-level FC/UC certification.

### Task-specific PPE rules and ontology-based closed-loop monitoring

Liang, Y., Cai, R., Li, J., Yi, W., Xue, H., & Tan, Y. (2026). *Gaze-guided activity recognition for task-specific personal protective equipment compliance monitoring in hot work: An ontology-computer vision approach*. Advanced Engineering Informatics, 70, 104211. https://doi.org/10.1016/j.aei.2025.104211.

The ScienceDirect publisher record and available full-text snippets were inspected. The method uses gaze-target/activity recognition to infer hot-work task context, dynamically selects task-specific PPE rules, assesses PPE wearing relations using spatial/geometric features, and connects detection to ontology reasoning, voice alerts, rectification tracking and reports. Field validation is reported. Thus task-dependent PPE requirements, worker activity context, visual wearing relations and closed-loop safety response are established prior art. The article does not report SRAC's joint finite-sample conditional FC/UC risk bounds.

### Regulation-aligned scene graphs for work-at-height PPE

Yi, W., Xu, W., & Tan, Y. (2026). *Regulation-aligned PPE compliance assessment for work-at-height using visual relationships and scene graph reasoning*. Advanced Engineering Informatics, 74, Part A, 104612. https://doi.org/10.1016/j.aei.2026.104612.

The full ScienceDirect article page was inspected. It combines an improved YOLOv11 detector (GhostConv and CBAM), multi-feature visual relationship inference, scene graphs and rule graphs derived from safety regulations. It reports mAP@0.5 of 0.924 and Recall@100 of 0.89 and produces visual overlays/structured outputs for missing required links. This directly overlaps regulation-aligned PPE reasoning, person–equipment relations and explainable compliance discrepancies; it is specific to work-at-height/fall-protection relations and does not establish dual conditional finite-sample risk certification.

### Context-aware PPE perception and symbolic reasoning

Bouguessa, A., Bekki, I., Daoud, M. A., & Mostefaoui, S. A. M. (2026). *A hybrid perception–reasoning architecture for context-aware personal protective equipment compliance assessment*. Engineering Applications of Artificial Intelligence, 181, Part 7, 115725. https://doi.org/10.1016/j.engappai.2026.115725.

The publisher page was inspected. CA4PPE combines YOLO and RT-DETR with Weighted Boxes Fusion, scene recognition and symbolic context-dependent PPE rules; the publisher reports mAP@50 of 0.905 at 33 FPS and context-driven reduction of false safety violations. It also introduces a harmonized PPE dataset. Therefore scene-aware policy reasoning and a fused YOLO/RT-DETR PPE perception stack are not new SRAC elements. The publisher-reported metrics are not directly comparable to SRAC's worker-conditioned risk estimands.

### Multi-site harness-use compliance, not just object presence

Yao, G., Liu, L., Yang, Y., & Cai, X. (2026). *A vision-based sensing framework for PPE detection and safety harness compliance recognition in high-formwork construction environments using YOLO-ILB*. Sensors, 26(13), 4147. https://doi.org/10.3390/s26134147.

The full MDPI article and PubMed metadata were inspected. It reports drone-based collection across 17 real construction sites, 2,700 annotated images and a YOLO11n-derived detector for helmets, harnesses and hooks. A geometry-based algorithm assesses three safety-harness anchoring states and reports 90.82% accuracy on 305 field instances. Multi-worker hook-to-worker association is explicitly addressed. This establishes multi-site field PPE sensing and task-specific equipment-use compliance beyond binary presence detection, although its target is harness anchoring rather than helmet FC/UC risk certification.

### Multi-category PPE non-compliance detection

Wang, S., Kim, H., Yeo, J., & Kim, J. (2026). *YOLOv10-based multi-scale variant object detection for multi-category PPE non-compliance monitoring on construction sites*. Scientific Reports, 16, 24591. https://doi.org/10.1038/s41598-026-53052-y.

The Nature publisher record, PubMed metadata and Crossmark record were checked. The study uses 4,060 images with five non-compliance categories, a YOLOv10 adaptation with ODConv, EMA-BiFPN, four-scale prediction and MPDIoU, and a controlled 243-configuration hyperparameter search. It reports 92.49 mAP@50, 70.04 mAP@50:95 and 57.28 FPS. Its robustness analysis notes greater sensitivity to dataset partitioning than to initialization and identifies far-field views and worker overlap as major failure modes. This reinforces that detector architecture and multi-category non-compliance detection are established, not the SRAC novelty boundary.

### Helmet-wearing dataset and edge deployment

Liao, L., Chen, L., Zhang, B., Liu, X., Yan, W., & Yu, Y. (2026). *Dataset and approach for helmet-wearing detection with edge devices at construction sites*. Concurrency and Computation: Practice and Experience, 38(7), e70692. https://doi.org/10.1002/cpe.70692.

The Wiley publisher record was inspected. HWD2024 contains 5,416 samples across nine classes; YOLO-RPA addresses helmet-wearing state, color imbalance and edge inference. The paper reports mAP@0.50 of 93.5% and mAP@0.50:0.95 of 73.2%, with edge-device speed tests. This is relevant dataset/detector prior art, but it does not establish the SRAC conditional safety-risk inference.

### Consequence for the SRAC contribution boundary

The additional 2026 evidence further rules out generic novelty claims for: domain-adaptive non-PPE detection; multi-category PPE violation detection; gaze/task-specific PPE rules; ontology-based closed-loop compliance; regulation-aligned scene graphs; worker–PPE visual relations; multi-site field sensing; and safety-harness usage compliance. The only remaining SRAC candidate is still the narrow joint conditional FC/UC risk question and its prespecified inference under valid component-level sampling. This is not a demonstrated literature gap: the denominator, sampling unit, loss construction and confidence procedure must be compared against each close study, and the Scopus/WoS searches remain unexecuted.

**Search scope:** targeted primary-publisher review. This is not a systematic database search.
