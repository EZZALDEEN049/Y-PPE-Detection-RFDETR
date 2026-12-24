# V41-I — Reference-to-Claim Matrix (24 references)
Date: 2026-12-24
Repository: EZZALDEEN049/Y-PPE-Detection-RFDETR
Branch: research/v30-progressive-xai-2026-11-22
Manuscript inspected: research/seer-ppe/submissions/array/ARRAY_MANUSCRIPT_V43_06A_NUMERIC_STYLE_WORKING_2026-12-15.md
Status: CLAIM-MAPPING COMPLETE AT THE MANUSCRIPT-SECTION LEVEL; NOT ALL FULL TEXTS/PAGES HAVE BEEN INSPECTED. DO NOT MARK V41-I CLOSED.

## Scope and grading
This matrix maps the 24 numbered references to the claims and functions they serve in the current V43-06A source. Support grades:
- Direct: the source's reported subject/method is directly relevant to the cited statement.
- Contextual: the source supports general background, but not the specific method/result or claim in this manuscript.
- Partial: only part of the associated statement is supported, or only abstract/metadata was inspected.
- Unverified: authoritative source or full text not sufficiently retrieved.
No entry means that the source independently validates the present study's results. No source here establishes image rights, ethics approval, dataset independence, or worker-level compliance validity unless that exact evidence is separately documented.

## Claim-to-source matrix

