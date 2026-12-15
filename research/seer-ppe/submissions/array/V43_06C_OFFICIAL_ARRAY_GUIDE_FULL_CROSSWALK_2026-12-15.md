# V43-06C — Official Array Guide for Authors: full manuscript crosswalk
Date: 2026-12-15
Status: Official 20-page Array Guide for Authors PDF supplied by the author and inspected. This report supersedes provisional guide assumptions in V43-04A, V43-06A and V43-06B where they differ. Scope: current V43-06A numeric-style Markdown working manuscript, V43-05B Word review package, cover letter, Highlights, title page, declarations and S1/S2 supplements. No research data, inference results, model, source images or numerical values were changed.

## 1. Controlling source and relevant pages
The uploaded official PDF, Guide for authors — Array — ISSN 2590-0056, is 20 pages.
- pp. 2–3: aims and scope, article types, review.
- pp. 4–7: submission declaration, authorship, competing interests, funding, generative-AI declaration.
- pp. 8–10: inclusive language, sex/gender reporting, image manipulation, studies in humans and human biological material.
- pp. 10–14: editable file format, title page, abstract, keywords, highlights, graphical abstract, equations, tables, figures, AI-assisted artwork, supplementary material and research data.
- pp. 15–18: article structure, acknowledgements, CRediT, appendices, references, dataset and software citations.
- pp. 18–19: submission checklist, online submission and transfer.
This official guide now controls over the earlier secondary guide summaries. The 2026/12/10 provisional crosswalk must not be used as final evidence where it conflicts with this PDF.

## 2. Aims, scope and article type
Array identifies itself as an international, open-access, multidisciplinary computer-science journal. Its explicit subject areas include Artificial Intelligence, Machine Learning and Robotics; Computer Vision, Speech and Pattern Recognition; Industrial Engineering; and Interdisciplinary Applications (p. 2). It states that submissions must be novel, technically sound and clearly presented. Regular papers include research papers reporting new results and reviews; technical notes are limited to 10 pages in the standard Elsevier format and include short communications, correspondence, discussions and opinion papers (p. 3). The review process is single-anonymized and normally uses at least two external reviewers (p. 3).

**Scope assessment: STRONG.** The manuscript directly addresses explainable computer vision/object detection and uses PPE monitoring as an industrial application. Its strongest positioning is a computer-vision/XAI evaluation paper, not a claim to have developed a new PPE detector, an occupational-health intervention or a validated worker-compliance system.

**Article type: REGULAR RESEARCH PAPER.** The paper reports original empirical measurements, methods, results, limitations, tables, figures and supplements. It is not a review, opinion or short correspondence. The 19-page V43-05B review-layout PDF is not itself the standard Elsevier formatted page count, but the work is substantively a regular paper and should not be submitted as a Technical Note. Select the exact corresponding label in the live transfer portal.

**Novelty/technical-soundness position:** The manuscript's defensible contribution is a narrow empirical diagnostic: signed target-matched spatial-rank agreement between registered 8×8 and 4×4 perturbation grids, with explicit missing-match accounting and a gray/blur fill-operator control. The manuscript appropriately disclaims a new detector, new explainer, causal faithfulness, independent-site generalization and worker-level safety effectiveness. This framing must remain consistent in title, abstract, introduction, results, discussion and cover letter. Scope fit is not a prediction of acceptance.

