# Independent audit of Reviewer 2, Comment 1 (R2.1)

Date: 14 December 2026  
Repository: EZZALDEEN049/Y-PPE-Detection-RFDETR  
Branch: revision/stage12  
Disposition: **ADDRESSED BY REVISED FRAMING AND EXPLICIT COMPARATIVE POSITIONING**

## 1. Original reviewer request

The reviewer requested a clearer explanation of the study's innovation relative to existing cross-domain object detection and construction-site domain-adaptation research, specifically asking what analytical capability the evaluation design adds beyond applying an existing YOLO11m model to two datasets.

## 2. Evidence inspected

- G06 Abstract, Introduction contributions, §1.1 Related work and research gap, and Conclusion.
- G07 point-by-point response, R2.1.
- References [3], [4], [11]–[13], [30], and [31] in G06.
- Primary publisher/index records for the reviewer-suggested and directly relevant studies: [Wang et al. (2025), Journal of Construction Engineering and Management](https://doi.org/10.1061/JCEMD4.COENG-16760); [Wang (2025), Scientific Reports](https://doi.org/10.1038/s41598-025-12468-8); and [Seong et al. (2026), Automation in Construction](https://doi.org/10.1016/j.autcon.2026.106761).

## 3. Manuscript-to-response alignment

### A. The study's contribution is explicitly bounded

G06 states that the paper is not a new detector, domain-adaptation method, or first demonstration of domain shift. It identifies the contribution as a deployment-oriented reliability evaluation under a frozen YOLO11m protocol. This avoids overstating algorithmic novelty.

### B. The analytical capability is identifiable in the manuscript

The Abstract, Introduction contributions, and §1.1 jointly describe:
- bidirectional zero-shot in-domain versus cross-domain mAP50:95 gaps;
- three fixed training seeds per source domain;
- separation of low in-domain PPE-negative-state recall from additional cross-domain recall loss;
- class-specific and three-seed consensus-miss analysis; and
- checkpoint-policy and split/source-dependence sensitivity analyses.

This is a coherent evaluation design. Its specific value is to separate aggregate transfer degradation from safety-class failures already present in-domain, and to test whether the observed patterns persist across the completed seeds and prespecified sensitivity checks. It should not be called a new formal evaluation framework unless a separate formal specification is added.

### C. Comparison with relevant literature

G06 discusses the two reviewer-suggested YOLOv10 papers [30,31] in terms of camera perspectives, detector/backbone comparisons, and multiple PPE-negative categories. The primary records support these descriptions: Wang et al. [30] compare convolutional and transformer backbones using surveillance and body-worn imagery and report validation on four benchmark datasets; Wang [31] evaluates multiple PPE-negative categories using surveillance, body-worn, and public benchmark imagery.

G06 also discusses Seong et al. [3] and Cross-HNM, which evaluates cross-site generalization across 11 sites and five unseen test sites and reports transfer across YOLOv11, Faster R-CNN, and DETR. This provides a direct contrast with the present fixed-architecture, bidirectional zero-shot evaluation. Prior adaptation studies [4,11–13] are also positioned as a different research objective.

The manuscript appropriately declines direct numerical comparison because datasets, class definitions, annotation policies, and evaluation protocols differ. It also explicitly cautions that non-shoes in [31] is not assumed semantically equivalent to the dataset-defined no_boots category.

## 4. Assessment

The existing G06 text substantively addresses the reviewer. The G07 response has been strengthened to map each comparative distinction to the manuscript: reviewer-suggested YOLOv10 studies, Cross-HNM and domain adaptation, the specific analytical estimands, and the boundaries of the contribution. The revised response does not claim algorithmic novelty or architecture-independent conclusions.

## 5. Remaining limitation

The study remains YOLO11m-only and uses two filtered datasets. The contribution is therefore an empirical reliability-evaluation design under the stated protocol, not a universal framework validated across architectures or construction domains. This limitation is already explicit in G06 §§2.1, 4.1, and the Conclusion.

## 6. Audit decision

- R2.1: **Addressed by revised framing and comparative positioning.**
- G06 manuscript: no content change was required; its Abstract, Introduction, related-work comparison, and Conclusion already support the revised response.
- G07: response strengthened to make the comparison explicit and evidence-bounded.
- No new experiments, model inference, training, or metric recomputation were performed.
- Next reviewer comment in sequence: R2.2 (single-architecture generalizability).