| Ref. | Manuscript claim / location | Primary source and evidence inspected | Support | Required action |
|---|---|---|---|---|
| [1] | Introduction, para 2; Table 1 prior-work scope; corpus history and previously reported RF-DETR PPE system | IEEE Xplore record and abstract: Al-Tayar, Saeed & Saif, DASA 2025, DOI 10.1109/DASA68193.2025.11499131. Abstract describes deployed RF-DETR Small, localized Yemen dataset (>2,000 images) and decision-support system. | Direct for existence and broad scope of prior PPE system; partial for detailed metrics/data provenance unless full paper checked | Retrieve/inspect full paper; verify 2,327 images, 16,520 labels, confidence range, F1/mAP values and exact data provenance against cited pages. Do not use it to imply rights to all corpus images. |
| [2] | Introduction, para 2; Table 1; prior explainable RF-DETR framework and preliminary public-PPE comparison | DOI/title in manuscript: 10.1109/DASA68193.2025.11498849. No authoritative full IEEE record/full text inspected in this pass. | Unverified / partial | Retrieve IEEE Xplore record and full paper. Confirm author order, pages, DOI, exact 300-image comparison and what was actually proposed versus implemented. |
| [3] | Introduction, para 2; Table 1; BIM integration prior work | DOI/title in manuscript: 10.1109/ESMARTA70636.2026.11652079; secondary indexing describes BIM-integrated explainable PPE decision-support framework. | Contextual / partial | Obtain IEEE primary record and final PDF. Confirm exact title, authors, conference metadata and claimed six-layer framework. Cite only for prior BIM integration, not present study implementation. |
| [4] | Introduction, para 2; Table 1; previous YOLOv11m vs RF-DETR comparison and corpus history | DOI/title in manuscript: 10.1109/ESMARTA70636.2026.11652190; secondary indexing supports title/author/venue identity, but primary IEEE record/full text not inspected. | Contextual / partial | Obtain IEEE primary record and final PDF; verify authors, pages, detector variants, data splits and metrics. Keep as prior-work disclosure only. |
| [5] | Introduction, para 2; RF-DETR is an established detector architecture | ICLR 2026 proceedings page and paper PDF: Robinson et al., “RF-DETR: Neural Architecture Search for Real-Time Detection Transformers.” | Direct | Bibliographic record is supported. Do not imply that this architecture paper validates this PPE checkpoint or current dataset performance. |
| [6] | Introduction, para 3; selective explanations and computational-cost/quality trade-off | NeurIPS 2024 proceedings page and full paper PDF: Paes, Wei & Calmon, “Selective Explanations.” Paper addresses detecting inaccurate amortized feature attributions and refining explanations with an initial guess. | Contextual | Narrow wording: general background on selective explanation quality/compute trade-offs. It is not PPE-specific, object-detection-specific, nor evidence that the manuscript's A5/A6 target selectors implement this method. |
| [7] | Introduction, para 3; context-aware PPE systems with person/item association and symbolic reasoning | ScienceDirect abstract: Bouguessa et al., CA4PPE, Engineering Applications of Artificial Intelligence 181 (2026), 115725, DOI 10.1016/j.engappai.2026.115725. Abstract describes YOLO + RT-DETR/WBF, scene recognition and symbolic reasoning. | Direct for the existence and broad architecture of a context-aware PPE system; partial for detailed results | Full text needed for detailed performance or limitations. Do not state that this study implements or benchmarks CA4PPE. |
| [8] | Introduction, para 3; PPE compliance using visual relationships and scene graphs | Publisher/institutional record and abstract: Yi, Xu & Tan, Advanced Engineering Informatics 74 (2026), 104612, DOI 10.1016/j.aei.2026.104612. Abstract describes YOLOv11, semantic/geometry/appearance/context relationships and regulation-derived scene graphs for work-at-height. | Direct for the described related-work method; partial for detailed results | Check full paper if citing exact metrics or regulation claims. Make clear the present study does not evaluate scene graphs or task-specific compliance. |
| [9] | Introduction, para 3; hybrid second-stage PPE absence detection / “Sentry–Judge” | Frontiers publisher record/full text: Vaghani, Frontiers in Built Environment 12 (2026), 1976288, DOI 10.3389/fbuil.2026.1976288. | Direct for existence and broad Sentry–Judge approach; partial for any detailed claims not checked in full | Inspect full paper and verify exact author/title/article number and scope. Avoid implying the present work reproduces or validates that pipeline. |
| [10] | Introduction, para 3; PPE-specific qualitative/quantitative visual explanation research | MDPI publisher full-text page: Di Renzo et al., Journal of Imaging 12(5), 195 (2026), DOI 10.3390/jimaging12050195. Full page describes a federated ViT PPE classification setup and its explanation context. | Direct for PPE-specific explainability as a research area; partial for detailed comparison | Important distinction: this paper's described ViT/federated classification setting is not the same as target-matched object-detection perturbation maps. Do not imply it is a directly comparable detector benchmark. |
| [11] | Introduction, para 4; meaningful perturbation as a foundation for perturbation-based explanation | Oxford/Princeton institutional records and ICCV bibliographic data: Fong & Vedaldi (2017), DOI 10.1109/ICCV.2017.371, pp. 3449–3457. Abstract describes explicit image perturbations and classifier explanations. | Contextual | Cite as foundational perturbation method, noting the original formulation is classifier-oriented; it does not validate this detector-specific target matching. |
| [12] | Introduction, para 4; randomized input sampling | BMVC 2018 paper PDF and arXiv record: Petsiuk, Das & Saenko, “RISE: Randomized Input Sampling for Explanation of Black-box Models.” The source describes random masks and black-box image-classifier outputs. | Contextual | Keep as general black-box perturbation background; explicitly distinguish RISE's original classification formulation from object detection. Verify BMVC final citation formatting before export. |
| [13] | Introduction, para 4; model-randomization sanity checks | NeurIPS 2018 proceedings PDF: Adebayo et al., “Sanity Checks for Saliency Maps.” The paper proposes model/data randomization tests and warns against visual inspection alone. | Direct for the general warning and sanity-check rationale; not evidence these checks were performed here | Ensure text does not imply the current study performed parameter-randomization tests. State them as established evaluation principles only. |
| [14] | Introduction, para 4; D-RISE as a detector-specific randomized-mask explainer | CVF Open Access CVPR 2021 full paper PDF: Petsiuk et al., “Black-Box Explanation of Object Detectors via Saliency Maps.” Abstract defines detector similarity using localization and category components. | Direct | Keep the distinction that D-RISE is discussed but not implemented as a direct comparator in this study. |
| [15] | Introduction, para 4; Table 1; D-MFPP and detection-oriented perturbation evaluation | Elsevier/ScienceDirect full article record and institutional repository record: Andres et al., Results in Engineering 24 (2024), 103498, DOI 10.1016/j.rineng.2024.103498. Publisher highlights D-MFPP, D-Deletion, industrial/robotic datasets, resolution and model-size analysis. | Direct for method/topic description | Inspect full paper sections for exact metrics/definitions if any are added. Current distinction is appropriate only if no direct performance superiority is claimed. |
| [16] | Introduction, para 4; Table 1; BODEM hierarchical coarse-to-fine random masking | ScienceDirect abstract and arXiv record: Moradi et al., Engineering Applications of AI 137B (2024), 109183, DOI 10.1016/j.engappai.2024.109183. Abstract explicitly describes coarse-to-fine hierarchical random masking for object detection. | Direct | Current description is substantively aligned. Do not claim this manuscript benchmarks BODEM unless a direct experiment is added (none is documented). |
| [17] | Introduction, para 4; Table 1; D-CRISP hybrid random and segmentation-based perturbations | IOS Press/SAGE publisher record and institutional full-text repository: Andres & Del Ser, ECAI 2025, FAIA vol. 413, pp. 217–224, DOI 10.3233/FAIA250809. Abstract describes randomized plus segmentation-derived region perturbations. | Direct | Bibliographic entry currently gives 2025 and pages 217–224; retain. Full paper supports method summary. State explicitly that it is not implemented as a comparator. |
| [18] | Introduction, para 4; Table 1; IntegraXAI integrated heatmaps, semantic concepts and Sobol sensitivity | ScienceDirect publisher record: Khalid et al., Information Sciences 738 (2026), 123133, DOI 10.1016/j.ins.2026.123133. Publisher abstract/highlights support integrated heatmaps, concepts, Sobol analysis and multiple detector families. | Direct for broad method description; partial for detailed performance | Inspect full text before repeating exact fidelity or efficiency results. Do not imply direct comparison in this manuscript. |
| [19] | Introduction, para 4; Table 1; detection-loss perturbation metric and masking/upsampling sensitivity | Springer publisher record and indexed metadata: Zieni et al., “Explainability Metrics for Object Detection Models,” DOI 10.1007/978-3-032-45476-8_10; online record dated 18 Nov 2026, proceedings volume citation dated 2027. | Direct for broad object-detection metric topic; partial for detailed score formulation | Keep 2027 if it is the official proceedings-volume year; record online-first date separately only if required by Array style. Inspect full text before claiming precise metric properties. |
| [20] | Introduction, para 4; quantitative benchmarking rather than visual plausibility alone | NeurIPS 2019 proceedings indexing: Hooker et al., “A Benchmark for Interpretability Methods in Deep Neural Networks,” pp. 9737–9748. Its experiments focus on image-classification feature-importance methods. | Contextual | Correct manuscript pagination from 9734–9745 to 9737–9748. Qualify as general interpretability benchmarking, not an object-detection-specific benchmark. |
| [21] | Introduction, para 4; systematic overview of PPE computer-vision monitoring limitations | MDPI publisher full-text page: Barlybayev et al., Computers 15(6), 388 (2026), DOI 10.3390/computers15060388. Publisher record confirms it is a 44-page systematic review. | Direct for broad PPE computer-vision review context; partial for each specific synthesis claim | Inspect review sections/tables before making precise claims about validation, deployment or dataset limitations. Avoid generic “the review proves” language. |
| [22] | Methods 2.6; Spearman rank correlation | JSTOR record for Spearman (1904), American Journal of Psychology 15(1), pp. 72–101, DOI 10.2307/1412159. | Direct for foundational rank association | Citation is bibliographically consistent. For exact definition/tie handling, cite a modern statistical source or software documentation as appropriate; original 1904 paper alone does not document this implementation's average-rank convention. |
| [23] | Methods 2.6; Kendall tau-b | Oxford Academic publisher record: Kendall (1938), Biometrika 30(1–2), pp. 81–93, DOI 10.1093/biomet/30.1-2.81. | Direct for foundational rank-correlation measure; partial for the tau-b variant as implemented | Check the exact historical definition/variant. The manuscript should cite a source specifically documenting tie-adjusted tau-b if the precise tau-b estimator and tie correction are important to reproducibility. |
| [24] | Data availability and reproducibility archive | Manuscript cites Zenodo v1, DOI 10.5281/zenodo.24489644. No independently resolved live record, deposited file inventory, license scope or checksum comparison was obtained in this pass. | Unverified | Release-critical. Resolve DOI landing page/API; verify version, creator, date, title, files, checksums, metadata, license per file, privacy and correspondence with the tested archive candidate. Until then, do not claim independently verified public availability or deposited-byte identity. |

