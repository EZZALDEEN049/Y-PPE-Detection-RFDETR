# SRAC-PPE — Related Work, Research Gap, and Contribution Boundary
**Version:** 1.0  
**Evidence cut-off:** 28 December 2026  
**Project:** Shift-aware Risk-Adaptive Calibration for PPE Monitoring (SRAC-PPE)  
**Status:** Targeted literature synthesis and manuscript-section draft; **not a completed systematic review, not a preregistration, and not evidence of empirical superiority**.

---

## 1. Executive research judgement

The current literature does **not** support positioning SRAC-PPE as the first worker-level PPE monitor, the first uncertainty-aware PPE decision system, the first calibrated PPE classifier, the first selective-review PPE pipeline, or the first cross-site construction detector.

Several close 2026 studies now cover those components directly:

- TCSS-Net reports worker-level PPE safety-state inference, anatomical PPE evidence, environmental counterfactual regularization, visibility/degradation/epistemic uncertainty, calibration metrics, and manual review in underground construction.
- Sentry–Judge reports worker-level PPE-absence decisions, uncertainty-triggered verification with SAM 3, worker–PPE association, false-alarm reduction, and real-time throughput.
- Akhazhanov et al. report video-recording-disjoint PPE person-crop classification, three independent training runs, temperature scaling, ECE, and operational-condition analysis.
- Seong et al. report cross-site construction object-detection generalization across 11 sites and five unseen test sites; Wang et al. report PPE non-compliance detection with additional external evaluation on two unseen construction sites.
- CA4PPE and Yi et al. already model context-dependent requirements, visual relationships, and regulation-aligned compliance reasoning.

The defensible SRAC-PPE position is therefore much narrower:

> **A target-domain, worker-level risk-certification and feasibility study for a fixed PPE detector, testing whether false-clearance and uncontained-violation risks can be bounded with finite, acquisition-group-independent violation labels under explicitly defined source-to-target shift, while accounting for missed workers and policy/ground-truth separation.**

This is a candidate contribution, not a demonstrated result. The paper must compare established risk-control methods and strong calibrated/selective baselines. If adequate independent target-domain labels cannot be obtained, the manuscript must report the statistical infeasibility and remain a feasibility/audit study; it must not claim a validated safety guarantee.

## 2. Manuscript-ready Related Work (English draft)

### 2.1. PPE detection and the limits of detector-centric evaluation

Computer-vision-based PPE monitoring has progressed from conventional object detectors toward multi-stage recognition, transformer-based perception, and context-aware safety assessment. Recent systematic evidence syntheses show that YOLO-family detectors dominate the published PPE literature, while transformer-based methods remain less represented. They also identify recurring threats to external validity, including small or proprietary datasets, limited cross-dataset evaluation, class imbalance, incomplete reporting of precision and recall, and a shortage of field-deployment evidence [1]. Consequently, high mAP values on a single benchmark should not be interpreted as evidence that a system can safely clear an individual worker under operational conditions.

Recent detector-oriented work has improved the recognition of small or distant non-compliance cues. Wang et al. developed a multi-scale YOLOv10-based detector for five PPE non-compliance categories and additionally evaluated it on imagery from two previously unseen construction sites [2]. In a broader construction-object-detection setting, Seong et al. proposed Cross-Hard Negative Mining and evaluated generalization across 11 sites, including five unseen test sites, with evidence transferred across YOLO, Faster R-CNN, and DETR families [3]. These studies establish that cross-site detection and external-site evaluation are already active research directions. They also show why SRAC-PPE must not claim novelty merely from evaluating a detector on another dataset or from reporting site-separated mAP.

Detector-level robustness is nevertheless distinct from the reliability of a downstream safety decision. A detector may localize PPE objects accurately while failing to identify the worker to whom an item belongs, failing to account for workers it did not detect, or assigning a CLEAR decision despite insufficient evidence. Accordingly, detection metrics remain necessary diagnostic measures, but they are not substitutes for worker-level decision-risk estimands.

### 2.2. Worker-level compliance, association, and task context

PPE compliance is not equivalent to the independent detection of a worker and one or more PPE objects. The system must establish whether the relevant item is worn by the particular worker, whether the corresponding body region is observable, and whether the item is required for that worker's task or location. Context-aware reasoning is already represented in recent literature. CA4PPE combines object detection, scene recognition, and symbolic context-dependent safety rules [4], while Yi et al. use visual relationships and regulation-aligned scene graphs to assess PPE connection requirements in work-at-height scenarios [5]. Thus, scene context, rule-based reasoning, and worker–PPE relations cannot be presented as novel SRAC-PPE components by themselves.

Two 2026 studies create particularly close overlap with worker-level decision support. Vaghani's Sentry–Judge system uses a YOLOv11m screening stage and uncertainty-triggered SAM 3 verification for ambiguous PPE-absence cases. It reports worker-level false-alarm and detection-rate outcomes and analyses alternative worker–PPE association rules [6]. Its published limitations include a gating score derived from worker-detection confidence, empirically selected thresholds, and the need for a calibrated multi-term uncertainty score and transfer evaluation. The original article page now links to a correction notice (DOI: 10.3389/fbuil.2026.2099389), accepted on 18 December 2026. The correction page accessible during this audit did not expose the corrected text; therefore, the original article's numerical results and bibliographic details must be rechecked against the final corrected version before manuscript submission [18]. Zhang's TCSS-Net goes further by constructing anatomical worker topology, modelling visibility and PPE evidence, applying environmental-invariance and PPE-sensitivity counterfactual constraints, and producing worker-level safety decisions with visibility, degradation, and epistemic uncertainty plus manual review [7]. It reports worker-level macro-F1, alarm recall, false-alarm rate, ECE, Brier score, NLL, and review rate.

These papers invalidate broad claims that worker-level PPE assessment, uncertainty-aware review, anatomical association, or environment-aware safety reasoning are unprecedented. They do not, however, make all downstream risk questions equivalent. In particular, empirical false-alarm rates and calibration scores are not the same estimand as the probability of incorrectly clearing a true violation, and neither automatically provides a finite-sample upper confidence bound on that conditional risk.

### 2.3. Calibration, reproducibility, and operational robustness

Confidence calibration is important because a decision threshold based on an uncalibrated score does not have a stable probabilistic interpretation. Huseljic et al. systematically evaluated uncertainty calibration in pretrained object detectors, including behaviour under distributional changes and the treatment of missing object predictions [8]. Therefore, neither detector calibration under shift nor accounting for missed detections can be claimed as a new statistical concept in SRAC-PPE.

