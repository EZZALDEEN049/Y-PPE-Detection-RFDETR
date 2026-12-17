# Stage 14 — Ethics, image governance, and source-rights reassessment
Date: 17 December 2026
Manuscript: RINENG-D-26-23702
Branch: revision/stage14
Decision type: documentary reassessment; no manuscript/source-image changes

## 1. Sources actually reopened
1. Master's thesis final PDF, Drive file ID 19s8WpkdWIJ2MiOXhNGx6c6ZeJ0sE-6zC, title "عزالدين الطيارFinal version.pdf - نسخة.pdf", modified 18 August 2026.
   - Section 3.2.2, "Data Sources and Collection Strategy", states that the initial raw image corpus was acquired through formal coordination with SFD and partner CSOs; images were routine field documentation captured by smartphones/digital cameras operated by site engineers and safety supervisors during daily operations. It also states that supplementary rare/contextual images came from vetted open-access repositories, primarily Roboflow Universe.
   - Section 3.10, "Ethical Considerations", states that acquisition occurred in the researcher's professional capacity as an occupational safety officer; images were a secondary use of routine field monitoring images; wide-angle/distant framing and PPE reduced individual biometric identifiability; geographic and personal metadata were stripped before analysis; and the AI application was framed as proactive safety management rather than punitive surveillance, aligned with Taiz University responsible-research guidelines.
   - Thesis text does not state a formal ethics approval number, committee determination, or provide a copy of an approval/exemption letter in the inspected text.
2. Research proposal PDF, Drive file ID 1TS5E5koD9bVN2LEKbv8DI3358JAwQ-9i, title "Research proposal".
   - Its Ethical Considerations section says consent from relevant authorities would be obtained, privacy protected by anonymizing/blurring faces when necessary, and Taiz University ethical research standards followed. This is a prospective protocol commitment, not proof by itself that a specific permission/consent was issued.
3. Stage 12 source-import document, Drive file ID 1jDmRu9SsQEN0BhWI1QtK2bRkAbFPHLN5L5f9r-Iq0-g.
   - The source-imported submission checklist records that the Roboflow public project page displays CC BY 4.0, but the available documentation did not contain a separate institutional approval identifier for public redistribution of primary field images. It explicitly cautions against treating the platform license badge as proof of third-party rights.
4. Stage 14 submission QA document, Drive file ID 1A_r8oEbTAkxuL6jh7-yp8BH-4waXJiMO-ZZZ3UpHJqQ.
   - Its Gate 3 asks for documentary basis for primary field-image use, ethics review/exemption determination, identifiability/privacy check, and dataset-specific licensing/attribution review. It classifies the documentary gate as open pending verification.
5. Separate SEER-PPE Case C rights record in GitHub was inspected only as a cautionary, project-specific record. It concerns a particular photo published by PWP and a researcher first-person statement that he captured that one image. It does not establish rights for all Y-PPE images and must not be generalized to the RINENG dataset.

## 2. Evidence classification (do not collapse categories)
A. Research ethics safeguards and purpose limitation — SUBSTANTIVELY DOCUMENTED.
   - Supported by Master's thesis §§1.7.2, 3.10 and the stated research workflow.
   - The system is described as decision support / proactive safety management, not autonomous punitive surveillance.
   - This closes the manuscript-description consistency check, but it is not a formal committee approval.

B. Secondary use / professional field-collection context — DOCUMENTED BY THESIS ACCOUNT.
   - Thesis §3.2.2 and §3.10 describe routine operational images, the researcher's professional safety-officer role, and formal coordination with SFD and partner CSOs.
   - This is an authorial account in an approved thesis, not an independently inspected SFD permission letter. Do not relabel "formal coordination" as written consent, copyright assignment, or unrestricted public redistribution authorization.

C. Privacy and de-identification — DOCUMENTED AS A THESIS-REPORTED PROCEDURE; IMAGE-LEVEL AUDIT NOT ESTABLISHED BY THIS RECORD.
   - Thesis §3.10 reports wide-angle/distant framing and removal of geographic/personal metadata.
   - Do not claim that every face is irreversibly anonymized or that all images are non-identifiable without a documented image-level review. EXIF/GPS stripping should be verified on the exact publication/release derivative if raw images are to be distributed.

