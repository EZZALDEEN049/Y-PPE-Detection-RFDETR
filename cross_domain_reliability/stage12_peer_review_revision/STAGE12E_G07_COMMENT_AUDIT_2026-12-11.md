# G07 Reviewer Comment-by-Comment Audit
Date: 11 December 2026
Manuscript ID: RINENG-D-26-23702
Branch: `revision/stage12`

## Audit protocol
For each reviewer item, preserve the comment text as recorded in the current G07 response file, inspect the corresponding evidence and current G06 manuscript, assess whether the response is supported, identify residual limitations, and assign a disposition. The original standalone Editorial Manager decision/reviewer-report file has not yet been located in either connected Drive account. Therefore, quoted comments below are verbatim from the `Original comment` blocks in the G07 working response, but have not yet been independently compared character-by-character against the journal's original report. Do not describe them as independently authenticated originals until that source is obtained.

## R1.1 — Research gap and scientific contribution

### Reviewer request (paraphrased; full wording retained in the private G07 source)
The reviewer asks for stronger evidence that the nine-class mapping is semantically defensible across the two datasets, that differences in annotation policy and class definitions have been considered, and that the three negative-state categories (no_helmet, no_gloves, no_boots) represent comparable visual states. The overarching Reviewer 1 assessment also explicitly raises the effect of unequal filtering.

### Evidence inspected
1. Private Google Drive G07 working response; its R1.1 comment block was checked against the original journal decision email dated 30 November 2026. The R1.1 response labels the item “Addressed by revised framing”.
2. Google Drive G06 line-numbered manuscript: `RINENG-D-26-23702_G06_Manuscript_Final_LineNumbered_v3.pdf` (Drive file ID `1sE8Bkp2du7dDvdtlzT9BPwILZhv79JPH`). Direct text extraction inspected pages 1–3 and 27.
3. Editable line-numbered G06 manuscript: `RINENG-D-26-23702_G06_Manuscript_Final_LineNumbered_v3.docx` (Google Doc ID `1AE6ZK5hVgRAE9yErpDTcERHfvr6xHGPX`), with Introduction and related-work paragraphs read directly.
4. Current G07 response points to manuscript pp. 1–3, lines 6–100, and p. 27, lines 653–666. PDF page extraction confirms the related-work/research-gap discussion occupies p. 2 lines 31–65 and p. 3 lines 66–100; the conclusion is on p. 27 and includes the stated scope limitations.

### Manuscript evidence actually present
- Introduction identifies the question as reliability under domain shift, not simply high in-domain accuracy.
- Contributions explicitly identify: bidirectional multi-seed evaluation of six YOLO11m models; frozen zero-shot mAP50:95 gaps; separation of low in-domain negative-state recall from additional cross-domain recall loss; three-seed consensus misses; and checkpoint/split-source sensitivity analyses.
- Related work discusses construction PPE detection and dataset work, construction-domain adaptation studies, and the recent multi-site/multi-architecture Cross-HNM study. It also discusses the two reviewer-suggested YOLOv10 studies, without claiming direct numerical comparability.
- The research-gap paragraph explicitly acknowledges that domain shift and domain adaptation are established areas, disclaims being the first demonstration of domain shift, and disclaims a new domain-adaptation/domain-generalization algorithm.
- The paper defines its narrower contribution as a deployment-oriented reliability evaluation under a frozen YOLO11m protocol, separating aggregate cross-dataset degradation from low in-domain PPE-negative-state recall and examining whether object-level misses persist across three seeds.
- The Conclusion reiterates that results are specific to the evaluated YOLO11m protocol and do not establish architecture-independent generalization, causal mechanisms, source/scene independence, or operational safety performance.

### Critical assessment
**Strengths**
- The revised manuscript directly addresses the core conceptual problem: it no longer implies novelty in the detector architecture or in domain adaptation itself.
- It gives a specific analytical contribution beyond reporting two-dataset YOLO results: bidirectional transfer estimands, separation of baseline in-domain weakness from additional transfer loss, multi-seed consensus-failure analysis, and sensitivity analyses.
- It explicitly limits the scope to one evaluated architecture and two filtered datasets. This is scientifically appropriate given the absence of an additional completed architecture.
- The G07 response accurately reflects the central framing present in the manuscript.

**Residual weakness**
- The comparison with prior studies remains narrative rather than a compact, explicit contrast of their research question/design versus this study's design. The manuscript describes prior adaptation and multi-site/multi-architecture work, but the distinction could be made more direct: adaptation or multi-site generalization studies answer different questions from a frozen, bidirectional, two-dataset, single-architecture reliability audit.
- The “methodological contribution” should consistently be described as an evaluation/analysis framework or protocol, not as a new general method. The current manuscript largely does this correctly.
- The bibliographic presence and manuscript-level discussion were checked; this audit has not independently revalidated the full texts or every technical claim of all cited prior studies.