Within PPE monitoring, Akhazhanov et al. evaluated a two-stage person-detection and multi-label PPE-classification pipeline using 1,807 construction-site images and 7,580 person crops. Their protocol separated video recordings across partitions, trained the same classifier in three independent runs, selected attribute-specific validation thresholds, and assessed temperature scaling, ECE, camera-to-worker distance, worker density, and camera-acquisition conditions [9]. Importantly, their quantitative classifier evaluation did not include the upstream person-detector errors, missed workers, or end-to-end worker-level decision risk. This distinction leaves room for a carefully designed end-to-end risk evaluation, but it rules out claiming that repeated training, temperature scaling, or operational-stratum analysis is itself new in PPE research.

Calibration metrics such as ECE, Brier score, and NLL characterize aspects of probabilistic reliability; they do not, by themselves, guarantee that a prespecified conditional safety risk is below a user-defined tolerance. A system can have a modest average calibration error and still exhibit an unacceptable false-clearance rate in a rare but safety-critical subgroup. SRAC-PPE must therefore report calibration diagnostics as supporting evidence and treat explicit risk control as a separate inferential task.

### 2.4. Finite-sample risk control and distribution shift

Finite-sample risk control is an established area of statistical learning. Conformal Risk Control extends conformal prediction to bounded monotone losses and includes extensions for multiple risks and distribution shift [10]. The Learn-Then-Test framework formulates risk calibration as multiple testing and provides finite-sample guarantees for selecting predictive algorithms without retraining the underlying model [11]. More recently, Almeida et al. developed high-probability risk control under covariate shift by weighting calibration losses with importance weights; their evaluation includes synthetic fraud detection and image classification, not PPE compliance [12].

These methods establish that Bonferroni correction, exact binomial confidence limits, conformal risk control, and weighted risk calibration are not new SRAC-PPE theory. The relevant methodological question is how to define and validate the safety-specific loss, sampling unit, target population, and calibration/test relationship. A conventional one-sided Clopper–Pearson bound applied to independent target-domain violation units can provide a conservative finite-sample bound under the corresponding binomial/exchangeability assumptions. It does **not** automatically guarantee risk under arbitrary source-to-target or calibration-to-test distribution shift. If calibration and test units are drawn from different target distributions, the standard bound is not justified without additional assumptions or a shift-aware method.

The distinction is critical. SRAC-PPE can study a frozen source-trained detector on a shifted target domain and calibrate its decision threshold using a separate target-domain calibration sample. A target-domain risk bound is then defensible only for a target test population exchangeable with that calibration population at the prespecified independent sampling unit. A claim about a further unseen site, or about a target distribution that differs from the calibration sample, requires an explicit shift model and a justified method such as weighted risk control, together with support-overlap and density-ratio assumptions. Merely calling an external dataset “OOD” does not establish a distribution-shift guarantee.

### 2.5. Author's prior work and separation of contributions

The author's previous publications establish substantial parts of the SRAC-PPE research lineage. The 2025 RF-DETR decision-system paper reports the earlier PPE detector and decision-support programme [13]. X-RF-DETR already combines PPE detection with explainability and trustworthy decision-support concepts [14]. The 2026 YOLOv11m-versus-RF-DETRs paper reports an earlier detector comparison on the Y-PPE programme [15], while the BIM-integrated explainable-vision paper establishes a prior BIM/XAI safety-integration direction [16]. The author's publisher-screenshot record for a bidirectional multi-seed YOLO11m cross-domain paper is also a potential direct overlap; its complete byline, online-first date, and DOI metadata remain provisional in the publication audit and must be verified before it is cited as a formally published item [17].

Accordingly, SRAC-PPE must not present RF-DETR PPE detection, the Y-PPE dataset, detector/XAI integration, the YOLOv11m–RF-DETR comparison, BIM/XAI integration, multi-seed evaluation, or cross-domain PPE evaluation as newly invented contributions. These works should be cited to document provenance and prevent duplicate publication of earlier findings. The new paper must identify exactly which data, model outputs, analyses, and experiments are newly produced for SRAC-PPE.

## 3. Research gap and precise positioning

### 3.1. What is already addressed

The targeted review identifies established prior work in:
1. PPE object detection and explicit non-compliance detection.
2. Cross-dataset and cross-site construction object detection.
3. Person-centred PPE classification, repeated training, and probability calibration.
4. Worker-level PPE safety decisions, uncertainty modelling, and manual review.
5. Anatomical worker–PPE association and regulation/context-aware reasoning.
6. General finite-sample risk control, including extensions for covariate shift.

These areas are not valid novelty claims for SRAC-PPE in isolation.

### 3.2. The narrower unresolved question

Within the targeted search conducted for this revision, the closest PPE systems predominantly report empirical classification/detection metrics, worker-level false-alarm or alarm-recall measures, calibration diagnostics, and validation-selected decision thresholds. The review did not identify a directly equivalent PPE study that jointly operationalizes and empirically tests all of the following:

- a **conditional false-clearance risk** for workers who are independently adjudicated as violating a PPE requirement;
- an **uncontained-violation risk** that additionally counts ground-truth workers missed by the detector and erroneous runtime NOT_REQUIRED decisions;
- explicit separation between prospectively available runtime policy information and retrospective ground-truth labels;
- risk-threshold selection using a finite, independently sampled target-domain violation calibration set, with simultaneous uncertainty control over the prespecified threshold/risk family;
- a declared **NO FEASIBLE THRESHOLD / abstain** outcome when the available violation-label budget cannot support the requested risk tolerance; and
- a held-out evaluation whose acquisition groups are independent of score fitting and risk calibration, with a clearly stated target-domain exchangeability or shift assumption.

This is a **provisional application-and-evaluation gap**, not a claim that the underlying statistical tools are new. It remains subject to broader database searching and direct inspection of additional closely related studies. The novelty claim should be retained only if the completed experiments implement every relevant element and demonstrate a substantive result or a useful, reproducible feasibility boundary.

### 3.3. Proposed contribution statement (conditional)

