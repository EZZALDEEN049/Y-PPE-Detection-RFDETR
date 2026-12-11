# G07 Reviewer Comment-by-Comment Audit
Date: 11 December 2026
Manuscript ID: RINENG-D-26-23702
Branch: `revision/stage12`

## Audit protocol
For each reviewer item, preserve the comment text as recorded in the current G07 response file, inspect the corresponding evidence and current G06 manuscript, assess whether the response is supported, identify residual limitations, and assign a disposition. The original standalone Editorial Manager decision/reviewer-report file has not yet been located in either connected Drive account. Therefore, quoted comments below are verbatim from the `Original comment` blocks in the G07 working response, but have not yet been independently compared character-by-character against the journal's original report. Do not describe them as independently authenticated originals until that source is obtained.

## R1.1 — Research gap and scientific contribution

### Reviewer comment (verbatim as preserved in G07)
> The research gap and scientific contribution should be clarified more explicitly. Cross-domain generalization and domain adaptation have already been extensively investigated in construction-site object detection. The authors should explain how the proposed bidirectional evaluation differs from previous studies and clarify its methodological contribution beyond applying an existing YOLO11m architecture to two datasets.

### Evidence inspected
1. Google Drive G07 working response: `RINENG-D-26-23702_G07_Response_to_Reviewers_Working` (Google Doc ID `1XqwSBa64EPrvaBDe4AYP5VV-Lq4gq23e6pKravW6j4s`). The R1.1 response labels the item “Addressed by revised framing”.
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
- Do not mark R1.1 finally closed until the standalone original reviewer report is compared against the G07 quotation and the author approves the final response.
- No manuscript or G07 response edits were made in this audit. Manuscript production remains deferred until all 13 comments have been audited.
