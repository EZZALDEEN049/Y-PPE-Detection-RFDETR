# V43-08 — Consolidated Array manuscript source set and closeout register
Date: 2026-12-24
Status: **CONSOLIDATED WORKING SOURCE — NOT FINAL_SUBMISSION_APPROVED**

## 1. Consolidated source files

1. Main manuscript: [ARRAY_MANUSCRIPT_V43_08_CONSOLIDATED_WORKING_2026-12-24.md](ARRAY_MANUSCRIPT_V43_08_CONSOLIDATED_WORKING_2026-12-24.md)
2. Supplement S1: [ARRAY_SUPPLEMENT_V43_08_S1_CONSOLIDATED_2026-12-24.md](ARRAY_SUPPLEMENT_V43_08_S1_CONSOLIDATED_2026-12-24.md)
3. Supplement S2: [ARRAY_SUPPLEMENT_V43_08_S2_CONSOLIDATED_2026-12-24.md](ARRAY_SUPPLEMENT_V43_08_S2_CONSOLIDATED_2026-12-24.md)
4. Author metadata/declarations working sheet retained separately: [ARRAY_AUTHOR_METADATA_AND_DECLARATIONS_V40_2026-12-23.md](ARRAY_AUTHOR_METADATA_AND_DECLARATIONS_V40_2026-12-23.md)
5. V41-I reference and calculation audit: [V41I_REFERENCE_CLAIM_MATRIX_24_2026-12-24.md](V41I_REFERENCE_CLAIM_MATRIX_24_2026-12-24.md)

## 2. Integrated changes carried into V43-08

- V41-I prior-work corrections: references [1]–[4] are described only at the level supported by publisher/indexed bibliographic records and abstracts. Detailed unsupported claims about the prior studies' datasets, metrics and protocols were removed. Full-text inspection is not claimed.
- Kendall tau-b: local concordant/discordant/tie-count implementation retained; unit test and independent cross-check documented; Kendall (1945) added as reference [25] and the Methods citation updated. SciPy is not falsely named as the implementation used.
- Zenodo: Data Availability and reference [24] now identify published version 2, DOI 10.5281/zenodo.25508469. Version 1 remains separately identified as DOI 10.5281/zenodo.24489644. The concept DOI is 10.5281/zenodo.24489643.
- Archive integrity: uploaded v2 ZIP matched the Zenodo record capture's MD5 and displayed size; 43/43 internal SHA-256 entries matched; archived reproduction and diagnostic scripts completed successfully.
- Author CRediT: Data curation was reconciled with the V40 author metadata worksheet.
- S1 and S2 are carried forward without altering experimental values, denominators, target identities or interpretations.

## 3. Preserved scientific results and boundaries

No detector retraining, new inference, Test access, numerical-result editing, or changes to original research data were performed in this consolidation. Main and supplementary scientific results remain sourced from the previously audited V38-B/V34-A ledgers and archives. The historical ten-target cohort (S1) and separate 48-target extension (S2) remain distinct and are not pooled.

## 4. Checks performed on V43-08 source set

- Main manuscript has 25 numbered references; [25] is Kendall (1945), DOI 10.1093/biomet/33.3.239.
- Main manuscript's Methods tau-b citation points to [25].
- Data Availability and reference [24] point to Zenodo v2 DOI 10.5281/zenodo.25508469.
- The v1 DOI is not silently substituted or conflated with v2.
- The reference-scope limitation for [1]–[4] is explicitly disclosed.
- S1 and S2 were copied as separate consolidated source files; no experimental content was regenerated or modified.

## 5. Gates that remain open — do not label this package submission-ready

1. **Human/ethics and institutional applicability:** the manuscript accurately states the absence of a documented formal approval/waiver and lack of separate research-specific consent/guardian evidence where applicable. A retrospective computational design does not itself establish exemption. Array's applicability determination and any required institutional determination remain unresolved.
2. **Image/source rights and release scope:** source-by-source permissions and third-party rights for research use, cloud processing, derivative outputs and public release are not independently evidenced for every source. The archive excludes original photographs, but derivative publication rights still require final rights review.
3. **Author final proof and AI review:** the manuscript still states that only part of AI-assisted material has been reviewed. The author must actually complete review of the entire final manuscript, citations, code-derived figures, tables and interpretations and confirm accountability. Do not convert this to full review before it happens.
4. **Publisher declarations:** the Elsevier/Array-generated Declaration of Interests Word document and any required portal declarations have not been generated or verified.
5. **Final render and artwork cross-check:** V43-08 is Markdown source. A new Word/PDF build, visual inspection of all seven equations, figure/caption mapping, table pagination, font embedding and S1/S2 artwork links have not been performed for this revision.
6. **Portal transfer:** exact live Array portal inventory, current transferred-submission status, generated PDF approval and author approval have not been checked or executed.
7. **Bibliographic scope:** [1]–[4] full texts were not inspected; detailed claims have been removed, which closes the current manuscript's claim-support gate. Do not reintroduce detailed claims without primary full-text verification.

## 6. Release decision