> This study evaluates a fixed, previously trained PPE detector through a worker-level selective decision layer that separates runtime PPE-policy information from retrospective ground truth and explicitly accounts for undetected workers. Using independently sampled target-domain violation units, it assesses whether prespecified false-clearance and uncontained-violation risk tolerances can be supported with finite-sample confidence under a stated calibration-to-test sampling assumption. It further characterizes the relationship between target-label budget, attainable risk bounds, CLEAR coverage, and human-review burden, comparing the proposed operating policy with calibrated and selective baselines. The study does not propose a new detector architecture or a new general-purpose conformal-risk theorem.

This wording must be weakened if the study uses only image-level labels, non-independent frames, historical model scores, or a target calibration sample that is not exchangeable with the test population.

## 4. Risk estimands that must remain distinct

Let Y_i=1 indicate an independently adjudicated worker-level PPE violation in a context where the relevant PPE is required. Let D_i(t) be the decision at CLEAR threshold t.

- **False-clearance risk (FC):**
  R_FC(t) = P(D_i(t)=CLEAR | Y_i=1, PPE required).
- **Uncontained-violation risk (UC):**
  R_UC(t) = P(D_i(t) in {CLEAR, UNDETECTED, erroneous NOT_REQUIRED} | Y_i=1, PPE required).
- **Accepted-CLEAR violation proportion (AC):**
  R_AC(t) = P(Y_i=1 | D_i(t)=CLEAR).

An upper bound on R_FC does not bound R_AC. The latter requires a representative all-worker target-test sample and complete worker inventory; a violation-enriched or case-control sample cannot estimate it without appropriate sampling weights and a justified design.

The runtime policy input (REQUIRED / NOT_REQUIRED / UNKNOWN and its prospective source) must be distinct from the offline ground-truth requirement label. An UNKNOWN or conflicting runtime policy must not produce CLEAR. The evaluator may use retrospective truth to score the decision, but the deployed policy must never read that truth.

## 5. Statistical feasibility and the meaning of domain shift

The current candidate protocol considers two risk families (FC and UC), nine prespecified CLEAR thresholds, and family-wise delta=0.05. The committed exact-binomial planning script gives the following minimum independent violation counts for the FC target alpha_FC=0.05:

- 115 independent violation units if zero FC errors are observed;
- 159 independent violation units if one FC error is observed.

These are planning calculations, not measured performance, and they assume independent adjudicated violation units and the stated multiplicity correction. Multiple workers or frames from the same camera/video/acquisition group must not be counted as independent trials. The sampling unit and any cluster-aware alternative must be prespecified.

The existing harmonized Y-PPE nine-class archive contains only 14 no_helmet object annotations in 12 test images according to the current project audit. These are not independently adjudicated worker-level violations and cannot support the proposed risk guarantee. The 48-image public cross-dataset probe is image-level exploratory evidence, not worker-level target risk calibration. Thus the existing evidence does not meet the sample or label requirements for a confirmatory SRAC-PPE risk claim.

The paper must distinguish:
- **Source-to-target shift:** the frozen detector is evaluated on a target domain that differs from its training data.
- **Target calibration-to-test exchangeability:** the independent target calibration and target test units are sampled from the same target population. This is a separate assumption.
- **Cross-site generalization:** testing on sites not represented in model development or target calibration. This requires independently verified site provenance and cannot be inferred from random image splits or a single external dataset.

If target calibration and test are exchangeable within a defined target site/population, the paper may make a target-population-specific claim. It must not generalize that claim to arbitrary unseen sites. If calibration-to-test covariate shift is present, standard binomial bounds are insufficient; a shift-aware procedure and its assumptions must be explicitly justified.

## 6. Experimental requirements implied by the literature

1. **Freeze the detector and data lineage.** Preserve the original RF-DETR Small 17-class model identity. Do not conflate it with the separate harmonized nine-class Y-PPE archive or with historical YOLO11m results.
2. **Audit source overlap.** Document training-source provenance, exact/near duplicates, camera/session/video groups, and permission to use target data.
3. **Construct complete worker-level reference data.** Annotate every worker, including workers missed by the detector; independently record visibility, PPE wearing state, applicable task/site requirement, and indeterminate cases.
4. **Separate runtime policy from evaluation truth.** Runtime policy must come from a prospective rule source. Offline labels must not leak into deployment decisions.
5. **Use group-disjoint partitions.** Separate score fitting, target risk calibration, and final test by acquisition group; use site-disjoint partitions if claiming unseen-site generalization.
6. **Compare strong baselines.** Include a fixed detector threshold, a properly fitted/calibrated worker score, selective-review baselines at matched review budgets, and an established risk-control baseline (e.g., LTT/CRC). If using covariate-shift weighting, state and test the density-ratio/support assumptions.
7. **Report both safety and utility.** Report FC and UC counts/bounds, CLEAR coverage, REVIEW rate, detector-missed worker frequency, policy disagreement, per-site results, calibration diagnostics, and the sampling unit. Report AC only if the test sample is representative.
8. **Prespecify infeasibility.** If no threshold satisfies the risk constraints, disable automatic CLEAR and report NO FEASIBLE THRESHOLD. Do not relax the risk tolerance after observing test outcomes.

## 7. Claim-to-evidence rules

| Proposed claim | Current status | Evidence required before use |
|---|---|---|
| “The system is worker-level.” | Not yet established for SRAC-PPE. | Complete worker inventory and worker–PPE matching, including missed workers. |
| “The system is calibrated.” | Not established by the 48-image probe. | Proper worker-level calibration evaluation on a disjoint calibration/test design; report more than ECE alone. |
| “The system controls false-clearance risk.” | Not established. | Prespecified finite-sample bound on independent adjudicated target-domain violation units. |
| “The system is robust to domain shift.” | Not established. | Verified source/target provenance, target-site evaluation, and an explicit calibration/test shift assumption. |
| “The system generalizes to unseen sites.” | Not established. | Site-disjoint external test with source overlap audit; target calibration must not leak from the held-out site. |
| “The method works with limited labels.” | A research question only. | Empirical risk-bound/coverage/review curves over prespecified target-label budgets. |
| “The method is novel.” | Provisional. | Completed systematic or structured search, nearest-work comparison, and distinct new experimental evidence. |

## 8. Current evidence and readiness decision

**Current state:** literature and protocol work can proceed; confirmatory worker-level risk evaluation cannot yet be claimed.

