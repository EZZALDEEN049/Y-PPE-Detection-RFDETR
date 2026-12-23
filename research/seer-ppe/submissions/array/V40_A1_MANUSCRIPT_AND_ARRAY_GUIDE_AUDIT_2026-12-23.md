# V40-A1 — Manuscript and Array Guide audit
Date: 2026-12-23
Target: Array (Elsevier)
Pinned source snapshot: `review/2026-12-22-fb90e99f`

## Scope
Read the pinned Markdown manuscript, V39 QA JSON and author review report; checked the current official Array Guide for Authors. No new inference, experiment, image review, or numerical result was generated.

## Objective checks and edits
| Item | Result | Action/status |
|---|---|---|
| Article type | 20-page full research paper; not a technical note | Consistent with regular paper route |
| Abstract | 238 words | Within Array maximum of 250 |
| Keywords | 6 entries | Within Array range of 1–7 |
| Title page | One author, affiliation, email and ORCID present | Postal address added using Faculty P.O. Box evidence |
| Tables/equations | 6 editable tables; 7 editable display equations | V39 QA passed |
| Main/supplementary artwork | 14 artwork PDF hashes recorded in V39 QA | Actual separate-file mapping and per-figure resolution still need portal-package check |
| References | 24 in first-citation order; dataset marker on [24] | V39-A closeout retained; LTWA word-by-word live check remains qualified |
| Highlights | Separate draft prepared, 4 bullets, each 65–71 characters | Optional under Array; file created |
| Graphical abstract | Not found as a separate submission asset in the inspected record | Encouraged, not mandatory; not a submission blocker |

### Title-page address correction
Changed the affiliation line from:
`Faculty of Engineering and Information Technology, Taiz University, Taiz, Yemen`
to:
`Faculty of Engineering and Information Technology, Taiz University, P.O. Box 6169, Taiz, Republic of Yemen`.
The Faculty's official material hosted on `taiz.edu.ye` identifies P.O. Box 6169. Confirm that this remains the current correspondence address before portal submission; no street address was invented.

### Highlights file
Created:
`research/seer-ppe/submissions/array/ARRAY_HIGHLIGHTS_V40_2026-12-23.txt`

- Cross-grid rank agreement was quantified for 48 target detections.
- 45 of 48 targets yielded estimable cross-resolution coefficients.
- Mean Spearman correlation was 0.649 across estimable target pairs.
- Changing gray fill to blur reduced mean paired rank agreement by 0.213.

All four bullets are within the 85-character maximum. Highlights are encouraged, not mandatory.

## Major remaining author/portal gates

### 1. AI declaration — author review not complete
The current manuscript states: “The author reports having reviewed part, but not all, of the AI-assisted material.” Array requires the author to review and verify AI-generated output, disclose AI use, and take responsibility. Do not silently change the statement to claim full review. Before submission, the author must review all AI-assisted text, code, plots, references and the Figure 4 schematic that are included in the submitted work. Only after this review may the declaration be updated to state that the author reviewed/edited the content as needed and takes full responsibility. Preserve the Methods description of ChatGPT-assisted code/plot preparation and the Figure 4 caption naming GPT-6.2.

### 2. Human-data/ethics policy — separate journal-compliance determination
The current Array Guide states that research involving humans or their data requires appropriate institutional approval and informed consent; identifiable images require explicit written consent, and additional safeguards may apply to vulnerable populations. The manuscript discloses retrospective use of field photographs, capture-time agreement, absence of separate research-specific consent, no formal approval/exemption identifier, and Child-labelled annotations with unavailable guardian permissions where applicable.

The project’s V37 editorial closure remains in force: do not reopen the author’s dataset-history explanation or ask for the same account again. However, internal V37 closure cannot override Array's published human-data policy. The competent institutional/journal interpretation must be established before a submission claim is made. Do not invent ethics approval, exemption, consent for publication, or guardian permission. If the journal determines the current evidence is insufficient, submission remains blocked irrespective of V37's editorial closure.

### 3. Declarations tool
Array instructs all authors to complete the Elsevier declarations tool and upload its generated Word file. The manuscript's competing-interest paragraph does not substitute for the separate generated document. This is a portal task; it has not been completed or verified here.

### 4. Submission approval and metadata
Before submission, confirm:
- final approval of the exact version by the sole author;
- corresponding-author details and current postal address;
- exclusivity / not under consideration elsewhere;
- funding and non-cash platform credits;
- competing interests;
- data availability and repository link;
- publication permissions and figure/source rights under the V37-approved release policy.

### 5. Figure/supplementary package
V39 QA establishes hashes and document integrity, but not the final mapping of every figure to the separate artwork files required by Array, nor the actual pixel dimensions/resolution of each image in the portal-ready package. Perform this check against the exact extracted V39 package before upload. Both supplements must be cited in the manuscript and submitted at the same time; Elsevier states that supplementary material is published as received.

