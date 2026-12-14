# G06 v04 — Evidence-grounded R1.3 and AI-disclosure patch

**Date:** 14 December 2026  
**Target manuscript:** `RINENG-D-26-23702_G06_Editable_Manuscript_v04_2026-12-14.docx`  
**Target supplement:** `RINENG-D-26-23702_G06_Supplementary_Methods_v04_2026-12-14.docx`  
**Status:** Draft patch for integration; not yet inserted into either Word file and not author-approved.  
**Purpose:** Resolve two verified manuscript gaps before final G06 freeze: the R1.3 critical literature synthesis and disclosure of AI-assisted manuscript/research-process use.

## 1. Source verification

The two reviewer-suggested papers were checked against publisher or full-text records:

1. Wang et al., *Safety Helmet Monitoring on Construction Sites Using YOLOv10 and Advanced Transformer Architectures with Surveillance and Body-Worn Cameras*, Journal of Construction Engineering and Management, 151(11), 04025186 (2025), DOI: [10.1061/JCEMD4.COENG-16760](https://doi.org/10.1061/JCEMD4.COENG-16760). The available evidence for this paper in this audit is the ASCE publisher abstract and metadata; the full text was not accessed.
2. Wang, *Automated non-PPE detection on construction sites using YOLOv10 and transformer architectures for surveillance and body worn cameras with benchmark datasets*, Scientific Reports 15, 27043 (2025), DOI: [10.1038/s41598-025-12468-8](https://doi.org/10.1038/s41598-025-12468-8). The open full text was inspected.

Do not imply full-text review of paper [30]. Use the publisher-reported figures below only as abstract-level findings.

## 2. Proposed replacement for the current §1.1 YOLOv10 paragraph

Replace the current paragraph beginning “Two recent YOLOv10 studies suggested by the reviewer are particularly relevant” with the following two-paragraph text:

> Two recent YOLOv10 studies suggested by the reviewer provide relevant but distinct evidence. Wang et al. [30] compared convolutional and transformer backbones (ViT, Swin Transformer, PVT, MobileViT, and Axial Transformer) within YOLOv10 for binary safety-helmet/non-safety-helmet detection using surveillance and body-worn camera images. The publisher-reported results for the Swin Transformer were mAP values of 94.24% for surveillance images and 90.86% for body-worn-camera images; the corresponding AP50 values for the non-safety-helmet class were 91.92% and 88.47%, respectively. These separate camera-stream results indicate that acquisition viewpoint may be associated with performance differences, but they should not be interpreted as a controlled estimate of cross-domain generalization without a verified source-held-out evaluation design. The study is restricted to helmet status, and its abstract reports validation on four benchmark datasets [30].
>
> In a broader multi-category study, Wang [31] evaluated five dataset-defined non-PPE categories using a 3,392-image collection assembled from surveillance footage at seven construction sites (42 fixed cameras), body-worn footage from 35 workers at five sites, and public benchmark datasets. Its Swin-Transformer YOLOv10 model reported AP50 values of 92.40% for non-helmet, 88.17% for non-mask, 87.17% for non-vest, 85.36% for non-glove, and 83.48% for non-shoes, with a reported mean of 87.32%. In its external-benchmark comparison, AP50 ranged from 85.90% to 88.23%, compared with 92.40% on the study's own dataset; AP50:95 ranged from 60.38% to 62.59%, compared with 68.23% on the study's own dataset. The external-benchmark evaluation was restricted to non-helmet because the benchmark datasets did not provide comparable support for all five categories. The study also reported lower performance for small objects and under low-illumination, far-field, and overlapping-worker conditions. Its Methods section describes a random 60/20/20 image split rather than a reported site-grouped holdout; therefore, its benchmark comparison addresses a different generalization question from a bidirectional source-domain-held-out design. These findings reinforce the relevance of acquisition viewpoint, object scale, illumination, and occlusion, but they do not isolate their causal effects. The reported metrics should not be compared numerically with the present results because the datasets, class definitions, annotation policies, training recipes, and evaluation protocols differ. In particular, the non-shoes category is not assumed to be semantically equivalent to the present dataset-defined no_boots class.

### Interpretation and restrictions

- The 3.38 percentage-point difference between the publisher-reported surveillance and body-worn mAP values in [30] is a descriptive contrast between reported camera streams, not proof of a controlled cross-domain transfer effect.
- Paper [31] reports an image-level random 60/20/20 split. Do not describe it as site-disjoint or source-disjoint.
- Its external benchmark evaluation is described as non-helmet-only; do not imply that all five categories were externally validated on all four benchmark datasets.
- Its “non-shoes” class must not be equated with the present `no_boots` class.
- Do not compare the AP50 values numerically with the present study's mAP50:95 or fixed-operating-point recall.
- Retain the current manuscript's framing: these studies are complementary evidence on architecture and acquisition conditions, not direct comparators for the present bidirectional estimand.

## 3. Proposed addition to Methods §2.7 — revision-stage visual audit transparency

Insert after the existing paragraph describing the 486-image revision-stage packet:

> The separate image-level completeness screen covered all 180 planned images (180/180). The structured AI-assisted target-membership table assessed 325 of 416 selected image–class memberships: 213 were recorded as visually compatible, 56 as uncertain, and 56 as possible localization discrepancies; 91 memberships were not assessed in that specific table. These denominators refer to different audit components and should not be conflated. The broader full-dataset contact-sheet review was also AI-assisted. The archived records do not identify the specific tool, model/version, or developer used for the exploratory AI-assisted visual screening. Accordingly, these outputs are treated as exploratory screening candidates, not validated annotations, independent second-rater judgments, or estimates of annotation-error prevalence. They did not alter frozen labels, split membership, model selection, or primary metrics.

Do not invent a tool name, model/version, developer, prompt, or configuration that is absent from the preserved audit record.

## 4. Proposed addition to Supplementary Methods §S12

Insert after the paragraph reporting 325/416 memberships:

> The separate completeness screen covered all 180 planned images (180/180). The exact AI tool, model/version, and developer used for the exploratory target-membership/contact-sheet screening were not preserved in the archived audit record. The screening therefore cannot be independently reproduced at model level and is not treated as an independent expert adjudication or validated annotation procedure. The 325/416 target-membership table and the 180-image completeness screen are separate components with distinct denominators.

## 5. Proposed limitation addition to G06 §4.1

Add to the annotation-audit limitations paragraph:

> The exploratory AI-assisted screening cannot be reproduced at model level because the archived record does not preserve the specific tool, model/version, or developer. Its outputs are therefore retained only as screening observations and are not treated as independent annotation adjudication or a validated error-rate estimate.

## 6. Generative-AI declaration — restore only after author confirmation

The current G06 v04 DOCX omits the declaration that appeared in the prior G06 Markdown/v3 files. The current Elsevier journal policy (policy page updated December 2026) requires a separate declaration for generative-AI use in manuscript preparation, identifying the tool and purpose and confirming human review/accountability. It also distinguishes research-process AI use, which should be described in Methods.

**Proposed manuscript-preparation declaration, subject to author confirmation of scope and oversight:**

### Declaration of generative AI and AI-assisted technologies in the manuscript preparation process

During the preparation of this manuscript, the author used ChatGPT (OpenAI) to assist with literature organization and synthesis, manuscript organization, language editing, and consistency checking. The author reviewed and edited the AI-assisted suggestions and remains fully responsible for the accuracy and integrity of the manuscript, including its factual claims, references, analyses, interpretations, and conclusions.

This declaration is not a substitute for the separate Methods/limitations disclosure of the exploratory AI-assisted visual-screening activity described above. Do not add a specific ChatGPT model/version unless the author can verify the model/version used for the relevant manuscript-preparation work.

## 7. Required integration and QA sequence

1. Author confirms that the proposed manuscript-preparation declaration accurately represents the actual tool use and extent of oversight.
2. Integrate the §1.1 replacement into G06 v04 while preserving the existing references [30] and [31].
3. Add the AI-assisted screening transparency to Methods §2.7, Supplementary Methods §S12, and Limitations §4.1.
4. Verify that the 486-image packet, 180/180 completeness screen, 325/416 target-membership table, and 31 candidate label-absence cases retain their distinct denominators and meanings.
5. Regenerate the line-numbered G06 PDF from the resulting approved editable manuscript.
6. Update G07 R1.3 response wording and page/line anchors only after the final G06 is rendered and read back.
7. Keep R1.3 provisional until integration and anchor verification are complete.

## 8. Publisher and policy sources checked

- ASCE publisher record and abstract for [30]: https://ascelibrary.com/doi/10.1061/JCEMD4.COENG-16760
- Scientific Reports full text for [31]: https://www.nature.com/articles/s41598-025-12468-8
- Elsevier generative-AI policy for journals, updated December 2026: https://www.elsevier.com/about/policies-and-standards/generative-ai-policies-for-journals

**Patch status:** drafted and source-checked; not yet applied to G06 v04 DOCX or Supplementary Methods v04 DOCX. The Word files remain unchanged.


## 9. Proposed G07 response text for R1.3 — use only after manuscript integration

> We have expanded §1.1 to provide a critical comparison of both suggested studies rather than adding citations alone. For Wang et al. [30], we report the Swin-Transformer results separately for surveillance and body-worn camera imagery and clarify that these camera-stream figures are not, by themselves, a controlled source-held-out generalization estimate. For Wang [31], we summarize the five-category AP50 results, the reported external-benchmark performance range, and the reported sensitivity to object scale, illumination, far-field views, and overlapping workers. We also clarify that the external benchmark evaluation was restricted to non-helmet and that the paper reports a random image-level 60/20/20 split rather than a site-grouped holdout. The revised discussion therefore positions these studies as complementary evidence on acquisition conditions and architecture, while avoiding numerical comparison with the present study because the datasets, category definitions, annotation policies, and evaluation protocols differ. In particular, we do not equate the non-shoes category with the present no_boots class.

**Do not insert final page/line anchors here yet.** Refresh them only after the final G06 Word file is rendered to the line-numbered PDF and independently read back.


## 10. Integration outcome — 14 December 2026

The author approved the manuscript-preparation declaration wording on 14 December 2026. The proposed R1.3 synthesis and AI disclosures were integrated into new v05 artifacts:
- G06 editable DOCX: `RINENG-D-26-23702_G06_Editable_Manuscript_v05_2026-12-14.docx` (Drive ID `1xOEuEya_iRjTrHXUO7Oj0boWRiro364Q`).
- Supplementary Methods: `RINENG-D-26-23702_G06_Supplementary_Methods_v05_2026-12-14.docx` (Drive ID `1AIUboSg6I2M9-Ko6VngtQsLfflvDmCDH`).
- G07 response: `RINENG-D-26-23702_G07_Response_to_Reviewers_v05_2026-12-14.docx` (Drive ID `1Zr_AvMzMr1lS2ZM8x0KgiN7QtVpMbQXH`).
- Line-numbered G06 PDF: `RINENG-D-26-23702_G06_Manuscript_v05_LineNumbered.pdf` (Drive ID `1iz3AXiTuoBVLguRaFGxJv-rLUAwpumr0`).

The final line-numbered PDF has 28 A4 pages and continuous line numbering through line 793. G07 v05 now contains refreshed page/line anchors for all 13 reviewer items. See `STAGE12E_G07_V05_TO_G06_V05_LINE_ANCHOR_AUDIT_2026-12-14.md` (commit `722d120e2fb7056595562c4c34b59d714aba7d50`) for the complete crosswalk, source limitations, Drive links, and SHA-256 fingerprints.

The exploratory AI-assisted image-screening tool/model/version/developer remain unidentified in the archived record. This was disclosed as a limitation; no tool identity was invented or conflated with ChatGPT manuscript-preparation use. The explicit completeness denominator 180/180 and distinct 325/416 target-membership denominator are now present in the manuscript and supplement.

**Integration status:** G06 v05, Supplement v05, G07 v05, and line-numbered PDF are created, uploaded, and read back. This patch is no longer pending integration. The submission gate nevertheless remains HOLD because R2.2 additional architecture, the controlled intervention component of R2.5, and the standard-augmentation component of R2.8 remain experimentally unfulfilled, and the original row-level exclusion manifests remain unrecovered.