- The frozen hosted model has been exercised on 48 public external images, but outcomes are image-level and do not provide worker-level risk labels.
- The current Y-PPE test annotation support (14 no_helmet objects in 12 images) is too small and not the required adjudicated worker-level violation sample.
- The target-source overlap and independent acquisition-group provenance remain unresolved.
- The worker-level policy/ground-truth separation exists as a research protocol and prototype patch, but the full data and inference pipeline has not been validated end-to-end on independent target-site data.
- No SRAC-PPE false-clearance bound, uncontained-risk bound, representative accepted-CLEAR risk, or matched-baseline result has been produced.

**Decision:** accept this Related Work and Research Gap as a versioned draft for further author review, but retain the empirical and publication-readiness gates as OPEN. Do not describe SRAC-PPE as submission-ready.

---

## 9. References

[1] A. Barlybayev, M. Milosz, N. Amangeldy, G. Li, B. Razakhova, A. Tazhibay, A. Nazyrova, and Z. Lamasheva, “Systematic Review of Computer-Vision Technologies for Personal Protective Equipment Compliance Monitoring,” *Computers*, vol. 15, no. 6, Art. 388, 2026, doi: 10.3390/computers15060388.

[2] S. Wang et al., “YOLOv10-based multi-scale variant object detection for multi-category PPE non-compliance monitoring on construction sites,” *Scientific Reports*, vol. 16, Art. 24591, 2026, doi: 10.1038/s41598-026-53052-y.

[3] J. Seong, H.-S. Kim, and H.-J. Jung, “Improving cross-site generalization in construction object detection via hard negative mining,” *Automation in Construction*, vol. 182, Art. 106761, 2026, doi: 10.1016/j.autcon.2026.106761.

[4] A. Bouguessa, I. Bekki, M. A. Daoud, and S. A. M. Mostefaoui, “A hybrid perception–reasoning architecture for context-aware personal protective equipment compliance assessment,” *Engineering Applications of Artificial Intelligence*, vol. 181, Part 7, Art. 115725, 2026, doi: 10.1016/j.engappai.2026.115725.

[5] W. Yi, W. Xu, and Y. Tan, “Regulation-aligned PPE compliance assessment for work-at-height using visual relationships and scene graph reasoning,” *Advanced Engineering Informatics*, vol. 74, Part A, Art. 104612, 2026, doi: 10.1016/j.aei.2026.104612.

[6] B. Vaghani, “Construction safety AI that knows what it doesn’t see: a Sentry–Judge hybrid for PPE absence detection,” *Frontiers in Built Environment*, vol. 12, Art. 1976288, 2026, doi: 10.3389/fbuil.2026.1976288.

[7] Z. Zhang, “Visual detection of workers’ personal protective equipment for underground construction safety management,” *Frontiers in Earth Science*, vol. 14, Art. 1878141, 2026, doi: 10.3389/feart.2026.1878141.

[8] D. Huseljic, M. Herde, P. Hahn, M. Müjde, and B. Sick, “Systematic Evaluation of Uncertainty Calibration in Pretrained Object Detectors,” *International Journal of Computer Vision*, vol. 133, pp. 1033–1047, 2025, doi: 10.1007/s11263-024-02219-z.

[9] S. Akhazhanov, A. Sarsembayeva, O. Bibalayev, A. Omarov, M. Bekov, D. Mikhailov, and Z. Zhamaladinova, “Multi-Label PPE Classification from Construction-Site Person Crops: Calibration, Reproducibility, and Operational Robustness,” *Buildings*, vol. 16, no. 17, Art. 3536, 2026, doi: 10.3390/buildings16173536.

[10] A. N. Angelopoulos, S. Bates, A. Fisch, L. Lei, and T. Schuster, “Conformal Risk Control,” in *International Conference on Learning Representations (ICLR)*, 2024.

[11] A. N. Angelopoulos, S. Bates, E. J. Candès, M. I. Jordan, and L. Lei, “Learn-then-Test: Calibrating Predictive Algorithms to Achieve Risk Control,” *The Annals of Applied Statistics*, vol. 19, no. 2, 2025, doi: 10.1214/24-AOAS1998.

[12] D. C. Almeida, J. Bravo, J. Bono, P. Bizarro, and M. A. T. Figueiredo, “High Probability Risk Control Under Covariate Shift,” *Proceedings of Machine Learning Research*, vol. 266, pp. 133–152, 2025.

[13] E. Al-Tayar, M. A. Saeed, and A. Saif, “AI-Driven RF-DETR Decision System for Real-Time PPE Monitoring in Yemen’s Development Projects,” in *2025 International Conference on Decision Aid Sciences and Applications (DASA)*, IEEE, 2025, pp. 204–208, doi: 10.1109/DASA68193.2025.11499131.

[14] E. Al-Tayar, S. A. Al-Azazi, and M. A. Saeed, “X-RF-DETR: A Framework for Explainable and Trustworthy PPE Decision Support,” in *2025 International Conference on Decision Aid Sciences and Applications (DASA)*, IEEE, 2025, pp. 1048–1052, doi: 10.1109/DASA68193.2025.11498849.

[15] E. Al-Tayar et al., “PPE Detection in Yemeni Construction Sites: YOLOv11m vs. RF-DETRs,” in *2026 6th International Conference on Emerging Smart Technologies and Applications (eSmarTA)*, IEEE, 2026, doi: 10.1109/ESMARTA70636.2026.11652190.

[16] E. Al-Tayar et al., “BIM-Integrated Explainable Vision for Real-Time PPE Safety in Yemen’s Construction Sector,” in *2026 6th International Conference on Emerging Smart Technologies and Applications (eSmarTA)*, IEEE, 2026, doi: 10.1109/ESMARTA70636.2026.11652079.

[17] E. N. G. O. Al-Tayar, “Cross-domain reliability of YOLO11m for safety-critical PPE monitoring: A multi-seed bidirectional evaluation,” *Results in Engineering*, vol. 33, Art. 114954, issue date March 2027, doi: 10.1016/j.rineng.2026.114954. **Provisional author-publication record:** the author-supplied publisher screenshot is recorded in the publication audit; verify the complete author byline, online-first date, and DOI metadata before using this as a formally published item. Because the issue date is after the current evidence cut-off, do not describe the March 2027 issue as already published as of 28 December 2026.

