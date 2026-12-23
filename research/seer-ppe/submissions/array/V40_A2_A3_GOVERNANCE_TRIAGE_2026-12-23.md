# V40-A2 / V40-A3 — Governance triage and submission disposition
Date: 2026-12-23
Target journal: Array (Elsevier)
Pinned author-review snapshot: `review/2026-12-22-fb90e99f`
Base review commit: `c76fc5d16497806dc09d4e3832422b00166a906b`

## Executive disposition

**V40-A2 image rights: NOT CLOSED — submission blocker.**
**V40-A3 ethics/privacy: NOT CLOSED — institutional determination and safeguards remain outstanding.**
**Overall submission decision: NO-GO.**

This record closes the present *audit and decision*; it does not certify permissions, consent, ethics approval, waiver, exemption, or compliance that are not evidenced. No such evidence may be inferred or fabricated.

## Evidence inspected

1. The pinned Array manuscript's section “Ethics and image governance” states that the author reports personally captured field photographs during routine professional field monitoring; individuals agreed to photography at capture; relevant organizations permitted research use; separate research-specific informed consent was not obtained; no formal ethics approval identifier or documented institutional waiver/exemption is available; and guardian permissions were unavailable where applicable. It also records 31 annotations labelled `Child` across 22 images, without establishing the number or verified ages of distinct individuals.
2. The same manuscript says raw photographs and potentially identifying source material are not intended for public release and that publication figures/shared outputs are restricted to non-identifying, rights-cleared derived material. This is a proposed/declared release restriction, not proof that all current figures or source records have passed a rights/privacy review.
3. The Case C provenance record identifies a public PWP article matching the photograph, a site-level copyright notice, no photo-specific reuse permission found, and no evidence in the article of consent. The researcher directly self-attests to taking Case C, but the record explicitly says the scope of rights, project/employer arrangements, and privacy remain to be verified. The Roboflow Universe CC BY 4.0 label is not treated as proof of an image-specific licence chain.
4. The current V39 review report itself lists source-image permissions and privacy/ethics determination as unresolved. The V39 QA package does not establish these governance facts.

## V40-A2 — Image rights and publication permissions

### Findings
- Researcher self-attestation of taking Case C is recorded, but it does not independently establish ownership of every image, employer/project rights, permissions for publication, or third-party material rights.
- The corpus documentation identifies selected open-source imagery. The author’s ownership statement for primary Y-PPE contributions cannot clear third-party photographs.
- Case C remains a documented unresolved rights example. Its public appearance on PWP and a CC BY 4.0 label on the Roboflow project do not establish the complete rights chain for that photograph.
- No complete per-image rights manifest for the 24-image perturbation cohort and all manuscript/supplementary figures was found in the inspected V39 package.

### Immediate publication restriction
Until a per-image rights review is complete:
1. Do not publish or upload original photographs, identifiable crops, or source-identifying records to the manuscript package, supplementary files, Zenodo, GitHub public assets, or other public repositories.
2. Retain only derived figures that have been checked to be non-identifying and whose underlying use is authorized; otherwise remove or replace the affected figure and regenerate the package.
3. Exclude any image with unresolved third-party rights from public redistribution and, if its permission for research use itself is not established, from the publishable analysis pending resolution.
4. Do not represent the Roboflow project licence as clearing all underlying photographs.

### Evidence required to close
A per-image manifest covering every image used in the 24-target extension and every image-derived figure, identifying author-original, employer/project-controlled, third-party, or uncertain source; the applicable capture/employment/project agreement or rights-holder permission; permitted research and publication uses; attribution requirements; and the disposition (retain, redact, replace, or exclude). For Case C, preserve the researcher’s capture attestation and obtain/inspect any applicable project/employer agreement or other evidence defining reuse authority.

## V40-A3 — Ethics, consent, and privacy

### Findings
- The current manuscript does not claim formal ethics approval or a documented waiver/exemption. This is the correct non-invented disclosure given the evidence inspected.
- Research-specific informed consent was not obtained. The author reports agreement to photography at capture and organizational permission, but no documentary evidence of these statements was located in the V39 package.
- The 31 `Child` annotations across 22 images are annotation counts, not verified counts or ages of individuals. Guardian permissions were not available where applicable.
- Non-publication of raw images is a useful risk-reduction measure, but it does not by itself determine whether retrospective research use required institutional review, consent, waiver, or another safeguard.

