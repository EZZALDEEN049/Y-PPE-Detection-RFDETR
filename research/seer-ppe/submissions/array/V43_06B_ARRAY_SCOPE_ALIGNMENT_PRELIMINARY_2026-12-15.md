# V43-06B — Preliminary alignment with Array aims, scope and recent editorial direction
Date: 2026-12-15
Status: Preliminary scope assessment from the current V43-05B author-review package and the V43-06A numeric-reference working manuscript. The official downloadable Guide for Authors and live Editorial Manager article-type menu have not yet been supplied or verified. This is not final format approval.

## 1. Source material inspected
- ARRAY_V43_05B_AUTHOR_REVIEW.zip, including the manuscript, title page, cover letter, Highlights, declarations, Competing Interests, S1, S2, four main figure PDFs and ten supplementary figure PDFs.
- GitHub working manuscript ARRAY_MANUSCRIPT_V43_06A_NUMERIC_STYLE_WORKING_2026-12-15.md.
- READ_FIRST.md and QA_REPORT.json in the V43-05B archive. They explicitly state review-only status, unsigned declaration worksheets, no author submission approval, and pending manual visual review.
- The separately uploaded text file named مطابقة دليل المجلة.txt does not contain Array's Guide for Authors or aims and scope; it contains an earlier V38-B experiment-runner/credit-authorization report. It is not usable as journal guidance.

## 2. Array scope — evidence
The official Array journal page describes the journal as an international, open-access, multidisciplinary computer-science journal and explicitly includes:
- Artificial intelligence, machine learning and robotics;
- Computer vision, speech and pattern recognition.
The full scope listing reproduced by university journal-guide catalogues also includes industrial engineering and interdisciplinary applications, among other computer-science areas. The official journal page is the primary source; the catalogue listing is secondary corroboration.
Official pages:
- https://www.sciencedirect.com/journal/array
- https://www.sciencedirect.com/journal/array/publish/guide-for-authors
- https://www.sciencedirectelsevier.com/journal/Array
Related scope/catalogue evidence:
- https://bcul.chronoshub.io/?fq=publisher%3A30&start=260

## 3. Direct alignment of the manuscript
| Array scope area | Manuscript evidence | Assessment |
|---|---|---|
| Artificial intelligence / machine learning | Frozen RF-DETR Small object detector; controlled inference; target-specific score response | Direct |
| Computer vision / pattern recognition | Object detections, bounding-box identity matching, image perturbation, spatially registered 8×8/4×4 maps | Direct |
| Explainable AI | Perturbation-based target explanations, signed response maps, rank consistency, deletion/insertion diagnostics | Direct and central |
| Industrial engineering | PPE inspection context and proposed human-supervised safety-inspection workflow | Applied context; not the core computational method |
| Interdisciplinary applications | Computer-vision/XAI evaluation in construction-safety imagery | Direct application bridge |

Preliminary scope conclusion: **strong thematic fit**. The manuscript is not out of scope. Its best editorial positioning is a computer-vision/XAI diagnostic study with PPE detection as the industrial application, rather than an occupational-health or construction-management paper.

## 4. Evidence from recent Array publications
Recent Array publications demonstrate that the journal has published:
- Explainable anomaly detection using heatmaps: Angiulli et al., “Explaining anomalies through semi-supervised Autoencoders,” Array 28 (2025), 100537, DOI https://doi.org/10.1016/j.array.2025.100537.
- Goal-oriented explainable AI: Nakanishi, “Goal-oriented explainable artificial intelligence for sustainable viticulture,” Array (2026), DOI https://doi.org/10.1016/j.array.2026.100830.
- Object-detection architecture work: Qi et al., “WFFM-TA-YOLO … for Remote Sensing Small Object Detection,” Array (2026), DOI https://doi.org/10.1016/j.array.2026.101210.
- Safety-critical detection and reliability: Dang and Zhang, “URMDet-SimFire: Trustworthy multimodal detection with uncertainty and reliability modeling for fire and smoke analytics,” Array (2026), DOI https://doi.org/10.1016/j.array.2026.101124.

These examples support topical compatibility; they do not establish acceptance likelihood or a direct methodological precedent for this exact manuscript.

## 5. Article type
Recommended category: **Research Article / Regular Research Paper**, using the exact available label in Editorial Manager.
Reason: the manuscript reports an original empirical study with a research question, methods, results, discussion, conclusions, six tables, four main figures, and two supplementary files. It is not a review, opinion paper or short technical note. Do not select Technical Note unless the live Guide/portal specifically instructs otherwise.

## 6. Current manuscript characteristics
- Title: “Cross-Resolution Consistency of Target-Matched Perturbation Sensitivity Maps for Personal Protective Equipment Detection”.
- Abstract: 238 whitespace-delimited words in the current V43-05B Word manuscript; uses structured labels (Background, Objective, Methods, Results, Conclusions).
- Keywords: six.
- Main manuscript export: 19 pages, six tables, four embedded main figures.
- Supplements: S1 (historical ten-target maps and ten supplementary figures); S2 (48-target extension and audit tables).
- Highlights: five bullets; measured lengths 77, 71, 72, 76 and 71 characters.
- References: 24. The V43-05B archive retains author–year citations. A separate V43-06A Markdown working copy has numbered citations in first-citation order; it is not yet an approved or rebuilt submission archive.
- The V43-05B QA report is automated review only; it explicitly leaves manual page-by-page visual inspection pending.