### Bibliographic and scope notes
- The literature search above is targeted and source-led, not a PRISMA review or exhaustive Scopus/Web of Science search. It cannot establish worldwide priority.
- Publisher claims and metrics are attributed to the original studies; they have not been independently reproduced here.
- Reference [2] and [3] support prior PPE/cross-site detection work, not worker-level risk guarantees.
- Reference [7] is a close worker-level uncertainty/review competitor; reference [6] is a close selective verification competitor. A correction notice for [6] was accepted on 18 December 2026; its accessible record did not expose the corrected text at the audit cut-off. Recheck the final corrected article before using its numerical outcomes.
- Reference [17] is provisional and must not be inserted into the final bibliography until its publication status is resolved.


[18] B. Vaghani, “Correction: Construction safety AI that knows what it doesn’t see: a Sentry–Judge hybrid for PPE absence detection,” *Frontiers in Built Environment*, correction notice, doi: 10.3389/fbuil.2026.2099389. The publisher record shows acceptance on 18 December 2026; the accessible correction page did not expose the corrected text at this audit cut-off.


## 2026-12-29 — Critical competitor update: Feng et al. (2026)

A new primary-publisher result was identified and the full article page was inspected:

Feng, M., Wang, G., & Chen, Y. (2026). *Auditable Worker-Centered PPE Compliance for Industrial Vision: Ownership-Margin Calibration and Safety-Constrained Selective Decision-Making*. Applied Sciences, 16(22), 11324. https://doi.org/10.3390/app162211324. Published 15 November 2026.

### Direct overlap (material novelty collision)

This paper already demonstrates:
- end-to-end worker-level PPE compliance decisions, rather than object mAP alone;
- explicit one-owner PPE-to-worker association and ownership ambiguity/margins;
- independently annotated worker state and ownership, two annotators plus adjudicator;
- missed-worker accounting and detection coverage;
- selective manual review at a fixed 20% detected-worker quota;
- a frozen correctness ranker and calibration of worker decision reliability;
- safety-constrained selective decision thresholds and held-out risk/coverage;
- external Construction-PPE evaluation and explicit limits on cross-site transfer.

The study reports source-primary end-to-end compliant F1 and worker-detection coverage across YOLO11n/YOLO26n seeds, relation-assignment audits, matched-review comparisons, and a substantial source-to-external detection gap. These claims are attributed to the publisher article and are not independently reproduced here.

### Consequence for SRAC-PPE positioning

The former broad contribution wording—worker-level PPE decisions, ownership-aware evidence, missed-worker accounting, calibration, selective review, or safety-constrained approval—is no longer a defensible novelty claim by itself. The Related Work section must explicitly compare Feng et al. alongside Sentry–Judge and TCSS-Net.

A potentially distinguishable question remains: whether the registered *conditional* false-clearance risk and *uncontained-violation* risk can be simultaneously certified with prespecified finite-sample upper bounds for a single authorized site, using independent acquisition-component sampling and an explicit offline/runtime policy separation, while including erroneous NOT_REQUIRED routing and missed index workers. However, this is only a narrower candidate contribution. Feng et al. already use a safety-constrained selective decision and a held-out image-cluster-robust upper bound, so SRAC-PPE must compare the exact risk estimands, sampling unit, multiplicity control, threshold-selection rule, assumptions and failure conditions. Do not claim that prior work lacks risk bounds or safety constraints.

### Mandatory Stage 02 actions

1. Add Feng et al. to the claim–evidence matrix and competitor comparison table.
2. Inspect its full methods, supplementary material, risk-bound construction and definitions of unsafe approval/automatic error. Identify any mathematical or empirical overlap with SRAC-PPE's FC/UC definitions.
3. Compare its group-level sampling and upper-bound procedure with the registered independent violation-level Clopper–Pearson/Bonferroni procedure. Do not presume one is stronger; compare assumptions and estimands.
4. Re-evaluate whether SRAC-PPE offers a substantive methodological contribution beyond a different detector/site/label frame. If not, narrow it to a replication/transportability/feasibility study or stop a novelty claim.
5. Update title and abstract only after this comparison and before journal selection.

**Status impact:** Stage 02 remains DRAFT/PARTIAL; novelty boundary is reopened for this specific collision. No manuscript claim of priority or superiority is authorized.


### Estimand-level distinction established from the full methods

The Feng et al. SC-SRR method explicitly defines its calibration target as the false-compliance fraction among **all automatic decisions**, using an image-cluster-robust standard-error upper bound. The article explicitly cautions that the bound is an internal selection criterion after searching multiple risk-priority weights and thresholds, not a post-selection 95% guarantee and not a distribution-free/conformal or cross-site guarantee. Its separate manual-test outcomes include false compliance among automatic decisions and matched review comparisons.

SRAC-PPE v1.0 instead defines:
- (R_{FC}=P(D=mathrm{CLEAR}mid V)): false-clearance probability conditional on a true required-helmet violation;
- (R_{UC}=P(Din{mathrm{CLEAR},mathrm{UNDETECTED},mathrm{NOT_REQUIRED}}mid V)): probability a true violation is not automatically contained;
- (R_{AC}=P(Vmid D=mathrm{CLEAR})): violation proportion among cleared workers, only for a representative all-worker sample.

These are not interchangeable denominators. In particular, a bound on false compliance among all automatic decisions does not by itself bound conditional false clearance among true violations, and neither implies accepted-CLEAR violation proportion without prevalence/representative sampling. This is a defensible estimand-level distinction only if the SRAC sampling design, exchangeability, complete worker inventory, independent task-mandate adjudication and missed-worker accounting are actually implemented.

The registered SRAC calibration/test design uses fixed violation quotas, independent acquisition components, a prespecified finite threshold family, separate score-fit/calibration/test partitions and exact one-sided Clopper–Pearson limits with Bonferroni multiplicity. This is a different statistical construction from the image-cluster-robust standard-error criterion in Feng et al. It is not automatically superior: SRAC's exact binomial coverage depends on independent violation-level sampling and calibration-to-test exchangeability within the target population; its one-site design cannot certify arbitrary domain shift or unseen-site risk. Feng et al. evaluate a different worker/compliance task and multiple source/external datasets, so numerical metrics are not head-to-head comparable.

### Supplementary-material limitation

The publisher page links a 10.679 MB supplementary ZIP, but the supplementary archive's internal files and detailed S4 paired intervals were not retrieved in this audit. The full main-article methods/results were inspected. The supplementary comparison remains a required Stage 02 task; do not describe it as reviewed.


### Exact SC-SRR procedure and observed boundary (publisher Methods §§3.7–3.9; Results §4.3)