## 3. Exact editorial crosswalk
| Guide requirement | Current manuscript/package evidence | Status | Required action |
|---|---|---|---|
| Concise informative title; avoid abbreviations/formulae where possible (p. 10) | Full title spells out Personal Protective Equipment; no equation or unexplained acronym | PASS | Retain unless author chooses a shorter title; no guide-driven title change is required |
| Full author names and affiliation; full postal address including country (pp. 10–11) | Author, Faculty of Engineering and Information Technology, Taiz University, Yemen, corresponding email and ORCID are in the title-page record; postal address was omitted rather than guessed | PARTIAL | Author must provide/confirm the full institutional postal address and any required department/address details |
| Corresponding author and email on title page (p. 11) | One author and corresponding email are recorded | PASS, subject to author confirmation | Confirm email and matching author metadata in portal |
| Editable Word/LaTeX source; Word single-column; PDF alone not acceptable (p. 10) | V43-05B contains Word review files, but uses author–year references. V43-06A is a Markdown working source and has not been rebuilt as an Array-numbered DOCX | OPEN | Generate a clean DOCX from V43-06A, single-column, editable, then render and inspect the exact new file |
| Abstract ≤250 words; factual, standalone, purpose/method/results/conclusion (p. 11) | V43-06A abstract = 238 whitespace-delimited words; states purpose, procedure, main results and bounded conclusions; no references; PPE is defined; AUC is defined | PASS, with small margin | Keep content and labels if desired; the guide does not require an unstructured abstract. Recount in the final DOCX and preferably retain a safe margin below 250 |
| 1–7 English keywords; avoid phrases using “and” or “of”; abbreviations only if established (p. 11) | Six English terms: personal protective equipment; RF-DETR; explainable artificial intelligence; perturbation sensitivity; spatial robustness; object detection. None uses “and” or “of”; RF-DETR is the model name | PASS / minor style review | Retain six or refine indexing terms; no mandatory change identified |
| Highlights encouraged; 3–5 bullets; ≤85 characters including spaces; separate editable file with “highlights” in filename (p. 11) | Five bullets; measured lengths 77, 71, 72, 76 and 71. V43-05B review archive contains a separate Highlights Word output; live portal inventory not inspected | CONTENT PASS; UPLOAD OPEN | Rebuild/retain a separate editable Highlights file from the final version and name it with “highlights”; confirm upload slot |
| Graphical abstract encouraged, separate, ≥1328 px wide and horizontal (p. 11) | No graphical abstract prepared | OPTIONAL / NOT A BLOCKER | Do not delay submission solely for this. Create only if author elects to provide one and can meet specifications |
| Equations editable text, variables italic, consecutive numbering (p. 12) | Seven display-equation blocks preserved in V43-05B QA; current Markdown has editable math source | PARTIAL | Inspect final DOCX equation objects and verify consecutive numbering, italic variables, and cross-references; do not rasterize equations |
| Tables editable, cited, consecutive, captioned; notes below; avoid vertical rules and shading (p. 12) | Six main tables, two S1 tables and seven S2 tables are reported in V43-05B QA; Markdown tables are source-editable | PARTIAL | Verify actual DOCX tables are editable, all tables are cited and consecutively numbered, captions/notes are correctly placed, and no vertical rules or cell shading remain |
| Figures cited and numbered by appearance; separate logical files; captions (pp. 12–13) | Four main and ten supplementary vector PDF artwork assets are pinned in V43-05B build manifest; manuscript/S1 contain figure captions and figure links | PARTIAL | Ensure all 14 are separate upload files with logical names, captions, exact order and no missing figure references; verify font embedding in vector PDFs and legibility at publication size |
| Artwork format/resolution (p. 13) | Artwork is reported as vector PDF; this is an accepted vector-drawing format | PARTIAL | Verify embedded fonts or text saved as graphics; inspect each final PDF. Raster/photo 300-dpi requirements apply if raster photos are supplied |
| Image integrity and AI-assisted artwork (pp. 8, 13) | Figure 4 is a conceptual vector schematic and its caption names ChatGPT/GPT-6.2 assistance. The general AI declaration discloses data-derived figure scripting. The author states no primary research photos were generated or edited by generative-image tools | CONTENT PASS, final proof OPEN | Preserve the disclosure in Figure 4 caption and general AI statement; verify plots/maps are reproducibly derived from underlying data and no primary observed image has been AI-created or altered |
| Supplementary material relevant, cited, submitted at same time, with concise captions (p. 14) | S1 and S2 are described in the manuscript and have separate working sources; V43-05B package reports 13-page S1 and 9-page S2 | PARTIAL | Build clean final S1/S2 files, add concise upload captions, verify all files are cited, remove internal “working”, “release gate”, repository-production and sign-off notes; supplement is published exactly as received |
| Research data: repository deposit encouraged; cite/link or explain non-sharing (p. 14) | Data availability points to Zenodo DOI 10.5281/zenodo.24489644 and explains exclusion of raw photos; exact deposited bytes and release rights remain unverified | OPEN | Complete final Zenodo identity/byte/inventory/privacy/license verification before finalizing the statement; remove internal release-gate wording only after evidence is complete |
| Article structure with numbered sections/subsections (p. 15) | Sections 1–5 and numbered subsections are present | PASS | Retain consistent numbering; ensure references to sections use their numbers |
| Acknowledgements before references (p. 15) | No Acknowledgements section is currently present | CONDITIONAL | Add only if any individual provided research, language, writing or proofreading assistance that should be acknowledged; otherwise no invented acknowledgement |
| CRediT contribution statement (pp. 15–16) | Sole-author CRediT roles are present | PASS, subject to author proof | Confirm every claimed role is accurate; retain only roles actually performed |
| References: square-bracket numbers, first-citation order; journal abbreviations per LTWA (pp. 16–18) | V43-06A in-text citations use bracketed numbers. Automated parsing confirms references [1]–[24] first appear sequentially and all 24 are cited. However, the bibliography entries remain author–year/APA-like and use full journal titles | PARTIAL / MAJOR FORMATTING | Reformat every entry to Array's numeric Elsevier examples (initials before surnames, source-appropriate bibliographic structure, LTWA journal abbreviations, volume/year/pages or article number, DOI where available); recheck all citations after reformatting |
| Dataset citation with [dataset] marker and complete metadata (pp. 17–18) | Ref. [24] identifies Al-Tayar, archive title, Zenodo, v1, 2026 and DOI, but currently uses “[Data set]” after title | PARTIAL | Normalize to the guide's exact [dataset] marker convention and verify DOI, year, version, repository record and deposited item |
| Software citation (pp. 17–18) | Code availability says the archive includes analysis/figure-generation code and dependencies, but no clearly formatted software reference is present | OPEN | Once archive contents are verified, cite the versioned software/code as software with creator, title, repository/venue, date, persistent identifier and version; if dataset and software share a DOI, label their distinct roles clearly rather than inventing a second DOI |
| Funding statement (p. 6) | Current text says self-funded/no specific research grant and discloses Roboflow's 50 monthly credits as non-cash support | PARTIAL | Use the guide's standard no-specific-grant wording: “This research did not receive any specific grant from funding agencies in the public, commercial, or not-for-profit sectors.” Retain a separate accurate disclosure of Roboflow non-cash platform credits and its role/non-role |
| Declaration of competing interests (p. 5) | Narrative statement exists; V43-05B competing-interest file is a review worksheet, not the publisher-generated tool output | OPEN | Complete Elsevier's declarations tool, choose the truthful option, generate the Word declaration and upload it in the portal; disclose platform support consistently |
| Generative AI declaration (pp. 6–7) | Separate section is in the correct position before references and lists tool, purposes and outputs. It explicitly says the author reviewed only part, not all, of AI-assisted material | CONTENT PRESENT; AUTHOR APPROVAL OPEN | Author must review and verify all AI-assisted text, references, code-derived figures, tables and interpretations, edit as needed, and confirm full responsibility before submission. Do not falsely amend the statement before this is done |
| Inclusive language (p. 7) | Current framing uses neutral occupational terms; no obvious exclusionary wording identified in the inspected sections | NO OBVIOUS ISSUE | Retain neutral language and avoid inferring personal attributes from images |
| Sex/gender reporting (pp. 7–8) | No sex/gender analysis or explicit limitation statement identified in the current manuscript | OPEN / MINOR-MAJOR CONTEXTUAL | If these variables were not collected or analyzed, state that explicitly as a limitation and do not infer sex/gender from appearance; author must confirm |
| Human studies, human data and images (p. 9) | Current ethics text says retrospective image analysis, routine field photographs, reported agreement to photography and organizational permission; no separate research-specific consent, no formal ethics approval ID or documented waiver/exemption; guardian permission unavailable where applicable; 31 Child annotations across 22 images | CRITICAL OPEN | Obtain a documented determination from the competent institutional ethics committee/authority on approval, exemption or non-applicability for the original collection and present secondary analysis; establish applicable informed-consent and consent-for-publication evidence, especially for identifiable people/minors. Explain safeguards and privacy. Do not claim approval, waiver or exemption without documentation |
| Identifiable image consent (p. 9) | No raw photographs are intended for public release; derived outputs are intended to be non-identifying, but no independently inspected evidence establishes that all source images/derived figures are fully anonymized or that written consent for identifiable material exists | CRITICAL OPEN | Confirm whether any person can be identified from source images, figures, annotations, filenames, metadata or context. Obtain required written consent for identifiable participant material or exclude the material and related outputs from the article/release where scientifically and legally possible |
| Third-party permissions and source rights (pp. 12, 18) | Earlier corpus includes selected open-source imagery; source-specific licenses/permissions and cloud-processing scope are not fully evidenced in the current release record | CRITICAL OPEN | Complete source-by-source rights register for research use, cloud processing, derivatives and publication; obtain permissions or exclude material whose use cannot be substantiated |
| Submission declaration and author approval (p. 4) | Manuscript says exclusive consideration must be confirmed; AI declaration says final author proof remains; no portal approval performed | OPEN | Author must affirm no concurrent consideration, all authorship details, approval of final version and responsible-authority approval where applicable; confirm transfer has replaced rather than duplicated prior consideration |
| Submission checklist and transfer (pp. 18–19) | Existing transfer to Array is the intended route; portal inventory, final generated PDF and live declaration/file slots have not been inspected | OPEN | Complete the existing transferred record only; compare file inventory, upload final editable manuscript, separate artwork and supplements, declarations and Highlights as required; build, inspect and approve the portal PDF. Do not create a parallel submission |