### Proposed response wording (for author approval; not yet inserted into G07)
> We agree that cross-domain generalization and domain adaptation are established research directions, and we have revised the manuscript to avoid presenting either domain shift itself or the YOLO11m detector as a novel contribution. The revised Introduction now distinguishes prior work on target-domain adaptation and multi-site/multi-architecture generalization from the question addressed here: under a frozen, zero-shot protocol, how do in-domain and cross-dataset performance differ in both transfer directions, and can low in-domain recall for dataset-defined PPE-negative-state classes be separated from the additional loss observed after transfer? The analytical contribution is the joint reporting of bidirectional mAP50:95 gaps across three fixed training seeds, fixed-operating-point negative-state metrics, three-seed consensus misses, and checkpoint/split-source sensitivity analyses. We explicitly limit these findings to YOLO11m and the two filtered datasets and do not claim a new detector, adaptation algorithm, or architecture-independent conclusion.

### Disposition
**Substantively addressed — provisional close, with a minor clarification recommended.**
- No additional experiment is required to answer R1.1 because the requested issue is principally the framing and distinction of the contribution.
- The existing response is directionally accurate. The proposed wording is more explicit about the difference from adaptation and multi-site studies and the precise analytical contribution.
- The original journal decision email dated 30 November 2026 has now been located in Gmail. Its R1.1 numbered comment was compared with the G07 source and matches. R1.1 remains provisional only pending author approval of the final response.
- No manuscript or G07 response edits were made in this audit. Manuscript production remains deferred until all 13 comments have been audited.


---

## R1.2 — Dataset harmonization, annotation consistency, and filtering

### Original-source verification
The original journal decision email titled “Your Submission”, dated 30 November 2026, was retrieved from the connected Gmail account. The numbered Reviewer 1 comment on dataset harmonization was compared with the private G07 `Original comment` block and matches. The reviewer's overarching assessment also raises the effect of unequal filtering; that broader concern is included in this audit because it is directly relevant to R1.2. The confidential verbatim wording is not reproduced in this public repository record.

### Evidence inspected
1. **Private G07 working and final response files.** R1.2 is currently classified as “Partially addressed”. The current response accurately discloses single-curator review, partial contextual equivalence, AI-assisted screening limitations, and post-training inspection of selected held-out pixels. Its “Changes in manuscript” list, however, cites Supplementary Methods §§S7 and S12 but omits the directly relevant §§S1–S2 and Supplementary Tables S1–S3.
2. **G06 line-numbered manuscript PDF v3**, pages 5–7 (Methods §2.2, lines 120–190), pages 9–10 (§2.7, lines 255–280), pages 11–12 (§2.10 and results, lines 293–343), page 19 (§3.5, lines 427–446), and pages 25–26 (§4.1, lines 595–642).
3. **G06 Supplementary Methods PDF**, §§S1–S2 and S12, Supplementary Tables S1–S3, and the filtering-support discussion in S2.7.
4. **Stage 3 semantic audit record**, dated 20 September 2026: `Stage3_semantic_harmonization_closure_2026-09-20.md`, `semantic_review_final_2026-09-20.csv`, `ontology_frozen_v1.yaml`, and `build_semantic_harmonization_bundle.py`.
5. **Stage 4.5 filtering evidence**, including `Stage4_5_conservative_adjudication_decision_2026-09-20.md`, `Stage4_5_adjudication_and_policy_2026-09-20.md`, `stage4_5_label_completeness_audit.py`, `apply_stage4_5_conservative_filter.py`, the final freeze workflow, and successful workflow run 35536050231/job 106145160100.
6. **Stage 12E semantic evidence**, including `STAGE12E_CROSS_DOMAIN_SEMANTIC_AUDIT_PREPARATION.md`, `STAGE12E_AI_ASSISTED_SEMANTIC_BATCH7.md`, and `STAGE12E_G03_AUTHOR_HUMAN_REVIEW_CORRECTION_2026-12-11.md`.
7. **Stage 12F recovery record**, confirming recovery of the two final filtered derivatives and verification of 3,094 images, 18,985 objects, 6,188 image/label file hashes, and both frozen manifest fingerprints.

### Evidence findings