## 2. Cross-reference and argument-level findings

1. The literature review supports the positioning of the paper as a narrow measurement study of cross-grid target-matched perturbation-response agreement. It does not establish that this is the first study of explanation robustness or parameter dependence. The manuscript's explicit non-novelty statements should be retained.
2. References [11] and [12] are primarily classifier-oriented foundations; [14]–[19] are closer to object detection. The prose should preserve this distinction.
3. [6] concerns selective explanations for amortized feature attributions. It must not be conflated with A5/A6, which the manuscript defines as target-selection strategies.
4. [13] is a methodological rationale for sanity checks. The current work does not report model-randomization sanity checks; no such performance should be implied.
5. [15]–[19] are related methods and evaluation frameworks, not experimental comparators in this paper. Do not use them to imply superiority.
6. [20] is classification-focused and is suitable only for the broad methodological argument about benchmarking explanation methods.
7. [22]–[23] justify rank-correlation measures, not the validity of the study's dependence structure, bootstrap design, or confidence-interval interpretation.
8. [1]–[4] are prior-work and novelty-boundary references. They do not establish data ownership, third-party permissions, consent, institutional ethics approval, or the absence of text/image overlap.
9. Reference [24] is unresolved and blocks a fully verified data-availability statement.

## 3. Definite and potential corrections

### Definite
- Ref. [20]: change pages from 9734–9745 to 9737–9748.

### Conditional / source-dependent
- Reconcile final metadata for [2]–[4] against IEEE Xplore exports/PDF title pages.
- Verify [19] official proceedings year and final volume/pages against Springer citation export; online-first 2026 and volume year 2027 can coexist.
- Verify [12] exact BMVC paper number/pages and Array reference style.
- Consider adding a modern source specifically defining Kendall tau-b and tie correction if the current implementation's tie handling is a methodological point.
- Keep [6], [11], [12] and [20] explicitly contextual rather than detector-specific evidence.
- Resolve [24] before finalizing the availability statement.

## 4. What was and was not done
- Inspected the current V43-06A manuscript text and its numbered bibliography.
- Retrieved publisher, proceedings, institutional repository or full-text records for the sources listed above, at differing levels of depth.
- Mapped each reference to its manuscript function and identified the required qualification/correction.
- Did not inspect every full text line-by-line or assign source page numbers for every claim; where only abstracts/metadata were available, this is explicitly marked partial.
- Did not modify the manuscript, supplements, numerical results, figures or reference list.
- Did not verify Zenodo v1 or publish Zenodo v2.

## 5. Decision
V41-I remains IN PROGRESS pending: (a) full-text/page-level verification for [1]–[4], [7]–[10], [15], [18]–[19], [21]–[23] as needed; (b) final publisher metadata exports for [2]–[4] and [19]; and (c) live Zenodo v1 record/file/license/checksum verification. The matrix is a claim-mapping and triage artifact, not a declaration that all 24 references are fully verified.


## 6. Follow-up source inspection — 2026-12-24

This follow-up inspected additional publisher full-text/abstract pages and proceedings records. It does not close every full-text check.

### Further verified source details and claim support

- [1] IEEE Xplore metadata/abstract confirms the paper presents an RF-DETR Small PPE decision-support system, a localized Yemen dataset of over 2,000 annotated images, and reports high precision/recall. The IEEE page was not accessible for full-text inspection in this pass; exact numerical metrics and dataset details still require PDF inspection. Source: IEEE Xplore document 11499131.
- [2] Secondary scholarly indexing gives the DOI, DASA 2025 pages 1048–1052 and a conceptual XAI framework with a proposed validation plan. The IEEE primary page/PDF was not accessible. Do not cite the summary as full-text verification.
- [3] Secondary indexing confirms title, author list, eSmarTA 2026 and DOI. The claimed six-layer design-science framework appears in a secondary summary only; the IEEE primary paper was not retrieved. Full-text claim verification remains open.
- [4] Secondary indexing confirms title, author list, eSmarTA 2026 and DOI; summary describes a matched YOLOv11m/RF-DETR comparison on Y-PPE. IEEE primary paper not retrieved. Full-text claim verification remains open.
- [7] Elsevier ScienceDirect article preview gives authors, journal metadata, and abstract. It explicitly describes YOLO + RT-DETR with WBF, scene recognition and symbolic context reasoning; reports mAP@50 0.905 and 33 FPS. Direct support for this related-work description is confirmed from the publisher abstract. Avoid adding exact metrics to this manuscript unless needed.
- [8] Elsevier ScienceDirect article preview gives authors and metadata; abstract explicitly describes YOLOv11+GhostConv+CBAM, multimodal visual relationship modelling, scene graphs, rule graphs and work-at-height compliance. It reports mAP@50 0.924 and Recall@100 0.89. Direct support for the broad description is confirmed from publisher abstract.
- [9] Frontiers full-text page and PDF are accessible. It describes a Sentry–Judge pipeline using YOLOv11m and SAM 3, a confidence-based gate and mask-coverage verification, with reported FAR/DR/FPS. The manuscript's summary as a hybrid second-stage absence-detection approach is supported. Do not confuse this source's method with the present study's method or imply comparative evaluation.
- [10] MDPI publisher full-text page is accessible and confirms title, authors, DOI and 2026 publication details. Its work is PPE-focused Vision Transformer explainability, not equivalent to target-matched perturbation explanations for object detectors. Cite as PPE-specific XAI context only.
- [15] Elsevier full text/abstract confirms D-MFPP, D-Deletion, single-stage detectors, industrial/robotic settings, and analysis of mask count, model size and image resolution. The manuscript's broad summary is supported. The paper reports that D-Deletion is useful when multiple same-class elements appear and D-MFPP can be an alternative to D-RISE under fewer masks.
- [18] Elsevier publisher page/abstract confirms IntegraXAI integrates instance-specific heatmaps, NMF concept discovery and Sobol sensitivity; evaluates DETR, YOLOv5 and Faster R-CNN on COCO; and compares against Grad-CAM++, D-RISE, ODAM/CRAFT variants. Broad summary is supported. Do not imply this paper evaluates the current cross-resolution estimand.
- [19] Springer full chapter page confirms authors, chapter title, CCIS vol. 3180, pages 191–206, online publication 18 November 2026, and a detection-loss explanation score jointly accounting for classification confidence and localization. The existing manuscript citation is bibliographically correct in listing 2027 as the edited-volume year, while the online-first date is 2026. It is a relevant object-detection XAI metric paper; not a direct benchmark of the present cross-resolution method.
- [21] MDPI full-text page confirms the 44-page systematic review, bibliographic data and review structure. The full text includes sections on dataset quality, generalization, real-time deployment, interpretability, explainability and ethical/privacy issues. It supports broad field-level synthesis; any detailed statement about a specific limitation should cite the relevant section/table, not the review generically.
- [22] JSTOR record confirms Spearman (1904), title, journal, volume 15 issue 1, pages 72–101, DOI 10.2307/1412159. It is the historical foundation for rank association, but the specific tie-handling convention in this implementation should be documented separately.
- [23] Oxford Academic issue record confirms Kendall (1938), Biometrika 30(1–2), pages 81–93, DOI 10.1093/biomet/30.1-2.81. It supports the original rank-correlation measure. If the manuscript specifically says tau-b and uses tie correction, cite a modern authoritative definition or software documentation for tau-b rather than relying solely on this original paper.
- [24] Direct Zenodo record and DOI resolution attempts did not return an accessible landing page in this pass. The exact DOI string therefore remains unverified. This is a hard stop for claims that v1 public deposit and its files/licenses/checksums were verified. Do not infer nonexistence from the failed lookup.

