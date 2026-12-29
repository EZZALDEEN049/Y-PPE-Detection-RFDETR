# Related-work collision audit (verified source metadata, 2026-10-29)

**Purpose:** protect the proposed SRAC-PPE paper against unsupported novelty claims. This is not a comprehensive systematic review, nor confirmation of journal quartile category/year.

| Work | Verified contribution that overlaps SRAC-PPE | What SRAC-PPE must still establish |
|---|---|---|
| Angelopoulos, Bates, Fisch, Lei & Schuster, *Conformal Risk Control*, ICLR 2024 | Already develops general risk-controlled prediction and distribution-shift extensions. https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html | Bonferroni + Clopper–Pearson is an established statistical procedure, **not** a claimed novel theorem. |
| Huseljic et al., *Systematic Evaluation of Uncertainty Calibration in Pretrained Object Detectors*, IJCV 2025; DOI:10.1007/s11263-024-02219-z | Explicitly accounts for missing object predictions in calibration analysis. https://link.springer.com/article/10.1007/s11263-024-02219-z | Show added value from context-verified, *worker-level routing risk* rather than simply accounting for missing detections. |
| Seong, Kim & Jung, *Improving cross-site generalization in construction object detection via hard negative mining*, Automation in Construction 2026; DOI:10.1016/j.autcon.2026.106761 | Evaluates 11 construction-site datasets and five unseen test sites; includes transformer detectors. https://www.sciencedirect.com/science/article/pii/S0926580526000026 | Distinguish risk-limited compliance decisions from training a more transferable detector, and prove site provenance. |
| Zhang, *Visual detection of workers' personal protective equipment for underground construction safety management*, Frontiers in Earth Science 2026; DOI:10.3389/feart.2026.1878141 | Explicit worker-level evidence, uncertainty, visibility and human review — substantial idea overlap. https://www.frontiersin.org/journals/earth-science/articles/10.3389/feart.2026.1878141/full | Worker association, visibility and REVIEW alone cannot be claimed as novel; evaluate the independently bounded false-clearance/missed-worker risk and scarce labels. |
| Akhazhanov et al., *Multi-Label PPE Classification from Construction-Site Person Crops*, Buildings 2026; DOI:10.3390/buildings16173536 | Person-level PPE recognition with calibration, repeated seeds, and video-group splits. https://www.mdpi.com/2075-5309/16/17/3536 | Demonstrate end-to-end detector+worker omission and site-conditional risk effects; avoid claiming novelty for basic temperature scaling. |
| Liang et al., *Gaze-guided activity recognition for task-specific PPE compliance monitoring in hot work*, Advanced Engineering Informatics 2026; vol.70, article 104211 | Incorporates task-specific PPE rules and ontology reasoning. https://www.sciencedirect.com/science/article/abs/pii/S1474034625011048 | Context-sensitive PPE requirements are necessary but are not independently novel. |
| Robinson et al., *RF-DETR: Neural Architecture Search for Real-Time Detection Transformers*, ICLR 2026 | RF-DETR established independently as a real-time detection transformer. https://proceedings.iclr.cc/paper_files/paper/2026/hash/5bed8703db85ab27dc32f6a42f8fbdb6-Abstract-Conference.html | Frozen RF-DETR is a preexisting backbone; the new paper's original contribution must be downstream decision reliability or new evaluation evidence. |

## Working novelty claim — deliberately narrow and falsifiable
Candidate contribution: a **context-adjudicated, worker-level** evaluation and policy layer over a fixed detector, reporting simultaneous one-sided bounds on **false CLEAR** and **missed-or-cleared** risk at independently audited target sites, including *statistical infeasibility/abstention under limited violation labels*, and comparison against **strong matched-review baselines**.

This currently describes a *research hypothesis and evaluation design*, **NOT demonstrated novelty or superiority**. The benchmark may show no advantage; such a result must be reported transparently.

## Required before Q1 submission
1. Broaden the literature search with query/date/eligibility logs; complete exact author/DOI verification.
2. Check whether subsequent 2026 work already tests finite-sample PPE-specific selective risk with missed-worker accounting.
3. Pre-register baselines and risk/coverage endpoints without viewing final-test labels.
4. Supply actual independent field results or narrow the manuscript to a clearly identified methodological feasibility study.
5. Verify target journal's SJR/JCR quartile **by category and year**; an article's content cannot itself be labeled Q1.


## 2026-12-28 addendum — new close competitors and narrowed SRAC-PPE gap

A targeted publisher-led search added several direct competitors not fully reflected in the 29 October audit:

| Work | Newly confirmed overlap | Consequence for SRAC-PPE |
|---|---|---|
| Vaghani (2026), “Construction safety AI that knows what it doesn’t see: a Sentry–Judge hybrid for PPE absence detection,” *Frontiers in Built Environment*, DOI 10.3389/fbuil.2026.1976288 | Worker-level PPE absence decisions, uncertainty-triggered SAM 3 verification, worker–PPE association, false-alarm/detection-rate outcomes, and selective computation. | No novelty claim for worker-level absence detection, uncertainty-gated verification, or selective PPE review. The original publisher page now links to a correction notice, DOI 10.3389/fbuil.2026.2099389, accepted 18 Dec 2026; corrected text was not exposed in the page view inspected, so recheck before citing exact numerical results. |
| Zhang (2026), “Visual detection of workers’ personal protective equipment for underground construction safety management,” *Frontiers in Earth Science*, DOI 10.3389/feart.2026.1878141 | TCSS-Net reports anatomical worker topology, environmental counterfactual constraints, visibility/degradation/epistemic uncertainty, worker-level safety decisions, calibration metrics, and manual review. | Worker-level PPE reasoning, multiple uncertainty sources, counterfactual environmental robustness, and review are not novel by themselves. A potential distinction is finite-sample risk certification for explicit conditional FC/UC endpoints, if demonstrated. |
| Akhazhanov et al. (2026), “Multi-Label PPE Classification from Construction-Site Person Crops,” *Buildings* 16(17), 3536, DOI 10.3390/buildings16173536 | Video-recording-disjoint partitions, 3 independent runs, temperature scaling, ECE, camera-distance/density/exposure analysis. | No novelty claim for repeated training, temperature scaling, or basic operational-condition analysis. Their quantitative classifier analysis excludes upstream missed-worker and full end-to-end risk effects. |
| Seong et al. (2026), “Improving cross-site generalization in construction object detection via hard negative mining,” *Automation in Construction* 182, 106761, DOI 10.1016/j.autcon.2026.106761 | 11-site construction object detection with five unseen test sites and cross-architecture transfer. | No novelty claim for cross-site object detection evaluation in construction. Differentiate worker-level compliance risk from detector generalization. |
| Wang et al. (2026), “YOLOv10-based multi-scale variant object detection for multi-category PPE non-compliance monitoring on construction sites,” *Scientific Reports* 16, 24591, DOI 10.1038/s41598-026-53052-y | Five PPE non-compliance classes and external evaluation on two previously unseen construction sites. | No novelty claim for external-site PPE detection alone. Distinguish detection AP from calibrated worker-level safety risk. |
| Bouguessa et al. (2026), CA4PPE, *Engineering Applications of Artificial Intelligence* 181, 115725, DOI 10.1016/j.engappai.2026.115725; Yi et al. (2026), *Advanced Engineering Informatics* 74, 104612, DOI 10.1016/j.aei.2026.104612 | Context-dependent PPE requirements, symbolic rules, visual relationships and regulation-aligned scene graphs. | No novelty claim for context-aware PPE reasoning, worker–PPE relations, or rule-aligned compliance. |
| Almeida et al. (2025), “High Probability Risk Control Under Covariate Shift,” PMLR 266, 133–152. | Importance-weighted Learn-Then-Test for high-probability risk control under covariate shift. | No novelty claim for shift-aware finite-sample risk control in general ML. SRAC must compare established methods and state shift assumptions precisely. |

### Revised provisional gap
The candidate gap is now restricted to the **PPE-specific operationalization and empirical evaluation** of simultaneous finite-sample conditional false-clearance and uncontained-violation risk, with missed-worker and erroneous NOT_REQUIRED accounting, prospective runtime-policy/retrospective-GT separation, independent target-domain violation sampling, and an explicit NO FEASIBLE THRESHOLD outcome under limited labels.

This is not a new general-purpose risk-control theorem. The 2026 worker-level competitors make any broader claim untenable. The targeted search is not exhaustive or PRISMA-compliant, so the gap remains provisional.

### Domain-shift correction
The existing Clopper–Pearson/Bonferroni candidate only supports a target-population statement when independent target calibration and target evaluation units are exchangeable under the prespecified sampling design. It does not guarantee arbitrary unseen-site risk. If calibration-to-test covariate shift is present, compare a justified weighted risk-control method and state its density-ratio/support assumptions. Source-to-target shift and calibration-to-test shift must not be conflated.

### Empirical status unchanged
No new SRAC-PPE worker-level labels, independent target-site tests, calibration results, FC/UC estimates, or baseline comparisons were generated by this literature review. Existing empirical gates remain OPEN.


## 2026-12-29 addendum — expanded 2026 competitor review