### Immediate publication restriction
1. Do not describe the work as ethics-approved, exempt, or outside institutional review unless the competent institutional body confirms that status in writing.
2. Do not infer ages or number of children from annotation counts. Do not publish identifiable images/crops or source-identifying records.
3. Keep the current transparent disclosure that no formal approval identifier or documented waiver/exemption is available; do not replace it with a fabricated approval statement.
4. Seek a written determination from the competent Taiz University research ethics authority (or other competent institutional body) on whether this retrospective analysis requires review and, if applicable, whether a waiver/exception can be considered. The institution—not the author or this audit—must make that determination.
5. Where individuals may be minors, obtain and document the institution’s direction on guardian permission/consent or exclusion/redaction. Do not presume that consent to routine photography equals consent to research publication or public data release.

### Evidence required to close
A dated institutional letter/email or formal decision identifying the competent body, project/manuscript scope, retrospective use of existing photographs, whether review was required, and the approval/waiver/exemption determination and any conditions. Also retain available evidence of original photography/organizational permission, the institutional decision on minors/guardian permission, and a documented privacy/redaction review of all publication figures and released derived files.

## Author action boundary

The audit cannot send an institutional application, certify that consent was obtained, sign on behalf of participants/guardians or the university, or create missing permissions. These require genuine records and, where applicable, action by the author, rights holder, institution, or participants/guardians.

## Final gate

V40-A2 and V40-A3 are **not closed**. The mitigations above define a safe interim scope but do not remove the submission blocker. Keep Array submission at **NO-GO** until the required rights evidence, institutional ethics determination, and final figure/privacy audit are documented. No experiments, model calls, image-label changes, or changes to the protected Test set were made in this triage.


## Correction after searching the earlier project record — 2026-12-23

The earlier audit must not be read as saying that the author had supplied no explanation. A targeted search of the prior project record and the pinned manuscript located the following existing author statements, which must be carried into the governance assessment:

1. **Dataset acquisition and purpose:** the author stated that the Y-PPE corpus was assembled across multiple projects and work locations in Yemen associated with civil-society organizations, for analytical research aimed at developing solutions. The author also stated that image review/selection and dataset preparation were completed during the original collection/database-preparation phase, and that repeating a full-corpus review or assigning a project/site ID to every image is not required for this image-level study. This is recorded in `evidence/AUTHOR_DATASET_LEVEL_ACQUISITION_AND_PRIOR_CURATION_2026-11-22.md`.
2. **Researcher as photographer for Case C:** in the earlier conversation, while discussing image C, the author directly stated that he worked on these projects as a field engineer and personally collected and photographed the image during field work. The Case C provenance JSON already records this self-attestation. It is not accurate to imply that the author has not identified himself as the photographer of Case C. The attestation is specific to Case C in the recorded context; it must not be generalized automatically to every image.
3. **Photography agreement and organizational permission:** the pinned Array manuscript's Ethics and image governance paragraph already records the author's report that individuals agreed to photography at capture and the relevant organizations permitted research use. It also transparently states that separate research-specific informed consent was not obtained. The earlier audit should therefore distinguish an author-reported account already disclosed in the manuscript from independently archived documentary evidence; it must not say that no account was supplied.
4. **Purpose and non-punitive framing:** the manuscript records the study as retrospective computational analysis of an existing corpus, with no new recruitment, new photography, or intervention for the present study, and describes the intended system as proactive safety-management/decision support rather than punitive surveillance.
5. **Children/minors:** the manuscript records 31 annotations labelled `Child` across 22 images, explicitly cautions that these are not verified counts or ages of distinct people, and says guardian permissions were not available where applicable. This is a material disclosure already present and must not be omitted or converted into an assertion that all such images depict verified minors.

### Revised assessment