D. Formal ethics committee approval or exemption — NOT ESTABLISHED.
   - No approval ID or formal committee determination was found in the reopened thesis/proposal/source-import/QA texts.
   - Do not invent retrospective approval or assert exemption. If Taiz University has a policy that this secondary use did not require review, the strongest closure is a written institutional determination, not an author inference.

E. Dataset and image rights — PARTIALLY DOCUMENTED; SCOPE-SPECIFIC RIGHTS CHAIN NOT FULLY ESTABLISHED.
   - Roboflow Universe displays CC BY 4.0 for the public Y-PPE project. Record this precisely as the platform-declared project license.
   - This metadata alone does not establish that every included field image was licensed by its copyright owner, nor that public redistribution, journal reproduction, and ML training are all authorized.
   - Thesis §3.2.2 describes formal coordination and supplementary open-access sources, but the reviewed thesis text does not provide per-image provenance/attribution or underlying permission instruments.
   - Construction-PPE is a separate source with its own AGPL-3.0 dataset terms; do not conflate dataset/code licensing with image copyright or personal-data rights.

## 3. Correct closure decision
Close the following sub-gates now, as evidence-backed manuscript governance:
- accurate description of routine field-image context and professional collection role;
- documented privacy safeguards as reported in the thesis;
- documented non-punitive, human-supervised purpose limitation;
- alignment of the manuscript ethics narrative with the Master's thesis.

Do NOT close as fully evidenced:
- formal ethics approval/exemption;
- independently verified institutional permission for all primary field images;
- image-specific copyright/redistribution rights for all primary and supplementary images;
- universal non-identifiability of all people in every image.

The overall legal/ethics evidence gate therefore remains CONDITIONAL, not because the project has no ethical basis, but because four different legal/institutional propositions cannot be inferred from a thesis narrative or a public license badge.

## 4. Proportionate route to submission-grade closure
1. Preserve the thesis as the primary contemporaneous record. Cite the exact thesis sections in the internal evidence dossier; do not imply it is a committee approval certificate.
2. Request a short written determination from Taiz University postgraduate/research authority addressing whether secondary analysis of routine, previously captured, de-identified occupational-safety images required formal ethics review at the time of the study, and whether the University's responsible-research guidance was considered sufficient. Request an approval/exemption/determination only if institutionally appropriate; do not backdate.
3. Retrieve any existing SFD/partner coordination email, assignment, data-transfer note, or project correspondence. If none exists, record the thesis's formal-coordination account as author-reported and seek a narrowly scoped confirmation from the relevant organization. Do not claim that the absence of a located letter proves permission never existed.
4. Build a source inventory distinguishing: (i) author-captured routine field images; (ii) images captured by other project personnel; (iii) supplementary open-access images; (iv) Construction-PPE images. Record source ID, creator/rights holder if known, original URL/source, license/permission, permitted use (analysis, training, thesis display, journal figure, public redistribution), attribution, and restriction status. Unknown remains unknown.
5. For any journal figure, include only images with a defensible publication basis. If a particular image's rights or identifiability cannot be resolved, replace/remove that illustrative image or use a rights-cleared alternative. This does not retrospectively change the historical training cohort; disclose restrictions accurately.
6. For data availability, provide code, protocols, manifests, and aggregate outputs where possible; do not republish raw images merely because the Roboflow project page displays CC BY 4.0. State that source-image access is subject to originating-source terms.
7. Confirm image-level privacy on the exact figure/release derivatives: face/identity recognizability, visible names/badges/plates, EXIF/GPS, and any sensitive location cues. Keep any required restricted original evidence out of public GitHub.

## 5. Recommended manuscript declaration (subject to author confirmation)
"The Y-PPE dataset was developed from routine occupational-safety field documentation collected in Yemeni development-project environments. The Master's thesis records that the primary images were acquired in the researcher's professional safety-monitoring context through formal coordination with the Social Fund for Development and partner civil-society organizations, and that a limited number of supplementary images were obtained from open-access repositories. The thesis further records that geographic and personal metadata were removed before analysis, that the images were used for research as a secondary application of routine monitoring records, and that the system was intended to support human-led, preventive safety management rather than punitive worker surveillance. These procedures were reported as aligned with Taiz University guidance for responsible research. The available thesis and project records do not state a formal ethics-committee approval identifier; no approval number or exemption is therefore claimed. The public Y-PPE project page displays a CC BY 4.0 license, which is reported as platform-declared metadata and is not treated here as independent proof of image-specific copyright ownership or unrestricted redistribution rights. Source images remain subject to the terms and permissions applicable to their respective origins."