The publisher's current article text specifies a cross-fitted worker correctness probability (q_i), a cross-fitted false-compliance probability (r_i^{FC}), and priority (u_i(\lambda)=1-q_i+\lambda r_i^{FC}), with (lambda\in\{1,2,3,5,10,20,50\}). Five filename-sequence-grouped inner-validation folds generate out-of-fold estimates; candidate review fractions are searched from 0% to 60% in one-percentage-point increments.

For calibration image (g), (A_g) is the number of automatic decisions and (F_g) the false-compliance count. The pooled target is (hat r=\sum_gF_g/\sum_gA_g), and the stated one-sided cluster-robust upper bound is
[
U_{0.95}=\hat r+1.645\frac{\sqrt{\frac{G}{G-1}\sum_g(F_g-\hat r A_g)^2}}{\sum_g A_g}.
]
The chosen policy is the smallest review fraction satisfying (U_{0.95}\le\alpha), with calibration error breaking ties among feasible (lambda). Because the same calibration data search multiple (lambda) and thresholds, the authors explicitly treat this as an internal selection criterion, **not** a post-selection 95% guarantee. It is also not distribution-free or cross-site.

The denominator is all automatic decisions (automatic approvals plus alarms), not only automatic approvals and not all truly violating workers. The paper explicitly states this distinction and reports that the illustrative 4% calibration target is not a bound on the fraction of non-compliant workers incorrectly approved. On the manual primary samples, the 4% target yielded 3–4 false approvals among 155–179 automatic decisions with definite labels, plus one missed non-compliant worker per run; most paired false-compliance intervals include zero. This empirically reinforces that its calibration target cannot be reinterpreted as (P(\mathrm{CLEAR}\mid V)).

### Direct comparison with registered SRAC-PPE v1.0

| Dimension | Feng et al. SC-SRR | SRAC-PPE v1.0 |
|---|---|---|
| Target denominator | False-compliance fraction among all automatic decisions | FC and UC conditional on true required-helmet violations |
| Missed people | Reported separately; not in the detected-worker review score | UNDETECTED included in UC numerator through complete worker inventory |
| Erroneous exemption | Not the registered SRAC policy/GT mismatch estimand | Erroneous NOT_REQUIRED explicitly included in UC |
| Threshold/priority selection | Joint search over 7 λ values and 61 review fractions | Fixed finite clearance-threshold family; select only if both FC and UC simultaneous bounds pass |
| Calibration uncertainty | Image-cluster-robust SE upper bound | One-sided exact Clopper–Pearson limits with Bonferroni across 2M risk-threshold combinations |
| Post-selection statement | Explicitly internal criterion; no post-selection 95% guarantee | Simultaneous finite-family guarantee only if registered sampling and model assumptions hold |
| Inference scope | Source-domain calibration/locked test plus external transfer evaluation; no cross-site guarantee | One authorized site and its prespecified target population; no arbitrary unseen-site guarantee |

This table describes different designs, not a superiority ranking. SRAC's proposed inference is not automatically stronger: its exact binomial coverage requires genuinely independent violation-level sampling and calibration-to-test exchangeability; any within-cluster dependence or outcome-dependent selection invalidates the simple binomial interpretation. SRAC also cannot claim population (R_{AC}) without a representative all-worker test sample.

### Consequence for novelty decision

A possible contribution is limited to the *joint conditional FC/UC risk estimands and their prespecified finite-family exact-bound decision rule*, with explicit offline/runtime policy separation and failure accounting. These are not established as novel until the supplementary archive, Sentry–Judge correction, TCSS-Net definitions and structured database searches are completed. If the required assumptions or field design are infeasible, the paper must be positioned as a prespecified one-site feasibility/replication study, not a new trustworthy-AI risk-control method.


## Additional 2025–2026 competitor update — 29 December 2026

### Calibration and operational robustness are already addressed in PPE classification

Akhazhanov et al. (2026), *Multi-Label PPE Classification from Construction-Site Person Crops*, Buildings 16(17), 3536, DOI 10.3390/buildings16173536, reports a one-site YOLO26s–MobileNetV3 pipeline evaluated on 1,807 images and 7,580 worker crops. Source recordings/camera locations are partitioned before crop extraction, three independent seeds are run, temperature scaling is fitted on validation data, and test ECE is reported. The study stratifies results by camera distance, worker density and exposure. It shows that calibration is attribute-dependent: helmet ECE is nearly unchanged (0.1112 to 0.1110), while some other attributes worsen. The quantitative classifier evaluation uses ground-truth person crops, so the paper also explicitly distinguishes classifier results from potential upstream person-detector misses. Consequently, generic calibration, repeat-seed reproducibility, recording-level leakage control and operational-condition stratification cannot be claimed as SRAC novelties.

### Worker-level uncertainty-aware safety decisions are already addressed

Zhang (2026), *Visual detection of workers’ personal protective equipment for underground construction safety management*, Frontiers in Earth Science 14, 1878141, DOI 10.3389/feart.2026.1878141, introduces TCSS-Net with anatomical topology, worker-equipment association, visibility and degradation uncertainty, Monte Carlo epistemic uncertainty, worker-level risk decisions, an uncertainty-calibration loss and manual review. Its reported evaluation includes ECE, Brier score, NLL and review rate. This directly overlaps broad SRAC claims around uncertainty-aware worker-level decisions, abstention and human review. Its risk metrics and underground multi-PPE task are not the same as SRAC's conditional required-helmet FC/UC estimands; no direct numerical superiority comparison is justified.

### Cross-dataset helmet transfer and pose-guided matching are already addressed

Akhtamov et al. (2026), *A lightweight pose-guided fusion approach for accurate safety helmet compliance monitoring on edge devices*, Scientific Reports 16, 30945, DOI 10.1038/s41598-026-66580-4, combines a shared YOLO11 backbone with head-related pose and helmet detection, evaluates on SHWD and SHEL5K without fine-tuning, and reports Jetson edge performance. Its code is archived at DOI 10.5281/zenodo.21504747. Zhang et al. (2025), *Detection of helmet use among construction workers via helmet-head region matching and state tracking*, Automation in Construction 171, 105987, DOI 10.1016/j.autcon.2025.105987, combines YOLOv9, YoloPose and StrongSORT for helmet-head matching and temporal worker-state tracking. Thus generic cross-dataset helmet evaluation, pose-guided association and temporal state tracking are not new SRAC claims.

### Revised contribution boundary