#### A. Ontology and semantic comparability
- The frozen ontology maps nine canonical classes between Y-PPE and Construction-PPE. It excludes Y-PPE `No Safety Vest`, Construction-PPE `no_goggle`, and Construction-PPE `none` because strict one-to-one counterparts were not established.
- Y-PPE polygon annotations were deterministically converted to enclosing axis-aligned bounding boxes; the original source annotations were not modified.
- The three negative-state definitions are explicitly bounded: uncovered head/head region; bare or unprotected hand region; and non-boot/non-safety-footwear or exposed-foot region. These are dataset-defined visual categories, not independently verified workplace violations.
- The historical Stage 3 audit generated 108 visual panels: six class-positive examples per dataset for each of the nine candidate classes, drawn from train and validation only. The test split was not used in that pre-training visual audit.
- The class-level review CSV records **YES** for object-definition match and box-extent match, but **PARTIAL** for contextual match for each of no_helmet, no_gloves, and no_boots. The CSV contains class-level decisions, not 108 independent per-image ratings or an inter-rater statistic. The deterministic sampling code selects examples per class; 108 panels should not be described as 108 unique independent images.
- The Stage 3 preparation record states that a complete Construction-PPE annotation manual was not established by that protocol. Therefore, the evidence supports a visually defined ontology, not full source-policy equivalence.

**Assessment:** The manuscript accurately reports the visual comparability result and partial context match. It must not imply that annotation policies were fully harmonized or independently validated.

#### B. Original human curation and independent review
- The primary researcher attests that every image underwent human visual review before and after training and during iterative annotation/bounding-box correction. This is a completed **single-curator, author-attested** quality-control process.
- No independent second-rater assessment or inter-rater agreement is available. This is not evidence that no human review occurred; it is a limit on independent reproducibility and agreement estimation.
- The 108-panel historical semantic audit is separate from the later Stage12E supplementary screening and must not be conflated with it.

**Assessment:** G06 correctly distinguishes original author review from independent second-rater validation. No mandatory two-rater requirement has been identified in the original reviewer wording; do not invent one.

#### C. Structural annotation audit
- The audit covered 1,778 Y-PPE images (9,471 retained objects) and 1,316 Construction-PPE images (9,514 retained objects), i.e. the complete final filtered cohorts.
- It found no exact duplicate annotation rows and no opposite-state overlap pairs meeting IoU ≥ 0.50.
- One byte-identical image pair within Y-PPE training had differing boots-box geometry (matched IoUs 0.857 and 0.711). Both records were retained unchanged.
- These checks concern label-file structure, geometry and selected overlap criteria. They do not prove semantic completeness, contextual equivalence, or source independence.

**Assessment:** Useful supporting evidence, but not a substitute for semantic adjudication. The retained duplicate pair is a disclosed residual annotation inconsistency.

#### D. Revision-stage supplementary screening
- The private Stage12E packet comprised 486 unique images: 416 selected image–class memberships (333 unique class-positive images) and 180 unconditioned image memberships, with 27 image overlaps between the two sampling designs.
- The structured AI-assisted target-membership table assessed 325/416 memberships: 213 compatible, 56 uncertain, and 56 possible localization discrepancies. The other 91 memberships were unassessed in that specific table.
- The separate image-level completeness screen was completed for 180/180 planned images. Fourteen previously pending screens yielded one possible negative omission, 11 with no clear omission, and two uncertain observations.
- The audit recorded 31 candidate image–class label-absence cases across 25 images. Textual absence alone does not establish a missing annotation; visibility, context, and source annotation policy remain relevant.
- The batch record reports 241 unique image IDs inspected across the AI-assisted batches by batch 7, with 245 packet images not yet used in that AI-assisted screening. Thus, “486-image packet” is the sampling-frame size, not a claim that all 486 images received completed AI-assisted review.
- The archived record does not identify the specific AI tool, model/version, or developer. These flags are therefore exploratory and not reproducible at model level. They were not used to change labels, splits, model selection, or primary metrics.

**Assessment:** G06 and G07 correctly avoid presenting these AI-assisted flags as confirmed annotation errors, prevalence estimates, or independent human agreement. Retain this limitation.

#### E. Filtering rule and unequal filtering effects
The final implemented rule is deterministic and annotation-only:
- Map the nine shared classes and convert Y-PPE polygons to enclosing axis-aligned boxes.
- For prespecified critical excluded-to-retained source relationships, classify a source box as structurally matched if IoU ≥ 0.50 or if at least 80% of the excluded-box area is contained within a candidate retained box.
- Exclude an image if it becomes empty after nine-class harmonization or contains at least one critical unmatched annotation.
- Apply the same image-membership rule to train, validation, and test. The rule uses source annotation labels and box geometry, not model predictions, loss, confidence, or test metrics.