## Decision
**V40-A1: PARTIALLY COMPLETE.** Objective edits completed: title-page postal address and separate highlights draft. Abstract and keyword counts are compliant. Author-wide AI review, ethics-policy applicability, declarations-tool output, final figure/supplementary asset audit, and portal declarations remain open.

**Submission status: NO-GO pending the specific gates above.** This is not a reopening of V37; it is a current Array-specific compliance and author-approval check.

## Official sources checked
- Array Guide for Authors: https://www.sciencedirect.com/journal/array/publish/guide-for-authors
- Array title-page, abstract, keywords, highlights, figures, supplements, data and checklist instructions: see sections in the official Guide.
- Taiz University Faculty material identifying P.O. Box 6169: https://taiz.edu.ye/control/uploads/EngFawzi/ConditionsForAdmissiontoMasters.pdf

### CRediT correction
Added **Data curation** to the sole author's CRediT roles. This is supported by the recorded author role in collecting, reviewing, selecting and preparing the Y-PPE corpus. The author must still approve the final CRediT statement as part of final manuscript sign-off.


### Exact Array human-data policy implications confirmed
A direct read of Elsevier's linked Human Research policy confirms:
- Research involving human participants, living or deceased, **including their data**, is expected to comply with relevant law/institutional guidelines and appropriate institutional committee approval, with an ethics statement.
- Informed consent is required for research involving human participants and their data; consent for publication is also addressed.
- Vulnerable populations, including children, require appropriate safeguards and legal-representative consent where applicable.
- For publication of identifiable images, explicit written consent is required. Fully anonymized non-identifiable images may not require formal publication consent, but the policy separately requires an appropriate human-research ethics/consent basis for the research itself.
- Simply blurring a face or obscuring identity is not, by itself, sufficient where consent has not been obtained.

Consequently, the absence of new recruitment or new photography does not automatically establish exemption. The V37 disclosure strategy remains closed as an editorial decision, but a competent institutional/journal determination is still needed to establish whether this retrospective dataset analysis falls within the human-data policy and what evidence/safeguards Array requires. The 31 Child-labelled annotations across 22 images are not verified individuals/ages, but they make the vulnerable-population clause relevant to the determination.


### V39 rebuild workflow status after V40 source edits
- The Array rebuild workflow was automatically triggered by the V40 title-page and CRediT source edits.
- Run `51335725208` (source commit `213cdca4d546743e41708b2639c7961212c4ce11`) was still `in_progress` at the last status check, with dependency installation running.
- Run `51335968783` (source commit `1f976b29b02f659a5e53bc54173937b311597891`) was queued/pending at the last status check. It includes the Data curation CRediT correction.
- The prior V39 ZIP must not be treated as the updated V40 package until a successful run has rebuilt the Word/PDF files, refreshed QA/checksums and committed the new archive. The separate highlights file is currently outside the V39 ZIP.


## V40 final author-review package — locally built and verified (2026-12-23)

A complete downloadable author-review ZIP was assembled from the successful V39 artifact `ARRAY_V39_REBUILT_AUTHOR_REVIEW_NOT_FOR_SUBMISSION` (run `50944650046`, artifact `17500071631`). The updated DOCX files were edited directly and all three PDFs were freshly exported in the build environment.

### Package contents and checks
- Main manuscript: DOCX + PDF, **20 pages**, 6 editable tables.
- Supplementary S1: DOCX + PDF, **8 pages**, 3 editable tables.
- Supplementary S2: DOCX + PDF, **7 pages**, 9 editable tables.
- Separate artwork: **14 PDF files** (4 main + 10 supplementary).
- Submission support: Highlights and author metadata/declarations checklist.
- ZIP integrity test: passed.
- Manifest and SHA-256 checksum list included.
- Main/S1/S2 DOCX table counts verified as 6/3/9; output PDF page counts verified as 20/8/7.
- Main manuscript affiliation updated with P.O. Box 6169; CRediT updated to include Data curation.
- Existing AI-use statement retained verbatim; it still states that only part of the AI-assisted material was reviewed.
- No experiments, inference, image edits, or numerical data changes were performed.

### Local package checksum
`ARRAY_V40_FINAL_AUTHOR_REVIEW_PACKAGE_2026-12-23.zip`
SHA-256: `9bcc534059eea853bc797bcf7f4c02263809e2b2d121d9fa5b1692ace05eff09`
Size: 5,216,327 bytes.

### Important classification
This is the **final author-review package**, not a submission-authorized package. The V39 QA claims for pixel-identical independent export are not transferred to the new V40 PDFs; the V40 files received structural, table-count, page-count, artwork-count, font-presence and ZIP-integrity checks. Microsoft Word rendering was not independently tested. AI-output author review, Array human-data policy applicability, the generated Elsevier declarations-tool document, and live portal attestations remain outstanding. Do not describe this package as ready for portal submission.