## 4. Verified quantitative checks on current working sources
- V43-06A abstract: 238 whitespace-delimited words, below the 250-word ceiling.
- Keywords: 6, within the 1–7 range.
- Highlights: 5 bullets, 77 / 71 / 72 / 76 / 71 characters; all below 85.
- Main references: 24 entries, numbered [1]–[24].
- First-citation order: [1], [2], ... [24] (ranges expanded during the check); every reference number is cited.
- V43-05B QA package: main manuscript 19 pages, 6 tables, 4 embedded main figures; S1 13 pages, 2 tables, 10 supplementary figures; S2 9 pages, 7 tables; separate title page, cover letter, Highlights, declaration review copy and competing-interest review copy.
- V43-05B has a manual rendered-package review record, but it is the author–year review package. V43-06A is the numeric-style Markdown working source; its build result explicitly says review-only automated checks and does not certify a new visually inspected Array-numbered DOCX/PDF.
- The 05B author-review DOCX and the 06A numeric Markdown source must not be confused or submitted as if they were the same final version.

## 5. Corrections to earlier provisional recommendations
1. The official guide does not require an unstructured abstract. The existing structured-label abstract is acceptable if it remains factual and within 250 words.
2. A graphical abstract is encouraged, not mandatory. Its absence is not a compliance failure.
3. The 10-page maximum applies to Technical Notes, not to Regular Research Papers.
4. The guide itself confirms numbered square-bracket citations and LTWA journal-title abbreviations; the numeric in-text working copy is appropriate, but the bibliography still needs full style conversion.
5. The guide's human-research policy is a substantive gate, not a wording-only formatting issue. A retrospective computational analysis does not, by itself, establish exemption or remove consent/rights requirements.