### Corrections and manuscript locations

1. **Definite bibliography correction:** Reference [20], bibliography entry, change pages 9734–9745 to 9737–9748. NeurIPS official indexing lists 9737–9748.
2. **Method citation qualification:** Methods §2.6, where Kendall tau-b is defined/used, add a source that explicitly defines tau-b and its tie correction; [23] alone is insufficient evidence for the implementation convention.
3. **Related-work qualification:** Introduction paragraph 4 and Table 1: describe [6], [11], [12], and [20] as general or classification-origin background, not detector-specific evidence. References [14]–[19] are more directly detection-specific.
4. **Prior-work caveat:** Introduction paragraph 2/Table 1: [1]–[4] establish the reported prior-work sequence only to the degree of available abstracts/metadata; do not use them to claim full-text validation until IEEE PDFs are inspected.
5. **Data availability:** Data availability statement: keep Zenodo v1 record as author-cited but not independently verified; explicitly do not assert verified public files, license scope, or checksum correspondence. Resolve DOI and inspect record/file inventory before claiming reproducibility archive validation.
6. **Claim specificity:** Introduction §3: use [7]–[10], [15], [18], [19], [21] only for their supported subject/method context. Do not imply the current study implements CA4PPE, scene graphs, Sentry–Judge, ViT explanations, D-MFPP/D-CRISP/IntegraXAI, or the Springer detection-loss metric.

### Remaining blockers for closure

- Obtain and inspect the IEEE PDFs for [1]–[4], including first pages and relevant method/result pages.
- Obtain a resolvable Zenodo v1 record or author-supplied export/snapshot and verify DOI, metadata, files, license, checksums, and version history.
- Confirm the exact software implementation and tie convention for Kendall tau-b; add a suitable modern source if required.
- Finish exact page/section references for every claim in the introduction and related-work comparison table.

**Disposition:** The reference-to-claim matrix is substantially strengthened with publisher-level evidence for [7]–[10], [15], [18], [19], [21]–[23]. V41-I remains **IN PROGRESS** because [1]–[4] full text and [24] Zenodo archive identity are unresolved. No manuscript, supplement, data, figures, or numerical result was edited in this follow-up.

## 7. Final follow-up checks — IEEE papers, Zenodo DOI and Kendall tau-b

### 7.1 IEEE [1]–[4]: accessible evidence versus full text

A targeted search was repeated across IEEE Xplore, scholarly indexes, the project Google Drive account and the existing thesis PDF.

- [1] IEEE Xplore search result confirms title, authors, DASA 2025, conference dates and abstract. The abstract reports an operational RF-DETR Small PPE decision-support system and a localized dataset of more than 2,000 annotated images. The thesis PDF in Drive independently lists this publication with pages 204–208 and the same DOI. No separate conference-paper PDF was located in the connected Drive search; IEEE's PDF endpoint was inaccessible to the current retrieval route. **Full-text reading remains not completed.**
- [2] IEEE Xplore search result directly exposes the abstract and conference metadata. It characterizes X-RF-DETR as a conceptual detector-plus-XAI framework and describes a proposed validation plan using public PPE data and standard explanation metrics. The thesis PDF independently lists pages 1048–1052 and the same DOI. No separate paper PDF was found in Drive and IEEE's full-text PDF endpoint was inaccessible. **Abstract and metadata verified; full-text reading remains not completed.**
- [3] The thesis PDF's publication list confirms title, author sequence, conference and accepted/in-press status as of the thesis record. IEEE primary metadata did not render through the retrieval route; secondary indexes report the DOI and a six-layer BIM-integrated framework. **Do not treat the six-layer detail as full-text verified. Full paper not obtained.**
- [4] The thesis PDF's publication list confirms title, author sequence, conference and accepted/in-press status as of the thesis record. Secondary indexes report the DOI and a matched YOLOv11m/RF-DETR comparison. **Full paper not obtained; exact results and method details are not full-text verified.**
- A Drive PDF titled “Final version.pdf” is the author's master's thesis, not the four IEEE conference papers. It supports the publication-list metadata and provides the original study context, but cannot substitute for the proceedings papers.
- The thesis publication list gives the [4] author order as Al-Tayar, Al-Azazi, Saeed, Hassan, Ali, while the current manuscript reference lists Al-Tayar, Al-Azazi, Saeed, Ali, Hassan. This is a **metadata discrepancy requiring reconciliation against the IEEE record/PDF**; do not choose one order based on secondary snippets.
- The IEEE record for [1] and [2] supports the manuscript's broad claims about prior system development and conceptual XAI framework. It does not establish that the present paper repeats their experiments, nor that prior outputs can be claimed as new contributions. The manuscript should retain its explicit prior-work boundary.

### 7.2 Zenodo [24]: direct resolution and repository searches