The final executed exclusions in Supplementary Table S2 were:
| Dataset | Pre-filter images | Excluded | Final images | Exclusion rate |
|---|---:|---:|---:|---:|
| Y-PPE | 2,288 | 510 | 1,778 | 22.29% |
| Construction-PPE | 1,352 | 36 | 1,316 | 2.66% |

The difference is 19.63 percentage points; the Y-PPE exclusion rate is approximately 8.37 times the Construction-PPE rate. Split-specific exclusion rates were Y-PPE 22.51%/22.44%/20.51% and Construction-PPE 2.88%/1.49%/2.13% for train/validation/test, respectively.

Supplementary Methods §S2.7 reports that conservative filtering changed negative-state class support from the initial ontology-mapping step to final v2 by:
| Class | Y-PPE reduction | Construction-PPE reduction |
|---|---:|---:|
| no_boots | 43.0% | 19.1% |
| no_helmet | 34.8% | 10.9% |
| no_gloves | 26.0% | 9.2% |

The Y-PPE reason-token counts (282 harmonized_empty, 171 critical_unmatched:Soft Hat, 113 critical_unmatched:Child, 73 critical_unmatched:No Safety Attire) overlap and must not be summed as mutually exclusive image counts. Construction-PPE excluded 36 images: 35 with critical_unmatched:none only and one with both none-unmatched and harmonized_empty.

**Assessment:** The final filtering rule is documented and its counts are present in the supplement, but the unequal attrition and class-support changes are not explicitly integrated into the current G07 R1.2 response and are not highlighted in the main-text narrative. This is a substantive rebuttal omission because the original Reviewer 1 overview explicitly raises unequal filtering. The paper correctly limits inference to the structurally harmonizable subsets, but should make the differential attrition and its implications more visible.

#### F. Test-pixel exposure and source independence
- The original pre-training Stage 3 semantic sample used train/validation images only, and the final Stage 4.5 filtering decision used annotation metadata and geometry without opening test pixels.
- Selected held-out image pixels were nevertheless examined in later author-performed and revision-stage post-training semantic/source-integrity audits. These checks did not alter frozen labels, split membership, model selection, or primary metrics.
- The manuscript correctly states that test sets must not be described as blind or untouched. Broader source/video/subject/site/session independence remains unverified.

**Assessment:** The current G06 disclosure is appropriate. Do not claim source-disjoint or untouched test data.

### Additional traceability findings
1. **Expired workflow artifact:** the final Stage 4.5 workflow log confirms successful upload of artifact 10612876023 with SHA-256 digest `24b5851f8eef044e17d6804272db2965fed9737098718ed229d0e5a57028786f` and a 30-day retention setting. The current GitHub Actions artifact listing is empty and a direct artifact download returns 404. Searches of the connected Drive and repository did not locate a preserved row-level exclusion manifest. The filtering scripts, workflow logs, final decision record, counts, and final dataset fingerprints remain available, but the original row-level artifact was not re-opened in this audit. The statement in G06 that full exclusion manifests are retained and can be supplied should be verified; otherwise regenerate the manifests from the frozen source inputs and pinned script, checksum and archive them, or narrow the availability statement.
2. **Earlier policy-note discrepancy:** an earlier Stage 4.5 policy note describes retaining Y-PPE harmonized-empty images when their excluded annotation set is exactly Animal. The final filter implementation and final freeze decision exclude every harmonized-empty image, without that exception. G06 matches the final implementation. The earlier policy note should be explicitly marked as superseded by the final freeze, with the policy change and rationale documented, so the repository does not retain two apparently conflicting rules.
3. The final Stage12F recovery verifies the final filtered dataset bundle and manifest hashes; it does not by itself recover the expired row-level exclusion manifest.

### Critical assessment
**What is adequately addressed**
- A prespecified nine-class mapping and explicit excluded classes are documented.
- The negative-state categories are defined as visual states, with the context limitation stated.
- A historical pre-training visual audit and original author-curator review are disclosed.
- Structural checks and one residual duplicate-image box discrepancy are reported.
- The deterministic filtering rule, final image counts, final class support, and final cohort interpretation are documented.
- Post-training held-out image inspection and the absence of independent second-rater agreement are disclosed.

**What remains insufficient**
- Full annotation-policy equivalence is not established; a complete Construction-PPE annotation manual was not established in the Stage 3 audit.
- The 108-panel evidence is a small qualitative sample with class-level outcomes, not independent per-image validation or inter-rater reliability.
- The Stage12E AI-assisted screen is non-reproducible at model level and cannot be treated as validated annotation adjudication.
- Differential filtering is quantitatively large and affects the three negative-state supports, but the current rebuttal does not explain this sufficiently.
- The row-level exclusion manifest is not presently retrievable from the expired workflow artifact; its claimed availability must be corrected or the manifest regenerated and archived.
- The earlier Stage 4.5 policy note and final implemented rule need an explicit supersession record.