## 6. Prioritized closure plan
### Gate 1 — Critical, before final submission
- Obtain institutional ethics committee/competent authority determination for the original image collection and current secondary analysis; document approval, exemption or non-applicability as applicable.
- Resolve participant consent and consent-for-publication requirements, including safeguards for any minors or identifiable individuals.
- Complete source-specific permissions and rights for all original/open-source images, cloud processing and derivative publication materials.
- Author reviews all AI-assisted material and accepts full responsibility.

### Gate 2 — Required editorial/technical correction
- Convert the 24-entry bibliography to Array's numeric reference format and LTWA abbreviations; correct the dataset marker and add a software reference when supported by the verified archive.
- Rebuild the final DOCX from V43-06A; ensure single-column layout, editable tables/equations, complete title page postal address, final funding statement and clean declarations.
- Rebuild clean S1/S2 and figure files; remove all working/release-gate/internal notes; check captions, numbering, separate files, vector fonts and supplementary captions.
- Add a sex/gender limitation if confirmed applicable; verify no unnecessary identifying attributes.
- Perform full-page visual proof of the new numbered-reference DOCX/PDF and check all reference/cross-reference pairs.

### Gate 3 — Portal and release
- Verify Zenodo deposited bytes, file inventory, privacy and per-file licenses; finalize data/software statements.
- Use the existing transferred Array record; inspect live file inventory and actual portal article-type/file slots.
- Complete Elsevier declarations tool and all portal statements; build and inspect the publisher PDF.
- Obtain explicit author approval before submission.

## 7. Final verdict
| Dimension | Verdict |
|---|---|
| Array aims/scope fit | STRONG |
| Correct article type | REGULAR RESEARCH PAPER |
| Abstract / keywords / Highlights | PASS |
| Section structure | PASS |
| In-text citation numbering and first-citation order | PASS |
| Full reference-list style | NOT YET COMPLIANT |
| Title-page metadata | PARTIAL — postal address missing |
| Editable Word source in numeric-reference style | NOT YET BUILT |
| Tables/equations/artwork final-format checks | PARTIAL |
| Supplement and data/software release | OPEN |
| AI disclosure | PRESENT; author final review outstanding |
| Ethics / consent / minors / image rights | CRITICAL OPEN |
| Submission portal and author approval | OPEN |

**Overall: The paper is strongly within Array's scope and is correctly positioned as a Regular Research Paper. It is not yet submission-ready under the official guide.** The largest obstacle is not the abstract or scope; it is the unresolved human-image ethics/consent and source-rights evidence. The next technical work is the full Array bibliography conversion and rebuilding a clean, editable, visually inspected DOCX package from V43-06A. No claim of final compliance or submission authorization is made.