The 29 December targeted publisher review added seven directly relevant studies:

| Study | Established prior art | Novelty consequence |
|---|---|---|
| Wang (2026), domain-adaptive Faster R-CNN for non-PPE detection, Scientific Reports, DOI 10.1038/s41598-026-35148-7 | Adversarial image- and instance-level domain adaptation from general-context images to a fully labelled construction-site target; multi-class non-PPE detection. | Do not claim first domain-adaptive PPE/non-PPE detection or first use of limited target-site imagery. Target labels were used in training; do not misdescribe as unsupervised adaptation. |
| Liang et al. (2026), gaze-guided task-specific PPE monitoring, Advanced Engineering Informatics, DOI 10.1016/j.aei.2025.104211 | Gaze-based task recognition, dynamic PPE rules, geometric wearing relations, ontology reasoning, voice alerts and rectification tracking. | Do not claim task-aware PPE policy selection, worker activity context or ontology-based closed-loop monitoring as new. |
| Yi et al. (2026), regulation-aligned work-at-height PPE scene graphs, Advanced Engineering Informatics, DOI 10.1016/j.aei.2026.104612 | YOLOv11 detection, visual relation inference, scene graphs and rule graphs derived from safety regulations. | Do not claim regulation-aligned PPE reasoning, visual relations or graph-based missing-equipment explanations as new. |
| Bouguessa et al. (2026), CA4PPE, Engineering Applications of Artificial Intelligence, DOI 10.1016/j.engappai.2026.115725 | YOLO/RT-DETR fusion, scene recognition and symbolic context-dependent PPE rules. | Do not claim context-aware PPE fusion and symbolic reasoning as new. |
| Yao et al. (2026), YOLO-ILB harness compliance, Sensors, DOI 10.3390/s26134147 | Drone sensing across 17 construction sites, multi-worker hook association and field assessment of safety-harness anchoring. | Do not claim first multi-site PPE field sensing or PPE-use compliance beyond object presence. |
| Wang et al. (2026), YOLOv10 multi-category PPE non-compliance, Scientific Reports, DOI 10.1038/s41598-026-53052-y | Five non-compliance classes, 4,060 images, controlled hyperparameter search and condition-based failure analysis. | Do not claim first multi-category PPE violation detector or basic far-field/overlap robustness analysis. |
| Liao et al. (2026), HWD2024 helmet dataset/edge detector, Concurrency and Computation: Practice and Experience, DOI 10.1002/cpe.70692 | 5,416 helmet-wearing samples, nine classes, edge-oriented YOLO-RPA. | Do not claim first helmet-wearing benchmark or edge-oriented helmet detection. |

### Revised contribution statement (provisional)

The only candidate distinction remaining in the current protocol is the explicit **joint conditional risk construction** for a required-helmet violation:
- FC = P(CLEAR | V);
- UC = P(CLEAR ∪ UNDETECTED ∪ erroneous NOT_REQUIRED | V);
- FC is nested within UC;
- finite-sample upper limits are evaluated over a prespecified threshold family;
- threshold selection is separated from the locked confirmatory test;
- sampling is defined at acquisition-component level with one index worker per component;
- runtime policy provenance is separated from retrospective ground truth.

This is a candidate estimand and validation design, not a new general statistical theorem and not demonstrated novelty. It must be compared with SC-SRR's automatic-decision false-compliance denominator, TCSS-Net's worker-level risk/review outputs, CIC's fixed-sequence selective-risk certification, and other risk-control baselines. The precise denominator and sampling unit are the potential distinction; a search hit count or absence of an exact phrase is not proof of priority.

### Mandatory inferential qualification

The exact binomial/Clopper–Pearson guarantees require a defensible independent Bernoulli/superpopulation interpretation for the sampled acquisition components. A deterministic sample from a finite site frame without replacement does not automatically satisfy iid assumptions. If site/time dependence, source overlap, nonrepresentative sampling or selection leakage invalidates the assumptions, the paper must not claim the registered finite-sample guarantee. Resolve this before data collection or prospectively amend the protocol.

### Author's prior domain-shift paper

P08 is not an unverified surname match: the CP-04 record documents a publisher proof naming Ezzaldeen Nabil Ghaleb Obadi Al-Tayar as sole author, acceptance on 23 December 2026, a DOI redirect to the Elsevier PII, and an OpenAlex title/DOI match. The exact online-first date and final Crossref/ScienceDirect metadata remain unresolved. Do not claim cross-domain or multi-seed PPE evaluation as new; use the final publisher citation once date/issue metadata are confirmed.

**Status:** novelty remains PROVISIONAL. No exhaustive Scopus/WoS search or independent field experiment has been completed.