Checks performed:
- DOI landing URL https://doi.org/10.5281/zenodo.24489644: retrieval route returned inaccessible/internal error.
- Zenodo record URL https://zenodo.org/records/24489644: retrieval route returned inaccessible/internal error.
- DataCite API URL https://api.datacite.org/dois/10.5281/zenodo.24489644: retrieval route returned inaccessible/internal error.
- Exact DOI/title searches in web search returned no matching Zenodo record.
- Exact DOI and archive-title searches in both connected Google Drive accounts returned no matching file/export.
- GitHub repository search did not locate a DOI metadata export or a deposited-file manifest tied to this DOI.
- These failures do **not** prove that the DOI is invalid or that the record does not exist. They do mean there is no independently retrieved authoritative record in the current evidence set.

**Required evidence to close [24]:** a working Zenodo record URL or DataCite JSON export supplied from the account; record metadata (title, creators, publication date, version, resource type); version history; file list and sizes; per-file licenses; file checksums; and comparison against the exact v1 archive package cited in the manuscript. The candidate v2 archive must remain distinct from the published v1 record. Do not state that v1 includes S2.13 or that it matches the current candidate until verified.

### 7.3 Kendall tau-b: definition and implementation source

The current manuscript section 2.8 (V38-B protocol) states that Spearman rho and Kendall tau-b were calculated over sixteen registered regions per target, with average ranks for ties. It does not specify the software function, SciPy version, variant parameter, or explicit tie-correction formula in the extracted methods text.

Authoritative methodological/software evidence now located:
- SciPy scipy.stats.kendalltau documentation explicitly states that the default variant is b, defines tau-b in terms of concordant, discordant and one-variable-only tied pairs, and cites Kendall's 1945 paper on treatment of ties.
- NIST Dataplot documentation explicitly defines tau-b and the tie-only-in-x and tie-only-in-y terms, and distinguishes tau-a from tau-b.
- The SAS statistical procedures guide independently defines the tau-b tie correction.

**Recommended citation action:** retain Kendall (1938) [23] for the foundational rank-correlation work and add Kendall (1945), “The treatment of ties in ranking problems,” Biometrika 33(3), 239–251, DOI 10.1093/biomet/33.3.239, together with the exact software documentation/version actually used. Do not claim SciPy's current default was used unless the archived script/environment confirms scipy.stats.kendalltau(..., variant='b'). Add the exact SciPy version from the archived environment lockfile or execution log; if absent, disclose that it was not retained rather than invent it.

**Method location:** Methods §2.8, paragraph beginning “Tie-aware Spearman rho and Kendall tau-b…”, plus reproducibility/software environment statement. Insert formula/definition and software-version citation there, not in the general Introduction.

### 7.4 Definite correction register — awaiting author review

| ID | Location | Proposed correction | Evidence status |
|---|---|---|---|
| R20-PAGE | References [20] | Correct pages 9734–9745 to 9737–9748 | Definite, official proceedings record |
| R4-AUTHORS | References [4] | Reconcile author order: thesis list and current manuscript differ | Open pending IEEE primary metadata |
| TAUB-DEF | Methods §2.8 | Add tau-b tie-correction definition and Kendall (1945) | Source located; actual code/version still to verify |
| TAUB-SW | Methods/software statement | Identify exact SciPy function/version and variant=b only if supported by archived code/log | Open |
| ZENODO-DOI | Data availability / References [24] | Verify DOI, version, metadata, file inventory, licenses and checksums; correct DOI if author record shows a different identifier | Open / release-critical |
| IEEE-FULLTEXT | Introduction and Table 1 claims [1]–[4] | Check detailed descriptions and exact metrics against proceedings PDFs; avoid claims supported only by abstracts/secondary indexing | Open |

### 7.5 Gate decision

- [1]–[2]: publisher abstract and metadata verified; full paper PDFs not obtained.
- [3]–[4]: thesis publication-list metadata and secondary index data available; authoritative full proceedings records/PDFs not obtained; [4] author-order discrepancy open.
- [24]: unresolved; no record/files/license/checksum verified.
- Kendall tau-b: authoritative definition source located; actual computation implementation/version not yet independently confirmed from archived code.
- Reference [20] pagination: correction confirmed, but not yet applied to manuscript.

**V41-I remains IN PROGRESS.** No manuscript, supplement, numerical result, dataset, archive, or bibliography was modified. The reference matrix and audit register were updated only.
## 8. Author-supplied Zenodo v2 preview evidence (PDF received 2026-12-24)

Inspected the four-page author-supplied PDF titled “PPE Cross-Resolution Reproducibility Archive _ Zenodo2.pdf”. The embedded Zenodo page images and extracted text show:
- Record title: PPE Cross-Resolution Reproducibility Archive; creator: Ezzaldeen Al-Tayar; resource type Dataset; publisher Zenodo.
- The preview displays “Published December 22, 2026 | Version v2”, but also explicitly states that this is a preview of a new record version that has not yet been published. Therefore, the PDF documents a **v2 preview**, not proof that v2 was publicly published at capture time.
- The displayed version citation/DOI is 10.5281/zenodo.25508113. This is distinct from the manuscript's previously cited 10.5281/zenodo.24489644. The PDF does not identify the latter as v1 and does not provide a v1 version history or parent-record metadata.
- The archive description declares 459 Validation-image evaluation results; 48 targets across 24 images; 5,120 perturbation-response records; rank agreement statistics including Kendall tau-b; 264 AUC results and 2,904 curve points; gray/blur comparisons; 4,984 successful requests; 14 figures; scripts, dependencies and SHA-256 checksums.
- The preview says v2 adds retrospective deletion-curve floor audit S2.12 and exploratory raw-score non-additivity analysis S2.13. These are described as descriptive, not causal or additive attribution evidence.
- Licensing scope on page 2: MIT applies to original Python analysis code; CC BY 4.0 applies only to eligible derived numerical data files. The text expressly excludes automatic licensing of third-party materials and says figures and accompanying prose are not separately licensed by this deposit.
- The record description states that original photographs, raw bounding boxes, detector weights and direct source identifiers are excluded. It also cautions that excluding direct identifiers alone does not establish complete anonymization.
- The record limits interpretation to conditional sensitivity-map consistency under the specified detector, target-selection and perturbation protocols; it disclaims causal explanation fidelity, independent-site generalization and worker-level safety compliance.