## 7. Main editorial and scientific risks for Array
### Major — contribution must be framed as a computer-science evaluation contribution
The manuscript does not introduce a new detector or a new explanation-generation algorithm. Its defensible contribution is a target-matched diagnostic protocol quantifying signed spatial-rank agreement across fixed grid resolutions, together with missing-target accounting and occlusion-fill sensitivity. The title, abstract, introduction, contributions, results and cover letter must all state this consistently. Avoid wording that implies a new XAI method, explanation ground truth, causal fidelity, worker-level compliance, or safety-effectiveness validation.

### Major — narrow validation domain
The core extension contains 48 purposively selected detections from 24 development-exposed Validation images, all from one fixed RF-DETR Small checkpoint. The paper correctly discloses the absence of independent-site generalization. This limitation is material to a computer-vision audience. The article should explicitly define its estimand as conditional on eligible, reference-matched detections and avoid implying robustness across all detector outputs, models, sites or resolutions.

### Major — proximity to recent object-detection explainability work
The manuscript cites Zieni et al., “Explainability Metrics for Object Detection Models,” first online 18 November 2026, DOI https://doi.org/10.1007/978-3-032-45476-8_10. That chapter proposes a detection-loss-based importance score and discusses masking-parameter/upsampling sensitivity. The manuscript's distinction must be explicit: it does not propose another detection-loss score or benchmark a new explainer; it studies fixed-target signed-response rank consistency between two registered grid resolutions and its dependence on the fill operator. The comparison table and literature discussion should describe the chapter accurately and avoid implying that resolution sensitivity is entirely unexplored.

### Major — deletion/insertion evidence is secondary and partly saturated
The manuscript reports that deletion reached its discrete floor in 10/11 evaluable targets and acknowledges that ranked AUCs use a perturbation mechanism related to the ranking-generation mechanism. This is an important limitation. Keep AUC results as secondary within-protocol diagnostics; do not make them the primary evidence of explanation faithfulness or algorithm superiority.

### Major — ethics and rights are not a journal-scope issue, but remain submission gates
The current manuscript honestly states that no formal ethics approval identifier or documented institutional waiver/exemption is available, separate research-specific consent was not obtained, guardian permissions were unavailable where applicable, and source-specific image rights still require resolution. Scope alignment cannot cure these issues. They must be resolved with competent institutional/policy evidence and source-specific rights records before a GO decision.

## 8. Recommended editorial adjustments — pending the official Guide
1. Keep the work as a Research Article / Regular Paper.
2. Consider a title that leads with the computer-vision/XAI contribution and identifies PPE as the application, for example: “Cross-Resolution Consistency of Target-Matched Perturbation Explanations in Object Detection: A PPE Case Study”. This is a recommendation, not an approved replacement.
3. Recent Array XAI and computer-vision articles use narrative, unstructured abstracts. Consider converting the current labelled abstract into one concise factual paragraph unless the official guide/portal specifies a structured abstract. The current abstract is 238 whitespace-delimited words; check the actual journal limit before editing.
4. Keep the primary contribution on cross-resolution consistency and operator sensitivity. Move extended API-call accounting and noncentral A5/A6 comparisons to supplementary material if they do not directly answer the primary research question.
5. Retain the explicit limitations on development exposure, single detector, selected detections, undefined matches, fill dependence, AUC floor saturation and lack of human explanation ground truth.
6. Retain six keywords provisionally, but consider indexing terms more specific to the computational contribution: explainable object detection; perturbation-based explanation; cross-resolution consistency; occlusion sensitivity; saliency-map robustness; industrial computer vision. Confirm keyword count and format in the official guide.
7. Use numbered references only after confirmation against the official guide or live portal. Recent Array papers provide evidence of numbered references, but the portal/Guide remains controlling.
8. Add an explicit exclusive-consideration statement and confirm sole-author/authorship wording in the cover letter only after the author verifies the facts and the transfer record is the only active submission.
9. Confirm whether title page, highlights, cover letter, graphical abstract, declaration form, competing-interest form, figure uploads and supplementary files are required and how they should be categorized in the portal.

## 9. Provisional verdict
- Scope alignment: **Strong**.
- Article-type fit: **Research Article / Regular Research Paper**.
- Scientific novelty position: **Narrow but defensible if framed as an evaluation/diagnostic contribution; requires precise differentiation from recent object-detection XAI work**.
- Formatting compliance: **Not yet certified**, because the official downloadable Guide for Authors and live portal instructions have not been reviewed.
- Submission readiness: **Not ready** while official guide confirmation, author proof, visual QA, live file-inventory matching, ethics/rights and final Zenodo verification remain open.

## 10. Official documents requested
The author should download the current PDF from the official Array Guide for Authors page and upload it here. If the page presents the aims and scope separately, also save/upload that page or PDF. Do not use generic Elsevier instructions or another journal's guide as a substitute.