### Recommended manuscript and response corrections
1. In the G07 R1.2 “Changes in manuscript” list, add Supplementary Methods §§S1–S2 and Supplementary Tables S1–S3. Retain the existing references to §§2.2, 2.7, 2.10, 3.5, and 4.1; Supplementary Methods §§S7 and S12; and Figure 2.
2. Add a concise main-text statement of the unequal filtering rates (22.3% Y-PPE versus 2.7% Construction-PPE) and the largest negative-class support reductions, or explicitly direct the reader to Supplementary Methods §S2.7 and explain why these unequal changes limit representativeness.
3. State that policy-level equivalence could not be fully established because complete source annotation manuals were not available/established in the audit, and that the historical panel review rated contextual equivalence as partial.
4. Preserve the distinction between the original author-performed single-curator review and the separate, incomplete AI-assisted supplementary screen. Do not claim independent human agreement.
5. Correct the claim that row-level exclusion manifests remain available unless they are regenerated and archived with a verifiable checksum.
6. Mark the earlier Stage 4.5 animal-only empty-image exception note as superseded by the final implementation, with the reason for the final policy recorded.
7. Do not change frozen labels, split membership, checkpoints, or primary metrics merely to make the audit appear complete. No new training is required for this comment.

### Proposed response wording (for author approval; not yet inserted into G07)
> We agree that matching class names alone does not establish semantic equivalence. We therefore used a prespecified nine-class ontology based on object/state definition and localization target, excluded source categories without defensible one-to-one counterparts, and converted Y-PPE polygon annotations to enclosing axis-aligned bounding boxes for the shared detection task. A historical pre-training review prepared 108 visual panels (six class-positive examples per dataset for each of the nine classes, drawn from training and validation images). For no_helmet, no_gloves, and no_boots, the recorded class-level judgments were YES for object-definition match and box-extent match, but PARTIAL for contextual equivalence. The original primary researcher also attests that all images underwent human visual review and iterative annotation/bounding-box correction; this was a single-curator process, not independent multi-rater validation. No complete Construction-PPE annotation manual was established in the audit, and no inter-rater agreement is available. We therefore interpret the negative-state labels as dataset-defined visual categories rather than fully context-validated occupational violations.
>
> We additionally performed structural checks across the final filtered cohorts (1,778 Y-PPE images/9,471 retained objects and 1,316 Construction-PPE images/9,514 retained objects). No exact duplicate annotation rows or opposite-state overlaps at IoU ≥ 0.50 were found. One byte-identical pair within Y-PPE training had differing boots-box geometry (IoUs 0.857 and 0.711); both records were retained and this residual inconsistency is disclosed. A later supplementary AI-assisted screen assessed 325/416 selected image–class memberships (213 compatible, 56 uncertain, and 56 possible localization discrepancies); 91 memberships were not assessed in that specific table. A separate image-level completeness screen was completed for 180/180 planned images. The 31 candidate label-absence cases across 25 images are screening flags, not confirmed annotation errors or a prevalence estimate. The archived record does not identify the AI tool/model version or developer, so these flags are exploratory and not a validated or independently reproducible annotation method.
>
> The final annotation-only filtering rule was applied consistently to train, validation, and test before model training. It excluded images that became empty after nine-class mapping or contained a critical unmatched excluded annotation, using prespecified structural criteria (IoU ≥ 0.50 or at least 80% excluded-box containment). This removed 510/2,288 Y-PPE images (22.3%) and 36/1,352 Construction-PPE images (2.7%). The unequal filtering also changed negative-class support: no_boots/no_helmet/no_gloves decreased by 43.0%/34.8%/26.0% in Y-PPE and 19.1%/10.9%/9.2% in Construction-PPE. We now make clear that the final test cohorts represent the structurally harmonizable subsets of the source datasets, not the full source populations, and that these changes may affect representativeness. The filtering decisions used source annotation metadata and geometry, not model predictions or test metrics. Selected held-out image pixels were inspected only in later post-training audits; no labels, split membership, model selection, or primary metrics were changed. Full contextual equivalence and source/scene independence therefore remain limitations.

### Disposition
**Partially addressed — do not close yet.**