### Effect on V41-I

This author-supplied PDF is direct documentary evidence for the contents and stated licensing scope of the displayed **v2 preview** and for the DOI string 10.5281/zenodo.25508113. It does not independently verify the public status of the preview, the contents or checksums of downloadable files, the v1 DOI/version, the v1-to-v2 version relationship, or that the manuscript's existing DOI 10.5281/zenodo.24489644 resolves to the claimed v1 archive.

**Required next verification:** obtain the live public record (or Zenodo/DataCite JSON export) after v2 publication, and the v1 record/version metadata. Compare the v1 and v2 file inventories, per-file checksums and licenses. Until then, do not replace the manuscript's v1 DOI with the v2 DOI, and do not describe v2 as a published public record solely from this preview PDF.

**No manuscript, supplement, DOI citation, numerical result, archive file or bibliography was modified.** This section records only the newly supplied documentary evidence.
## 9. Direct audit of author-uploaded v2 ZIP — 2026-12-24

Input: `PPE_Cross_Resolution_v2.zip` (user-uploaded).
ZIP SHA-256: `0dc9d2e5703bd47b4fe47e72b54c090633429418483cea16349c78be087f8863`.

### Integrity and structure
- ZIP opens successfully; 44 entries total, comprising 43 payload files plus `SHA256SUMS.txt`.
- The manifest contains 43 file entries. All 43 payload files were independently SHA-256 hashed and matched the manifest; no missing, unlisted or mismatched payload files were found.
- Archive includes 14 vector PDF figures, Figure_4.svg, analysis scripts, data dictionaries, licenses, dependencies, CSV/JSON/JSONL numerical records.
- CSV row counts include: validation_metrics 459; target_manifest 48; perturbation_scores 5,120; spatial_agreement 48; auc_results 264; curve_points 2,904; residual_regions 960; residual_targets 64; operator_comparison 16.

### Reproduction checks actually executed
- `python -B analysis/reproduce.py`: exit code 0; emitted status PASS. Recomputed TP=3297, FP=806, FN=174; precision 0.8035583719; recall 0.9498703544; micro-F1 0.8706099815; target mean rho 0.6489788815; image mean rho 0.6507583876; bootstrap interval 0.5949574146–0.7043504902; gray mean 0.6942587985; blur mean 0.4810924370; 264 AUC results; 4,984 successful calls.
- `python -B analysis/check_diagnostics.py`: exit code 0; historical checks passed (99 computed AUCs, one undefined); S2.12 passed; S2.13 passed with 960 regional records and all four summary groups verified. Paired image bootstrap reproduced as −0.0028276258 with descriptive interval −0.0177426755 to 0.0061864309.
- The Python process emitted an environment startup traceback to stderr from an unrelated spreadsheet warmup hook, but both requested scripts completed with exit code 0 and the expected PASS messages on stdout. This environment warning did not originate in the archive scripts.

### Licensing and scope read from archive files
- `LICENSE.md` and `README.md` consistently specify MIT for original analysis code and CC BY 4.0 for eligible derived numerical records only; figures/prose are not separately licensed; no rights are granted to source photos, third-party assets, detector weights, hosted services or identifying records.
- The archive states that raw photographs, source crosswalks, boxes, credentials, raw detector payloads and model weights are excluded. It cautions that pseudonymization does not guarantee anonymity and that Child labels do not establish age or work status.
- `requirements.txt` describes the offline figure-recreation environment, not the historical hosted inference environment.

### Effect on Zenodo verification
- The uploaded ZIP is internally consistent and independently reproducible for its archived checks. It is strong evidence for the technical contents of the v2 candidate.
- The ZIP does not contain an authoritative Zenodo record metadata export or a signed/publication receipt, and it does not establish that the v2 preview was publicly published.
- The uploaded PDF preview states v2 DOI `10.5281/zenodo.25508113`; the previously cited v1 DOI `10.5281/zenodo.24489644` remains unverified. The archive itself does not establish the v1 DOI or version lineage.
- Therefore the v2 technical-package audit is **PASS**, while public Zenodo publication/version metadata and v1 identity remain **OPEN**.

### Gate status update
- v2 archive integrity: **PASS (43/43 SHA-256 entries)**.
- v2 numerical reproduction: **PASS**.
- S2.12/S2.13 diagnostic reproduction: **PASS**.
- Component license statements inside archive: **consistent with preview description; rights ownership/third-party clearance not independently proven**.
- Zenodo v2 public publication status: **OPEN — preview PDF explicitly said unpublished at capture time**.
- Zenodo v1 DOI and version relationship: **OPEN**.
- IEEE [1]–[4] full-text checks: **OPEN**.
- Kendall tau-b definition: source found; exact computation software/version still to be tied to archived execution environment if stated in Methods.

**No manuscript, supplement, numerical result, dataset content, or DOI citation was modified.** The ZIP was audited in place; no inference, hosted request, training, or Test access was performed.
## 10. Author-supplied Zenodo published-record evidence — PDF inspected 2026-12-24

Input: `PPE Cross-Resolution Reproducibility Archive _ Zenodo.pdf` (five-page capture of the Zenodo record). The record screenshot is materially stronger than the earlier v2 preview PDF and supersedes its provisional DOI interpretation.

### Record identity and version lineage shown in the supplied PDF
- Page 1 displays **Published December 22, 2026 | Version v2**, title “PPE Cross-Resolution Reproducibility Archive”, creator Al-Tayar, Ezzaldeen, resource type Dataset, and access label Open.
- Page 3 explicitly lists two versions: **v2 — Dec 22, 2026 — DOI 10.5281/zenodo.25508469**; **v1 — Nov 24, 2026 — DOI 10.5281/zenodo.24489644**.
- Page 3 explicitly states the all-versions DOI is **10.5281/zenodo.24489643**, which resolves to the latest version.
- Page 4 repeats the v2 DOI 10.5281/zenodo.25508469 and provides the citation: Al-Tayar, E. (2026). PPE Cross-Resolution Reproducibility Archive [Dataset]. Zenodo.
- Therefore the v1 DOI previously cited in the manuscript, 10.5281/zenodo.24489644, is now directly corroborated by the supplied version-history screenshot. The earlier concern that the DOI might be wrong is resolved at the documentary-evidence level.
- The correct v2 DOI is **10.5281/zenodo.25508469**, not the provisional DOI 10.5281/zenodo.25508113 shown in the earlier preview PDF. Treat 25508113 as a stale/preview identifier and do not cite it.