- **V40-A2:** author acquisition and Case C photographer attestations, plus the manuscript's report of organizational permission, are existing evidence and must be credited. They reduce the uncertainty about the history of collection. They do not, by themselves, resolve all image-specific rights, the scope of employer/project authority, third-party photographs, or permissions for public redistribution. The correct status is **partially evidenced; scope/third-party/publication rights verification remains open**, not “no explanation supplied.”
- **V40-A3:** the author's account of agreement to photography and organizational permission is already disclosed. The correct status is **author-reported capture agreement and organizational permission; no separate research consent; no formal institutional approval/waiver/exemption document located in the reviewed record; guardian permissions unavailable where applicable**. The remaining institutional question is whether the competent institution requires review or can issue a retrospective determination/waiver, and what safeguards apply to potentially minor subjects. This audit cannot decide that institutional question.
- The statement that documentary evidence for the author's reported capture agreement/organizational permission was not located remains a statement about the absence of separate supporting documents in the reviewed package, **not** an absence of the author's prior explanation. Update the submission assessment accordingly.
- The prior statement that V40-A2/A3 cannot be closed merely by inference remains valid; however, the reasons and evidence classification above supersede any broader implication that the author had never explained acquisition, capture, permission or study purpose.

No image was reopened, no model or experiment was run, and no original data were changed during this correction.


## Superseding decision based on the author's prior V37 closure conversations

**This section supersedes the earlier interim disposition above wherever it labels V37 editorial/governance handling as still awaiting another round of author explanations or documents.** The author has now supplied the prior decision record showing that V37 was deliberately closed at the manuscript-scope and disclosure level before V38 bibliographic finalization.

### Binding project decisions recovered from the supplied conversation record

1. V37 was reset from repeated document requests to a bounded, defensible data-use and disclosure strategy.
2. The manuscript distinguishes (i) dataset provenance, (ii) research use, and (iii) publication/redistribution rights.
3. Author-captured images are described by provenance and the author's role at collection, without asserting blanket ownership.
4. Images from projects/organizations are not represented as having written permissions where such documents are not available.
5. External images are handled by reference to the source licence where ascertainable; unresolved external-source material is not redistributed and is subject to exclusion where necessary.
6. The previously published Y-PPE dataset/version is cited as the source dataset. Original images and source-identifying Roboflow records are not redistributed in the submission supplements.
7. Roboflow use is described according to the author's account of the project/data and the licence basis he relied upon; the manuscript must not make additional contractual guarantees about Roboflow processing or sublicensing that were not verified.
8. Child-labelled annotations are not converted into verified ages or counts of distinct children.
9. The study is described as retrospective analysis of an existing dataset. No ethics approval, waiver or exemption is invented.
10. The later explicit decision was to close repetitive editorial handling of V37 and proceed to V38 bibliographic finalization, preserving the distinction that public availability is not itself proof of a photo-specific reuse licence.

### Corrected V40 status

- **V40-A2 — CLOSED for the agreed manuscript/disclosure and release-scope treatment under V37.** The approved treatment is provenance-based description, citation of the published dataset, no blanket ownership assertion, no redistribution of original images/source identifiers, source-licence attribution where ascertainable, and exclusion/non-use of unresolved external-source images where necessary. This status is not a legal certification that every third-party photograph has an independently verified licence, and it does not authorize raw-image redistribution.
- **V40-A3 — CLOSED for the agreed manuscript disclosure treatment under V37.** The approved treatment is an accurate retrospective-study description, no invented approval/waiver/exemption, no inference of age/person counts from Child labels, and no release of identifiable raw images/source records. This status does not mean an institutional approval or exemption document exists; the manuscript must not claim one.
- **Roboflow contractual terms:** do not reopen a generic request to the author. State only the actual platform use and the author's declared basis; do not assert an unverified right for Roboflow to sublicense or use content beyond the applicable terms.
- **External-source image handling:** do not ask the author to repeat the previous explanation. Apply the established rule to the actual image set: only include external images where the relevant source-use basis is ascertainable; otherwise exclude the affected image and any dependent public figure/output. Do not require a new full-corpus re-review or per-image site identification, which the author explicitly rejected and which is not a variable in this image-level study.

### Final workflow instruction

V37 is **CLOSED** for the agreed author-provided governance/disclosure strategy. Do not reopen V37 or ask the author again for explanations already recorded. Continue the Array workflow from V39/V40 using this closure decision. Any later image-specific issue discovered in the actual submission files must be handled narrowly against the affected asset, not by reopening the entire dataset-governance discussion. Preserve the overall submission gate for unrelated remaining checks (author declarations, current Array portal requirements, Zenodo v2, final compiled PDF); do not cite V37 as a blanket reason for NO-GO.

This correction records the author's prior decisions. It does not retroactively create third-party licences, institutional approvals, participant/guardian consent records, or contractual terms.