The response and manuscript contain substantial, appropriately bounded evidence, but the rebuttal does not yet address the unequal filtering effect with sufficient prominence. Full policy-level semantic equivalence and independent inter-rater agreement are not established. The AI-assisted screening is exploratory and not model-reproducible. The row-level exclusion manifest is not currently retrievable from the expired workflow artifact, and the older policy note conflicts with the final all-empty exclusion rule.

**No additional detector training is required.** R1.2 can be answered through transparent reporting, correction of the response and manuscript emphasis, and restoration of filtering-artifact traceability. Final closure depends on those corrections and author approval; do not claim that complete semantic equivalence has been proven.

No manuscript, G07 final response, labels, splits, checkpoints, or metrics were modified during this audit.


---


### Implementation and closure addendum — 14 December 2026

The approved R1.2 and R2.3 response wording has now been inserted into the G07 point-by-point response on this branch. G06 now reports the executed unequal filtering rates (22.29% Y-PPE; 2.66% Construction-PPE), the negative-state support reductions, and the resulting limitation on cohort representativeness. The G06 Data and Code Availability statement and Supplementary Methods §S2.9 no longer claim that the original row-level exclusion manifests are currently available. The earlier Y-PPE Animal-only harmonized-empty exception is explicitly marked as superseded by the final all-empty exclusion implementation.

**Closure decision:** R1.2 and R2.3 are closed as reviewer-response items within the evidence actually available and the limitations now disclosed. This is not a claim of complete annotation-policy equivalence, independent inter-rater validation, or recovery of the row-level exclusion manifests. The manifest-recovery task remains open as a separate provenance task. No labels, split membership, checkpoints, model outputs, or primary metrics were changed. Exact page/line anchors remain pending regeneration of the line-numbered G06 PDF after layout is finalized.

This addendum supersedes the earlier provisional “do not close yet” disposition for the reviewer-response items, but not the outstanding row-level manifest-recovery limitation.
## R1.3 — Recent PPE literature and reviewer-suggested studies

### Original-source verification
The original journal decision email, “Your Submission”, dated 30 November 2026 (manuscript RINENG-D-26-23702), was retrieved from Gmail. The full R1.3 comment was checked against the G07 `Original comment` block. The wording and both suggested titles match. The reviewer asks for critical discussion of:
1. Wang et al., “Safety Helmet Monitoring on Construction Sites Using YOLOv10 and Advanced Transformer Architectures with Surveillance and Body-Worn Cameras,” DOI: 10.1061/JCEMD4.COENG-16760.
2. Wang, “Automated non-PPE detection on construction sites using YOLOv10 and transformer architectures for surveillance and body worn cameras with benchmark datasets,” DOI: 10.1038/s41598-025-12468-8.

### Independent bibliographic verification

**Study [30] — ASCE / Journal of Construction Engineering and Management**
- Title: *Safety Helmet Monitoring on Construction Sites Using YOLOv10 and Advanced Transformer Architectures with Surveillance and Body-Worn Cameras*.
- Authors: Seunghyeon Wang, Sungman Park, Jaejun Kim, and Juhyung Kim.
- Journal: *Journal of Construction Engineering and Management*, 151(11), article 04025186.
- Published online 3 September 2025; issue November 2025.
- DOI: `10.1061/JCEMD4.COENG-16760`.
- The ASCE publisher abstract was directly inspected. It confirms that the study uses YOLOv10 for safety-helmet versus non-safety-helmet detection from surveillance and body-worn images; compares CNN backbones with ViT, Swin Transformer, PVT, MobileViT, and Axial Transformer; and validates on four benchmark datasets.
- The publisher abstract reports Swin Transformer mAP 94.24% for surveillance images and 90.86% for body-worn camera images. The reported AP50 values are 96.55%/91.92% (safety/non-safety helmet) for surveillance and 93.25%/88.47% for body-worn imagery.
- Full-text access was not available through the publisher page during this audit. Therefore, claims beyond the official publisher abstract (e.g. detailed split protocol, exact per-benchmark procedures, annotation details, and full limitations) have not been independently checked against the complete article. Do not claim full-text verification.