### Published file and metadata evidence
- Page 2 lists `PPE_Cross_Resolution_v2.zip`, total size displayed as 778.5 kB, MD5 `192b56d3c3f439e77a58fe90e3d3898b`.
- Page 2 displays archive-level license labels MIT and CC-BY-4.0 and repeats the record's restricted scope: MIT for original Python analysis code; CC BY 4.0 only for eligible derived numerical data; third-party materials are not automatically covered; figures and accompanying prose are not separately licensed by this deposit.
- Page 5 shows the record's JSON export control and technical metadata created/modified Dec 22, 2026.
- The supplied record capture is documentary evidence of a published, open v2 record and its displayed version history. It is not itself a live API response or a downloaded Zenodo JSON export.

### Cross-check against the separately uploaded v2 ZIP
- The separately uploaded `PPE_Cross_Resolution_v2.zip` was previously audited: 43/43 payload files matched the internal SHA256SUMS manifest, and the two offline reproduction/diagnostic scripts passed.
- The new Zenodo PDF gives an external MD5 and displayed file size for the published ZIP. A direct byte-for-byte identity claim requires computing MD5 and exact byte size of the separately uploaded ZIP and comparing those values with the screenshot. The earlier SHA-256/internal-manifest checks do not by themselves establish identity with the Zenodo-hosted bytes.

### V41-I status impact
- v1 DOI identity: **DOCUMENTARILY VERIFIED** from the supplied version-history screenshot (page 3).
- v2 DOI identity: **DOCUMENTARILY VERIFIED** as 10.5281/zenodo.25508469 (pages 3–4).
- all-versions DOI: **DOCUMENTARILY VERIFIED** as 10.5281/zenodo.24489643 (page 3).
- v2 published/open status: **DOCUMENTARILY VERIFIED** from page 1's published/open display, subject to the limitation that the evidence is a user-supplied capture rather than a live record/API retrieval.
- exact equality of uploaded ZIP and Zenodo-hosted ZIP: **PENDING MD5 + byte-size comparison**.
- DOI v2 discrepancy: previous provisional DOI 10.5281/zenodo.25508113 is superseded; use 10.5281/zenodo.25508469.

### Required manuscript action — not yet applied
- If the manuscript's Data Availability statement cites v1, retain **10.5281/zenodo.24489644** if v1 is the intended archived version.
- If it cites the updated archive version, cite **10.5281/zenodo.25508469**.
- If it intends to cite the record independent of version, cite **10.5281/zenodo.24489643** and state which version was used for the reported results.
- Do not silently replace the v1 DOI with v2: select the citation based on the actual archived package underlying the manuscript and supplements.

**No manuscript, supplement, bibliography, numerical result or archive was modified in this step. The supplied PDF was used as documentary evidence only.**
### 10.1 Exact hosted-file identity check completed

Computed MD5 and byte size for the separately uploaded `PPE_Cross_Resolution_v2.zip` and compared them with the Zenodo record screenshot on page 2:
- Local uploaded ZIP size: **778,538 bytes** (778.538 kB decimal; displayed by Zenodo as 778.5 kB).
- Local uploaded ZIP MD5: **192b56d3c3f439e77a58fe90e3d3898b**.
- Zenodo screenshot MD5: **192b56d3c3f439e77a58fe90e3d3898b**.
- Zenodo screenshot size: **778.5 kB**.

**Result: exact MD5 match and displayed size match.** This establishes that the separately uploaded ZIP is byte-identical to the file represented by the supplied Zenodo v2 record screenshot, to the strength of the MD5 digest and size evidence. Combined with the prior 43/43 SHA-256 internal manifest verification and successful reproduction scripts, the v2 archive-file identity and integrity checks are now PASS.

Remaining limitation: the evidence is the user's captured Zenodo record page, not an independent live Zenodo API retrieval. The captured record nevertheless explicitly shows the record as Published/Open and gives version DOI, v1 DOI and concept DOI.
## 11. Kendall tau-b implementation audit — 2026-12-24

### Source-code finding
- Inspected `research/seer-ppe/tools/analyze_v34a_spatial_map_alignment.py` at the audited branch. The script defines a local `kendall_tau_b(x, y)` function; it does not call `scipy.stats.kendalltau`.
- The implementation explicitly counts concordant pairs (C), discordant pairs (D), ties only in x (T_x), and ties only in y (T_y), skips pairs tied in both, and returns `(C-D) / sqrt((C+D+T_x)(C+D+T_y))`. This is the standard Kendall tau-b coefficient.
- Inspected `research/seer-ppe/tests/test_v34a_spatial_map_alignment.py`. It includes a tie-handling unit test with expected tau-b = 0.5.
- Inspected `research/seer-ppe/requirements-min.txt`: NumPy >=1.24 and SciPy >=1.10 are broad package requirements for the project, not evidence that SciPy's tau implementation was used for this statistic.
- Inspected the v2 archive scripts and `requirements.txt`: archive reproduction/figure scripts do not import or invoke SciPy for Kendall tau-b. The archive stores precomputed tau values; its reproduction scripts verify stored summaries and regenerate figures rather than recalculating tau from raw paired rankings.

### Independent numerical cross-check
- Reimplemented the exact repository function in an isolated check and compared it with `scipy.stats.kendalltau(..., variant='b')` on seven cases: tied in x/y, concordant, discordant, mixed ties, and constant-rank degeneracy.
- All defined coefficients agreed to floating-point precision: 0.5, -1.0, 1.0, -0.875 and 1.0. In the two constant-vector cases, both methods returned an undefined result (repository `None`; SciPy `NaN`).
- This verifies the mathematical implementation against SciPy's reference behavior on the tested cases. It is not a full proof over all possible inputs, but the implementation and test are transparent and auditable.