Do not use the recommended wording until the author confirms that the description of supplementary images, metadata stripping, and coordination accurately reflects the final V12 image set and that the university/project context has not changed.

## 6. Status
- Thesis-based ethical safeguards and purpose limitation: CLOSED for manuscript-description consistency.
- Thesis-based account of field acquisition/coordination: CLOSED as a source-reported account; not a substitute for permission instrument.
- Privacy procedure description: CLOSED as thesis-reported; exact release-derivative audit remains to be evidenced.
- Formal ethics approval/exemption: OPEN pending institutional determination or confirmation of applicable policy.
- Primary image permission/rights chain: OPEN/CONDITIONAL pending source inventory and any existing permissions.
- Supplementary open-access attribution/terms: OPEN pending image-level inventory.
- Public redistribution of raw Y-PPE images: NOT CLAIMED.
- No changes made to V12, V08, image files, dataset, annotations, or licenses.


## 7. Author decision — overall gate remains OPEN (17 December 2026)

The researcher explicitly states that, in their assessment, the image-rights and research-ethics gate has **not been closed**. This decision supersedes any wording in Section 3 that could be read as closing sub-gates for submission approval.

**Controlling status: OPEN — NOT APPROVED FOR FINAL CLOSURE.**

The thesis is retained as supporting documentary evidence of the researcher's reported procedures and ethical rationale. It is not accepted as a substitute for the remaining documentary and verification requirements. In particular, none of the following is to be marked complete for final submission clearance solely on the basis of the thesis narrative:
- formal institutional ethics approval, exemption, or written determination;
- documented authority/partner permission and scope of use for the primary field images;
- image-level rights and attribution chain for primary and supplementary images;
- confirmation of privacy/de-identification on the exact image derivatives intended for publication or release;
- confirmation that the public dataset license covers the relevant underlying images and intended forms of redistribution.

The previously listed safeguards (routine field documentation, metadata removal, non-punitive purpose, and university-guideline alignment) remain **supporting evidence only**. They may be described accurately in the manuscript, but they do not close this gate.

No final ethics/rights declaration is authorized for submission until the researcher reviews the evidence inventory and explicitly approves the closure decision. No retrospective approval, consent, permission, ownership, or license scope may be inferred.

**Operational instruction:** preserve all prior completed technical work; do not repeat it. Continue by recovering the historical documents and correspondence already supplied or reviewed in the project (including the Master's thesis supporting files, institutional/partner communications, permissions, and any ethics determinations). Search for existing evidence before requesting new documents. Keep each requirement OPEN until the corresponding primary evidence is located, checked for scope and date, and linked in the project evidence register.

This amendment records the researcher's decision and controls over any earlier provisional classifications in this file.

## 8. Superseding author scope decision — 17 December 2026
The corresponding author has clarified that the Social Fund / project-coordination matter was handled previously and must not be reopened during this peer-review revision. The original ethics/image-governance declaration from the submitted manuscript is to be carried forward unchanged. No new SFD contact, permission request, ethics application, or new documentary investigation is authorized or required for this revision.

Accordingly, Section 7's provisional operational instruction to recover further historic evidence or initiate new institutional follow-up is superseded for the current revision. The author-approved scope decision is recorded in `STAGE14_AUTHOR_SCOPE_DECISION_ETHICS_2026-12-17.md` and controls this workflow.

**Current revision disposition:** prior SFD/project-coordination matter CLOSED BY PRIOR PROJECT DECISION; carry-forward of the original ethics/image-governance declaration CLOSED; do not create new ethics or rights claims; do not reopen this topic unless the author explicitly directs otherwise. This is a scope/carry-forward decision and does not invent an approval number or retrospectively certify a new legal instrument.