**Study [31] — Scientific Reports**
- Title: *Automated non-PPE detection on construction sites using YOLOv10 and transformer architectures for surveillance and body worn cameras with benchmark datasets*.
- Author: Seunghyeon Wang.
- Journal: *Scientific Reports*, 15, Article 27043 (2025), published 25 July 2025.
- DOI: `10.1038/s41598-025-12468-8`; PMID 40715598; PMCID PMC12297540.
- The full open-access article was inspected through the Nature/Springer Nature page and its PMC-indexed full-text content.
- It evaluates YOLOv10 with ViT, Swin Transformer, and PVT backbones for multiple dataset-defined non-PPE categories (non-helmet, non-mask, non-vest, non-glove, and non-shoes). It combines site surveillance, body-worn footage, and public benchmark sources. It reports 85,875 initially extracted on-site images, a selected 2,297-image site subset, 530 SHWD images, and 565 SHCVP images, for 3,392 images before the described augmentation process.
- The article describes 42 surveillance cameras across seven Korean construction sites and body-worn cameras on 35 workers at five of those sites. It reports random 60/20/20 image partitioning and selectively applies eight augmentation techniques to 102 non-safety-helmet images, producing 816 augmented images.
- The abstract reports Swin-based YOLOv10 AP50 values of 92.4% non-helmet, 88.17% non-mask, 87.17% non-vest, 85.36% non-glove, and 83.48% non-shoes, with overall AP50 87.32%.
- The study reports performance differences across acquisition conditions (including illumination, near/far field, indoor/outdoor, and worker overlap) and external benchmark testing. Its design is not equivalent to a frozen bidirectional cross-dataset transfer experiment; its reported performance should not be treated as directly comparable to the current manuscript's metrics.

### Manuscript implementation verified in G06
The current G06 line-numbered PDF v3 was inspected directly:
- Page 2, lines 52–65: general PPE monitoring literature and the first reviewer-suggested study.
- Page 3, lines 66–100: the second suggested study, its categories/data sources, explicit warning against numerical comparison, distinction between non-shoes and no_boots, and the narrowed research-gap statement.
- Page 29, lines 760–762: full reference entries [30] and [31].

The inserted discussion states that:
- Study [30] compares CNN and transformer backbones within YOLOv10 for helmet/non-helmet detection across surveillance and body-worn images and reports four benchmark datasets.
- Study [31] extends to multiple dataset-defined non-PPE categories and includes multiple image sources/viewpoints.
- Numerical results are not directly compared because datasets, class definitions, annotation policies, model protocols, and evaluation settings differ.
- Non-shoes is not assumed semantically equivalent to the present dataset-defined no_boots class.

### Critical assessment of the adequacy of the discussion

**What is correct and supported**
1. Both suggested studies are cited and bibliographic metadata/DOIs are verified.
2. The stated architecture families and acquisition modalities for study [30] are supported by the ASCE publisher abstract.
3. The multiple categories, data sources, and reported AP50 figures for study [31] are supported by the full open-access article.
4. The manuscript correctly avoids direct numerical comparison across non-equivalent datasets/protocols.
5. The distinction between non-shoes and no_boots is methodologically necessary and appropriately stated.
6. The two studies are positioned as adjacent PPE-monitoring work, not as evidence that the current paper's bidirectional cross-domain estimand has already been tested in an equivalent design.

**Residual issue**
The current §1.1 discussion is accurate but remains relatively compressed. It describes differences in camera viewpoints, dataset composition, and architectures, but does not explicitly state the observed within-study performance differences by acquisition modality in study [30] (mAP 94.24% surveillance versus 90.86% body-worn), nor connect this example explicitly to the risk of conflating acquisition-viewpoint effects with dataset/domain effects. Study [31] also reports performance variation by illumination, viewing distance, and scene crowding/overlap; the current manuscript does not name these findings specifically. These details would strengthen the critical synthesis requested by the reviewer. They are not required to establish that the two papers were cited, but they are a reasonable minor enhancement to the discussion.

A second limitation is that full text for study [30] was not accessible in this audit; only the official ASCE publisher abstract and metadata were independently verified. The discussion must remain within those abstract-supported claims.

### Proposed response wording (for author approval; not yet inserted into G07)
> We thank the reviewer for identifying these two relevant recent studies. We have included both papers in the revised literature review and critically distinguished their scope and evidence from the present evaluation. Wang et al. (2025, *Journal of Construction Engineering and Management*, DOI: 10.1061/JCEMD4.COENG-16760) evaluate YOLOv10-based helmet/non-helmet detection using surveillance and body-worn camera imagery and compare CNN backbones with ViT, Swin Transformer, PVT, MobileViT, and Axial Transformer backbones. Their publisher-reported results differ by acquisition modality (Swin-based mAP 94.24% for surveillance imagery and 90.86% for body-worn imagery), illustrating that camera viewpoint/acquisition conditions can be relevant to PPE detection performance. Wang (2025, *Scientific Reports*, DOI: 10.1038/s41598-025-12468-8) extends YOLOv10-based evaluation to multiple dataset-defined non-PPE categories using site surveillance, body-worn footage, and public benchmark sources, and reports performance variation across illumination, viewing distance, indoor/outdoor conditions, and worker overlap. These studies therefore provide relevant evidence on architecture and acquisition-condition sensitivity. However, their datasets, category definitions, annotation procedures, and evaluation protocols differ from our frozen bidirectional cross-dataset design. We therefore do not compare their AP values numerically with our results, and we do not equate their non-shoes category with our dataset-defined no_boots class. We have used these studies to contextualize the relevance of acquisition modality and dataset composition, while retaining the narrower scope of our own evaluation.