## V40-A1 — Final manuscript and Array-guide audit (2026-12-23)

### Pinned source inspected
- Manuscript: `review/2026-12-22-fb90e99f/04_Build/main.md`
- Manuscript source blob before this pass: `ccc58b2e4575d220941f04223e31d6a605305c46`
- Abstract: 238 whitespace-delimited words; within Array's 250-word maximum.
- Keywords: six entries; within the 1–7 range.
- Article length/type: 20-page regular research article, not a technical note (technical notes are capped at 10 standard-format pages).
- Single author and corresponding author are identified; ORCID and email are present.
- Six editable tables and seven editable display equations are recorded in V39 QA.
- Figure 4's caption already discloses that the conceptual vector schematic was prepared with ChatGPT (GPT-6.2) assistance.
- Methods paragraph records ChatGPT assistance for code/plot-script drafting, identifies Python/NumPy/SciPy/Pillow/Matplotlib as the reproducibility stack, and states that executable scripts and archived values—not chatbot output—define numerical reproduction.

### Objective correction applied
The title page previously gave only city/country after the institutional affiliation. Array requires the full institutional postal address. The official Faculty of Engineering and Information Technology material hosted on Taiz University's domain identifies P.O. Box 6169. The title-page affiliation was therefore updated to:
`Faculty of Engineering and Information Technology, Taiz University, P.O. Box 6169, Taiz, Republic of Yemen`.
This is a bibliographic/contact-format correction only; it does not change author identity, affiliation, data or scientific content.

### Array-specific submission assets
A separate editable highlights text file was prepared with four bullets. Each bullet is within the journal's 85-character maximum:
- Cross-grid rank agreement was quantified for 48 target detections. (66 characters)
- 45 of 48 targets yielded estimable cross-resolution coefficients. (65 characters)
- Mean Spearman correlation was 0.649 across estimable target pairs. (66 characters)
- Changing gray fill to blur reduced mean paired rank agreement by 0.213. (71 characters)
File: `research/seer-ppe/submissions/array/ARRAY_HIGHLIGHTS_V40_2026-12-23.txt`.
Highlights are encouraged, not mandatory. A graphical abstract is also encouraged but is not yet prepared as a separate submission asset.

### Items that remain author-dependent or portal-dependent
1. **AI-use declaration:** current wording states that the author reviewed only part, not all, of the AI-assisted material. Array requires disclosure and author review/verification of AI outputs. Do not replace this statement with a claim of comprehensive review until the author has actually reviewed all AI-assisted text, code, figures and cited sources included in the submission. Once that review is completed, update the declaration to confirm review/editing and full author responsibility. The Methods disclosure and Figure 4 caption are already present; preserve them.
2. **Competing-interests form:** Array requires completion of its declarations tool and upload of the generated Word declaration. The manuscript paragraph alone does not prove that the separate form exists.
3. **Corresponding-author postal details:** P.O. Box 6169 is supported by the Faculty's official hosted material. Verify that this is the correct current correspondence address for the author before portal submission; do not invent a street address.
4. **Human-data policy gate:** Array's current Guide for Authors states that studies involving humans or their data require appropriate institutional approval and informed consent, with an exemption explanation where applicable; identifiable images require explicit written consent, and additional safeguards may apply to vulnerable populations. The manuscript's V37-approved disclosure strategy remains preserved, but the journal's policy applicability cannot be waived by an internal project decision. This must be treated as a journal-compliance determination, not as reopening the V37 discussion. Do not claim approval, exemption, or consent that is not evidenced.
5. **Separate submission assets:** verify final standalone figure files and both supplements are in the package, with captions, citations, legibility and resolution checked. V39 QA verifies 14 artwork hashes and document integrity, but does not by itself prove portal-ready file mapping or resolution compliance for each figure.
6. **Portal-only declarations:** verify exclusive submission, publication approval, author list/order, corresponding author, funding, conflicts, data availability, and any required declarations in the live Array submission system. These cannot be completed or attested by repository editing.

### Current decision
V40-A1 objective manuscript checks are **partially complete**. Abstract length, keyword count, title-page postal-address formatting and highlights draft are addressed. The author AI-output review, separate conflict-of-interest form, human-data policy applicability, final asset inventory and live portal declarations remain open. Do not describe the manuscript as submission-ready until these are resolved. No new experiments, model calls, image edits, or changes to numerical results were made.