**V43-08 = CONSOLIDATED WORKING MANUSCRIPT + S1 + S2.**
**V43-08 ≠ FINAL_SUBMISSION_APPROVED.**

The reference-review gate V41-I is closed by scope correction; the Kendall tau-b implementation gate is closed; Zenodo v2 archive integrity/reproduction checks are passed. The separate ethics, rights, author-proof, publisher-form, final-render and live-portal gates remain open. No author signature or institutional approval is inferred.

## 7. Next deterministic build sequence

1. Resolve the ethics/institutional and source-rights release determinations using existing project evidence and any genuinely required institutional response.
2. Obtain the author's completed full-content review and approval of the AI disclosure.
3. Generate the current publisher-required declarations output.
4. Build DOCX/PDF and S1/S2 final formats from these exact V43-08 sources; perform full visual and cross-document QA.
5. Compare the rebuilt file inventory with the existing transferred Array portal record, then obtain author approval of the publisher-generated PDF.

## 8. Array-specific final editorial gate review — 2026-12-24

The current official Array Guide for Authors was checked. The manuscript is in scope for computer vision / AI, and Array accepts regular research papers. The guide also requires editable DOC/DOCX (single column), 3–5 Highlights of no more than 85 characters each, declarations of competing interests through Elsevier's tool with the generated Word document uploaded, AI-use disclosure before References, and compliance with human-participant/image-consent requirements. See https://www.sciencedirect.com/journal/array/publish/guide-for-authors.

### Corrections applied to V43-08 source
- Corrected reference [20] proceedings pagination to 9737–9748.
- Removed internal square-bracket release-gate/editorial labels from the Ethics and AI declaration paragraphs, replacing them with plain factual statements of what is and is not documented.
- Preserved the statement that formal ethics approval/exemption, research-specific consent and guardian permission (where applicable) are not established in the reviewed record.
- Preserved the requirement that the author independently reviews and approves the complete final manuscript and AI-assisted content; no claim of completed full author review was added.

### Critical submission decision
**NO-GO for final submission at this time.** Array's current human-studies instructions require appropriate institutional approval for studies involving humans and informed consent, and require explicit written consent for identifiable participant images; additional safeguards may apply to vulnerable populations. The project record states that photographs include people, contains 31 Child-labelled annotations across 22 images, does not contain documented research-specific consent or guardian permissions, and has no formal ethics approval/exemption identifier or institutional determination. The author-reported agreement to photography during routine field work and organizational permission for research use are distinct from research consent, guardian permission, ethics approval, and consent for publication of identifiable images. The current manuscript accurately discloses these limits, but a disclosure does not satisfy a requirement that may apply. The institutional applicability determination and source-specific permission scope must be resolved before submission; the assistant cannot create or infer them.

### Additional submission blockers
- The AI disclosure is factually transparent but does not establish that the author has completed the required full review of all AI-assisted material and approved the final version.
- The Elsevier Declaration of Interests tool must be completed by the author; the resulting DOCX is not present in the consolidated source set.
- Current V43-08 Markdown sources have not yet been rendered into a matching final DOCX/PDF/S1/S2 file set in this build. The older V40 Word/PDF outputs are not V43-08 and must not be relabelled as such.
- Figure and derived-output publication rights must be assessed against source-specific permissions and the actual items to be released.

**Final disposition:** V43-08 remains the consolidated scientific source. It is not a final submission package, and no FINAL_SUBMISSION_APPROVED status is assigned. The newly corrected reference pagination and editorial prose do not change scientific data or results.

## 10. V43-09 — Array human-data policy determination (2026-12-24)

A live read of the official Array Guide (section "Studies in humans", lines 349–367) establishes that Array requires appropriate institutional approval for studies involving humans and their data; informed consent and publication consent are addressed separately; identifiable images require explicit written consent; and any exemption/non-review position must be explained with the basis and safeguards. Elsevier's human-research policy additionally addresses vulnerable populations and legal representatives.

The present project is retrospective and involves no new recruitment, photography or intervention, but it analyzes an image corpus depicting people. The existing record documents capture-time agreement as author-reported, organizational permission as author-reported, no separate research-specific consent, no formal ethics approval/exemption determination, 31 Child-labelled annotation instances across 22 images (not verified ages or unique children), and guardian permission unavailable where applicable. Metadata removal is not proof of full anonymity. Excluding raw images from public release reduces dissemination risk but does not itself settle the ethics-review/consent requirements for the underlying secondary use.

**V43-09 conclusion: NO-GO for submission pending written determination by the competent institutional ethics/research-governance body and final exclusion/clearance of any person-identifiable or unresolved-rights visual material.** V41-E's prior author instruction not to initiate an institutional request is triggered by the live Array rule explicitly requiring appropriate institutional approval and an exemption rationale where applicable. This reopens only the narrow institutional applicability determination; it does not reopen the already adopted historical ethics narrative or ask the author to repeat prior answers. No approval or exemption is invented. The existing V42-C2-L1 request draft may be adapted for this specific publisher-policy trigger; no request was sent in this audit.

Detailed determination: `V43_09_ARRAY_HUMAN_DATA_POLICY_APPLICABILITY_DETERMINATION_2026-12-24.md`.