### Disposition
**Substantively addressed — provisional close, minor clarification recommended.**
- The exact reviewer request and both suggested papers have been verified.
- The citations, bibliography entries, and main-text discussion are present in G06.
- The bibliographic records and DOI identifiers are independently verified.
- Study [31] has been checked against the full open-access article; study [30] has been checked against the official ASCE publisher abstract only, not its full text.
- No additional experiment is required for R1.3.
- A concise addition reporting the acquisition-modality mAP difference in study [30] and the acquisition-condition findings in study [31] would make the critical discussion more explicit. This is a text-level enhancement, not a new experiment.
- Do not finally close R1.3 until the proposed enhancement (if accepted) is actually inserted and checked in G06, and the author approves the final response.

No manuscript or G07 response edits were made during this audit. R1.2 remains open and its outstanding evidence/response corrections are not superseded by the R1.3 review.


### R1.2 — Exclusion-manifest recovery attempt (13 December 2026)

**Historical artifact recovery result: NOT RECOVERABLE from the expired GitHub Actions artifact.**
- Historical run: `35536050231`; job `106145160100` completed successfully.
- Artifact: `stage4-5-conservative-harmonized-v2-evidence`; artifact ID `10612876023`.
- Historical upload log confirms 8 files were uploaded, ZIP size 29,942 bytes, ZIP SHA-256 `24b5851f8eef044e17d6804272db2965fed9737098718ed229d0e5a57028786f`, and retention was 30 days.
- Current artifact listing returns an empty array; direct artifact retrieval returns HTTP 404. Connected Drive searches for both dataset exclusion manifests and the ZIP returned no matching files.
- The historical job log is preserved and confirms successful artifact upload; it does **not** contain the manifest row contents. The ZIP digest cannot reconstruct the ZIP or its CSV members.

**Reconstruction feasibility findings**
- The final filtering implementation is available at `cross_domain_reliability/stage4_5_label_completeness/apply_stage4_5_conservative_filter.py`. It writes the required CSV fields (`logical_split, physical_split, file_stem, image_name, label_name, risk_reasons`) from the Stage 4.5 per-image risk CSV and applies the final all-harmonized-empty-or-any-critical-unmatched rule.
- The frozen Stage 4.5 workflow and Stage5 reconstruction script identify the source acquisition and all deterministic transformations, including Y-PPE Roboflow Version 2, pinned Construction-PPE download, Stage2 correction manifests, Stage4.5 audit, and final H9 manifest fingerprints.
- The accessible Roboflow project/version metadata confirms the Y-PPE Version 2 source currently has 2,327 images (1,625 train, 468 valid, 234 test) and 17 classes. This is the upstream export before Stage2 corrections, not the 2,288-image Stage4.5 audit input.
- A Roboflow export request for Y-PPE Version 2 (YOLOv8) was accepted and returned a temporary export link, but the available connector has no dataset-export download action. A direct download attempt was blocked because the URL had not been opened through the approved browser flow. No source archive was obtained in this session.
- The repository's frozen workflow was amended to retain the same 90-day artifact and permit a push-triggered rerun on `revision/stage12` when that workflow file changes (commit `493e00695c7bdc96db5ce19938bd1856a657a267`). The commit-run lookup returned no run; therefore **no reconstruction run has started**. No manifest was generated.

**Disposition**
- Historical CSV recovery: failed (artifact expired).
- Reproduction from pinned source inputs: technically specified but not yet executed.
- Manifest row-level verification and SHA-256: NOT RUN.
- Do not claim R1.2 filtering-artifact traceability restored.
- No training, inference, label edits, split edits, or manuscript edits occurred.
- R1.2 remains OPEN. The final all-empty exclusion implementation remains the executed policy; the earlier animal-only exception policy is historical/superseded by the final workflow and should be explicitly marked as such in the policy record after the regenerated run is verified.

**Next required operation:** execute the frozen Stage4.5 reconstruction workflow in GitHub Actions (manual workflow_dispatch from the repository UI if the push-triggered run is not created), wait for success, download the 90-day evidence artifact, inspect both CSVs, validate 510 Y-PPE and 36 Construction-PPE rows and split counts, and calculate SHA-256 for each manifest and the archived bundle. Only then update the R1.2 response and status.