### Methodological disposition
- The earlier action “identify the exact SciPy version actually used” is **not applicable** to the V34-A tau-b calculation because the project implementation is custom Python, not SciPy.
- Do not add a SciPy version claim to the manuscript unless a separate analysis path is found that actually calls SciPy for tau-b.
- Retain Kendall (1938) as the foundational rank-correlation citation and add Kendall (1945), “The treatment of ties in ranking problems,” Biometrika 33(3), 239–251, DOI 10.1093/biomet/33.3.239, for the tie-adjusted tau-b definition. The current SciPy documentation is useful as an independent methodological cross-check, not as the software actually used.
- Recommended Methods §2.8 wording should state that tau-b was calculated using the explicit concordant/discordant/tie-count formula implemented in `analyze_v34a_spatial_map_alignment.py`; it should not name SciPy as the computational engine.

### Kendall gate status
**PASS — formula, source implementation and unit-test evidence verified; no SciPy runtime version needs to be asserted for this calculation.**

## 12. IEEE [1]–[4] final retrieval status

Repeated searches were made for the exact DOI/title records and IEEE PDF endpoints. Search-index results confirm [1] publisher metadata and abstract; [2] metadata/abstract and a secondary record with pages 1048–1052; [3] and [4] metadata are corroborated by secondary indexing and the thesis publication list. The IEEE stampPDF endpoints could not be retrieved through the current web/connector route. The connected Drive searches did not return the four individual proceedings PDFs; the available “Final version.pdf” is the author's thesis, not those conference papers.

Consequently, [1]–[4] full-text verification remains **OPEN**. Abstracts and secondary metadata must not be represented as full-text review. Exact detailed claims and results should remain qualified until the proceedings PDFs are inspected.

### Specific metadata checks to perform when PDFs are available
- [1]: first-page author/title/DOI/pages; dataset size and exact model results on the relevant methods/results pages.
- [2]: first-page metadata; conceptual versus implemented status; exact description of the proposed validation plan.
- [3]: first-page metadata and author sequence; confirm six-layer architecture and BIM/AHP-TOPSIS details from the paper itself.
- [4]: first-page author sequence (current manuscript differs from thesis publication list); confirm detector variants, matched split/protocol and reported metrics.

**V41-I remains IN PROGRESS solely on the full-text review of IEEE references [1]–[4] and any resulting claim/bibliographic corrections. Kendall tau-b implementation gate is closed. No manuscript, supplements, results or bibliography were modified.**

## 13. V41-I closure decision — prior-publication evidence scope correction (2026-12-24)

### Decision
**V41-I reference-review gate: CLOSED WITH CLAIM-SCOPE CORRECTION.** The absence of the four complete conference PDFs is no longer treated as a manuscript-blocking gap because the manuscript has been revised so that no detailed method, numerical result, dataset protocol, or performance claim from [1]–[4] is used as evidentiary support.

### Evidence hierarchy and what is actually established
- [1] IEEE Xplore publisher record and abstract retrieved. It establishes the publication title, authors, conference, DOI and abstract-level description of an RF-DETR-based PPE decision-support system using a localized dataset of over two thousand annotated images. It does not establish the exact corpus inventory, historical split metrics, or detailed experimental protocol used in earlier drafts.
- [2] DOI/title/author/conference/page metadata and an indexed abstract retrieved from a secondary bibliographic index. The abstract describes X-RF-DETR as a conceptual explainable/trustworthy PPE decision-support framework and describes a proposed validation plan. It does not support the earlier draft's assertion that [2] reported a completed 300-image comparison or supplied the present archived 8×8/4×4 measurements. Those unsupported attributions have been removed.
- [3] DOI/title/author/conference metadata corroborated by an indexed bibliographic record. The manuscript now characterizes it only at title/topic level as BIM-integrated explainable PPE vision; it makes no detailed claim about its architecture, layers, metrics, or results.
- [4] DOI/title/author/conference metadata corroborated by an indexed bibliographic record. The manuscript now characterizes it only at title/topic level as a YOLOv11m/RF-DETR comparison; it makes no detailed claim about its dataset splits, matched protocol, metrics, or outcomes.
- Full-text inspection of [1]–[4] was not performed. This is stated in the manuscript's related-work comparison basis and prior-dissemination disclosure; no abstract or secondary metadata is represented as full-text review.

### Corrective manuscript actions applied
Created ARRAY_MANUSCRIPT_V43_07_REFERENCE_SCOPE_CORRECTED_2026-12-24.md as a new working revision; prior V43-06A source remains unchanged.
1. Replaced detailed claims about [1]–[4] with cautious descriptions supported by available bibliographic records and indexed abstracts.
2. Corrected [2]: it is described as a conceptual framework with a proposed validation plan, not as a completed empirical 300-image study or source of the present cross-resolution results.
3. Removed unsupported historical claims attributed to [1]/[4], including exact confidence and validation/test F1 values, from the comparison paragraph. The manuscript now points to its own archived manifests for the present corpus inventory and current analysis inputs.
4. Reframed Table 1 as a conservative title/abstract-level scope comparison and explicitly states that it is neither a full-text review nor a dataset-level overlap audit.
5. Retained [1]–[4] for transparent prior-dissemination disclosure, but no scientific result in the present paper depends on inaccessible full-text details from those records.
6. Added Kendall (1945), DOI 10.1093/biomet/33.3.239, as the primary tie-treatment citation for tau-b; Methods now cites it for the tie-aware coefficient. The local tau-b implementation gate remains PASS and does not claim SciPy as the computational engine.

### Remaining limits — explicitly non-blocking for this reference gate
- The four conference full texts have not been inspected; consequently, detailed comparisons, exact prior-study metrics and fine-grained overlap statements are intentionally absent.
- The author must still certify the accuracy of prior-publication disclosures, resource reuse rights, image provenance and any text/figure reuse. Bibliographic metadata cannot establish permissions or authorship.
- This closure does not close the separate image-rights, ethics/release, final author-review, or final package-build gates recorded elsewhere in the project.

### Validation rule
The [1]–[4] reference gate may be reopened only if a new manuscript revision reintroduces a detailed claim that depends on information unavailable from the verified bibliographic records/abstracts, or if primary bibliographic metadata is contradicted by publisher records. Otherwise, further attempts to obtain the PDFs are not required to support the revised manuscript's limited claims.

**Final V41-I status: CLOSED.** Kendall tau-b implementation: PASS. IEEE [1]–[4]: bibliographic identity and abstract/title-level scope documented; full-text claims deliberately excluded. Manuscript revision created and original numerical results, data, and prior source files left unchanged.