The candidate SRAC contribution is now restricted to testing a prespecified joint decision criterion for two *conditional* risks among independently sampled true required-helmet violations:
[
R_{FC}=P(D=\mathrm{CLEAR}\mid V),\qquad
R_{UC}=P(D\in\{\mathrm{CLEAR},\mathrm{UNDETECTED},\mathrm{NOT\_REQUIRED}\}\mid V),
]
with a fixed finite threshold family, simultaneous one-sided exact bounds, a review-budget constraint and explicit offline/runtime policy separation. The distinct denominators must be contrasted with Feng et al.'s false-compliance fraction among all automatic decisions and with TCSS-Net's reported alarm/calibration metrics. This remains a candidate contribution, not a verified novelty or superiority claim. It is conditional on valid independent-component sampling, a defensible superpopulation/exchangeability interpretation, complete worker inventory, independent task-mandate adjudication and a one-site target population. If those assumptions are not met, report an empirical feasibility/replication study rather than risk certification.

**Literature search status:** targeted publisher review updated; authenticated Scopus and Web of Science searches remain unperformed. Do not call this a systematic review.


### Generic finite-sample selective-risk certification is established

Dong, Hao and Shinnou (2026), *Fixed-Sequence Confidence-Interval Calibration for Finite-Sample Selective Risk Control*, Stats 9(5), 109, DOI 10.3390/stats9050109, formulates selective prediction as controlling error conditional on acceptance. It uses pre-specified ordered thresholds and one-sided Hoeffding or exact Clopper–Pearson upper bounds, stopping at the first uncertified threshold. Under iid calibration and deployment samples, the authors state a finite-sample high-probability guarantee for the returned threshold without requiring monotonicity of population risk across thresholds. Their experiments are in LLM question answering, but the statistical framework is directly relevant.

This work precludes claiming novelty for the general concept of finite-sample selective risk control, Clopper–Pearson-based threshold certification, or abstention when no threshold is certified. SRAC v1.0 instead applies a fixed nine-threshold family with Bonferroni control across two PPE-specific conditional endpoints (FC and UC), plus a separate locked test. The statistical construction differs from CIC's fixed-sequence stopping rule and single acceptance-conditioned error target. Neither is presumed superior. SRAC's potential contribution is limited to the PPE-specific dual-risk outcome construction and the empirical validation of its acquisition-component/worker sampling and runtime-policy separation. It is not a new confidence-bound theorem.

CIC's iid calibration/deployment assumption also sharpens the SRAC inferential gate: the one-site acquisition-component design must justify a superpopulation/exchangeability interpretation for the binomial limits. A fixed finite site frame sampled without replacement does not automatically inherit the iid guarantee. If that assumption is not defensible, the manuscript must qualify or revise its inferential target before data collection; do not imply distribution-free protection against arbitrary site/time shift.


### Relationship to the registered B5 fixed-sequence comparator

The immutable Stage 03 v1.0 protocol already includes B5, a fixed-sequence comparator. At each prespecified threshold in ascending order, B5 evaluates the maximum of the exact lower-tail binomial probabilities for FC and UC at their respective null boundaries; it continues only while both endpoints jointly pass and stops at the first failure. This is a two-endpoint union-null test over a fixed ordered threshold family. It is therefore directly related to, and must be discussed alongside, Dong, Hao and Shinnou's 2026 confidence-interval calibration (CIC), which uses one-sided Hoeffding or exact Clopper–Pearson bounds and fixed-sequence certification for a single acceptance-conditioned risk under iid calibration/deployment samples.

The protocol distinction is precise: B4 uses Bonferroni-adjusted simultaneous upper limits for both FC and UC across the complete nine-threshold family; B5 uses a prespecified fixed-sequence testing rule on the joint two-risk null; B6 is the registered FC-only expected-loss comparator. The existence of CIC means the fixed-sequence principle itself is not novel. B5 is a protocol-defined comparator, not an SRAC contribution. Any empirical comparison must retain the frozen protocol, report each method's native operating point and assumptions, and avoid claiming that one procedure is uniformly stronger. Do not modify the registered protocol post hoc to imitate CIC.


## Additional 2026 competitor screening — 29 December 2026

The targeted publisher review was expanded to include several direct overlaps that further narrow the contribution boundary.

- **Domain adaptation:** Wang (2026), *Domain-adaptive Faster R-CNN for non-PPE identification on construction sites from body-worn and general images*, Scientific Reports 16, 4793, DOI 10.1038/s41598-026-35148-7. The study uses image- and instance-level adversarial domain classifiers, a general-context source and a fully labelled construction-site target, and reports 86.84% mAP at approximately 33 FPS. The target data are labelled and used in training; do not describe this as unsupervised adaptation.
- **Task-specific context and ontology:** Liang et al. (2026), *Gaze-guided activity recognition for task-specific personal protective equipment compliance monitoring in hot work*, Advanced Engineering Informatics 70, 104211, DOI 10.1016/j.aei.2025.104211. Gaze-based task recognition selects PPE requirements dynamically, and ontology reasoning links wearing-state assessment to alerts, rectification tracking and reports.
- **Rule-aligned scene graphs:** Yi et al. (2026), *Regulation-aligned PPE compliance assessment for work-at-height using visual relationships and scene graph reasoning*, Advanced Engineering Informatics 74, Part A, 104612, DOI 10.1016/j.aei.2026.104612. The method combines YOLOv11, visual relations and rule graphs to identify missing required PPE links with structured evidence.
- **Context-aware fusion:** Bouguessa et al. (2026), CA4PPE, Engineering Applications of Artificial Intelligence 181, Part 7, 115725, DOI 10.1016/j.engappai.2026.115725. It combines YOLO and RT-DETR fusion, scene recognition and symbolic PPE rules.
- **Multi-site harness-use compliance:** Yao et al. (2026), *A Vision-Based Sensing Framework for PPE Detection and Safety Harness Compliance Recognition in High-Formwork Construction Environments Using YOLO-ILB*, Sensors 26(13), 4147, DOI 10.3390/s26134147. The publisher reports data from 17 construction sites and a field harness-anchoring compliance evaluation.
- **Multi-category violations:** Wang et al. (2026), YOLOv10-based multi-scale PPE non-compliance detection, Scientific Reports 16, 24591, DOI 10.1038/s41598-026-53052-y. It evaluates five violation classes on 4,060 images and reports sensitivity to data partitioning, far-field views and worker overlap.
- **Helmet benchmark and edge inference:** Liao et al. (2026), HWD2024, *Concurrency and Computation: Practice and Experience* 38(7), e70692, DOI 10.1002/cpe.70692; 5,416 samples, nine classes and an edge-oriented YOLO-RPA detector.

These studies mean that task-specific PPE rules, ontology/scene-graph reasoning, cross-domain adaptation, multi-site field sensing, worker–equipment relation reasoning and multi-class non-compliance detection are all established directions. They do not, based on the reviewed material, report the registered SRAC dual conditional FC/UC risk certification. That absence is not proof of novelty; the remaining distinction is a candidate estimand/inference comparison only.

**Evidence status:** primary publisher pages/metadata were inspected for the records above where accessible; this is still a targeted review, not an authenticated Scopus/WoS systematic search.



### Integrated synthesis for the main manuscript — working text

**Context-aware and relation-aware PPE compliance.** Recent studies increasingly formulate PPE compliance as a contextual and relational decision rather than simple object presence. Liang et al. [20] combine gaze-guided activity recognition with task-specific PPE rules and ontology-based reasoning, linking visual assessment to alerts and rectification tracking in hot-work scenarios. Yi et al. [21] construct visual relationship representations and scene graphs and compare them with regulation-derived rule graphs to identify missing or incorrect PPE-use relations in work-at-height settings. CA4PPE similarly combines YOLO/RT-DETR perception, scene recognition and symbolic context-dependent rules [22]. Beyond helmets, Yao et al. [23] evaluate safety-harness anchoring states and multi-worker hook association using data collected across multiple construction sites. These studies establish prior art for task-aware requirements, worker–equipment relations, rule-based compliance reasoning and field-oriented PPE-use assessment. Accordingly, SRAC-PPE should not claim novelty in context-aware PPE reasoning or worker-level compliance decisions. Its potential distinction is the explicit statistical target used to assess the downstream decision policy, not the existence of a context or reasoning layer.

**Domain adaptation, detection robustness and edge deployment.** Domain shift and limited target-domain PPE data have also been addressed directly. Wang [19] applies image-level and instance-level adversarial domain adaptation to non-PPE detection using a general-context source and a fully labelled construction-site target; the target labels contribute to training, so the study should not be described as unsupervised target adaptation. Multi-category non-compliance detection has been studied on five violation classes with condition-based analysis of far-field views and worker overlap [24], while HWD2024 provides a multi-class helmet-wearing benchmark and an edge-oriented detector [25]. Together with earlier cross-dataset helmet studies, these works preclude claims that PPE detection under domain shift, multi-category violation detection or edge deployment is itself new. A single-site SRAC evaluation must define its source-to-target shift empirically and must not imply broad unseen-site generalization from one target site.

**Selective risk and the remaining statistical question.** Worker-level uncertainty-aware PPE decisions and referral mechanisms are already represented by TCSS-Net and Sentry–Judge, while fixed-sequence finite-sample selective-risk certification is established in general machine learning through CIC. The registered SRAC protocol therefore treats B4 (Bonferroni simultaneous FC/UC limits) and B5 (fixed-sequence joint FC/UC test) as established statistical procedures applied to a PPE-specific outcome construction, not as new theory. The remaining research question is whether the joint conditional endpoints
(\mathrm{FC}=P(\mathrm{CLEAR}\mid V)\) and
(\mathrm{UC}=P(\mathrm{CLEAR}\cup\mathrm{UNDETECTED}\cup\mathrm{NOT\_REQUIRED}\mid V)\)
provide a meaningful and empirically useful safety estimand when violations are sampled at the acquisition-component level, missed workers and erroneous exemptions are retained, and the selected threshold is evaluated on a separate locked sample. The exact denominator, sampling unit, nested-loss definition, multiplicity procedure and iid/exchangeability assumptions must be stated beside every comparison. No superiority or priority claim is justified before the direct baseline evaluation and authenticated database search.

### Bibliographic additions for the 29 December 2026 screening update

[19] S. Wang, “Domain-adaptive Faster R-CNN for non-PPE identification on construction sites from body-worn and general images,” *Scientific Reports*, vol. 16, Art. no. 4793, 2026, doi: 10.1038/s41598-026-35148-7.

[20] Y. Liang, R. Cai, J. Li, W. Yi, H. Xue, and Y. Tan, “Gaze-guided activity recognition for task-specific personal protective equipment compliance monitoring in hot work: An ontology-computer vision approach,” *Advanced Engineering Informatics*, vol. 70, Art. no. 104211, 2026, doi: 10.1016/j.aei.2025.104211.

[21] W. Yi, W. Xu, and Y. Tan, “Regulation-aligned PPE compliance assessment for work-at-height using visual relationships and scene graph reasoning,” *Advanced Engineering Informatics*, vol. 74, Part A, Art. no. 104612, 2026, doi: 10.1016/j.aei.2026.104612.

[22] A. Bouguessa, I. Bekki, M. A. Daoud, and S. A. M. Mostefaoui, “A hybrid perception–reasoning architecture for context-aware personal protective equipment compliance assessment,” *Engineering Applications of Artificial Intelligence*, vol. 181, Part 7, Art. no. 115725, 2026, doi: 10.1016/j.engappai.2026.115725.

[23] G. Yao, L. Liu, Y. Yang, and X. Cai, “A vision-based sensing framework for PPE detection and safety harness compliance recognition in high-formwork construction environments using YOLO-ILB,” *Sensors*, vol. 26, no. 13, Art. no. 4147, 2026, doi: 10.3390/s26134147.

[24] S. Wang, H. Kim, J. Yeo, and J. Kim, “YOLOv10-based multi-scale variant object detection for multi-category PPE non-compliance monitoring on construction sites,” *Scientific Reports*, vol. 16, Art. no. 24591, 2026, doi: 10.1038/s41598-026-53052-y.

[25] L. Liao, L. Chen, B. Zhang, X. Liu, W. Yan, and Y. Yu, “Dataset and approach for helmet-wearing detection with edge devices at construction sites,” *Concurrency and Computation: Practice and Experience*, vol. 38, no. 7, Art. no. e70692, 2026, doi: 10.1002/cpe.70692.

**Editorial instruction:** add these entries to the manuscript reference list only after checking that each corresponding citation is integrated into the main Related Work narrative. Do not cite search snippets as a substitute for the publisher full text.
