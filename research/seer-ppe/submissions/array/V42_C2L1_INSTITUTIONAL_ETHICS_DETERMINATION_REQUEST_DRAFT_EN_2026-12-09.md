# V42-C2-L1 — Request for institutional research-ethics determination
**Working draft for the corresponding author to verify, sign and submit. NOT SENT. Not an approval, exemption or waiver.**
**Institution:** Taiz University (institutional authority/committee name and contact must be confirmed by the author).
**Study:** *Cross-Resolution Consistency of Target-Matched Perturbation Sensitivity Maps for Personal Protective Equipment Detection.*

## 1. Purpose of this request
I request a written determination from the competent Taiz University authority as to whether the retrospective analysis described below requires institutional ethics review, qualifies for an exemption or waiver under applicable institutional rules, or requires additional safeguards or remediation. I also request a determination of whether the proposed further computational analysis using the same existing image corpus and remote hosted inference service may proceed, and under what conditions.

This request does not assume that prior analysis was exempt, does not ask the institution to backdate approval, and does not represent that approval, exemption or consent has already been obtained.

## 2. Study design and activities
The work is a retrospective computational study of an existing occupational-safety image corpus assembled before the present study. The author reports that some field photographs were personally captured during routine engineering work in Yemen, before the present research. The corpus also contains selected third-party/open-source images. The author reports that the organizations concerned permit use of the field images for research, analysis and development of safety solutions, and that external-image research-use licences were checked. Documentary evidence and exact scopes have not yet been independently reviewed by the research team for this submission.

The present research analyzes object-detector outputs and image perturbations. It does not recruit new participants, contact depicted persons, intervene in work activities, collect new clinical or employment records, or make worker-level employment, disciplinary or compliance decisions. The research does not infer that a particular PPE item belongs to a particular worker. The proposed further pilot would compare two already-existing object-detection models on a frozen set of existing Validation images and preserve model responses for research analysis. No training or model fine-tuning is proposed.

The source corpus contains 2,327 images and 16,520 annotations across 17 PPE/person-related classes. A research derivative and validation cohort were used in earlier analysis. The proposed pilot is limited to four original Validation images and eight preselected reference targets; the protected Test split is excluded. These counts describe the dataset and proposed computational scope, not the number of people or unique participants.

## 3. People depicted, consent and possible minors
The author reports that persons agreed to being photographed at the time of capture. Separate research-specific informed consent was not obtained. The author reports ownership of photographs personally captured and organizational permission for research/analysis; the underlying permission documents, their signatories and exact scope have not yet been independently inspected.

The existing annotation record includes 31 boxes labelled “Child” across 22 images. This label is an annotation category only: it does not establish 31 unique individuals, verified ages, identities, employment status or child labour. The author reports that guardian permissions, where applicable, are unavailable. No assumption is made that the photographed persons are adults or that the general photography agreement substitutes for legal-representative permission, assent or consent for publication.

Please determine:
- whether the retrospective image-based analysis constitutes research involving human participants or identifiable human data under institutional rules;
- whether an ethics review, exemption, waiver or other formal determination is required, and whether any retrospective-use conditions or remediation are available;
- what additional safeguards apply to images potentially depicting minors, including whether affected images must be excluded from analysis or public outputs;
- whether the absence of research-specific consent and unavailable guardian permissions require exclusion, restricted processing, consent waiver consideration, or another remedy;
- whether any additional privacy assessment, de-identification, access controls or data minimization is required.

## 4. Remote processing, privacy and retention
The planned computational workflow uses the authenticated Roboflow hosted inference service to process selected image inputs. This entails remote transmission to a third-party platform. The author reports that Roboflow's role is limited to providing the hosted platform/credits, not study design, data collection, interpretation or manuscript decisions. The precise contractual data-processing terms, server region, retention/deletion controls and any onward processing have not been independently verified in this dossier.

Please specify whether this remote processing is permissible for the described image data, what platform terms or data-processing assurances are required, whether images must be de-identified before upload, and what retention, deletion, access and security controls must be documented. No new image transmission or expanded inference will be initiated until the required institutional and rights conditions are determined and separately authorized.

## 5. Confidentiality and dissemination plan
The intended publication outputs are aggregate numerical results, data-derived perturbation maps and pseudonymized target aliases. The study does not intend to publish raw field photographs, identifiable worker images, names, faces, source URLs, precise site identifiers, consent forms or person-level records. Derived maps and metadata will nevertheless be reviewed for re-identification, reconstruction and site-disclosure risks before release. Original images and permissions will remain in restricted storage and will not be included in public GitHub or Zenodo deposits. Only material whose rights and release conditions are verified will be shared.

Please advise whether this dissemination plan is sufficient and whether additional restrictions apply to the article, supplementary material, code repository or numerical archive.

## 6. Documents available for confidential review
The researcher can provide, through an institution-approved secure channel and only as requested:
1. The study protocol and current manuscript.
2. A description of the existing image corpus and annotation categories.
3. Available evidence of permission to photograph and organization/project permission.
4. Source-by-source records of third-party image licences and attribution.
5. A data-flow diagram for remote Roboflow inference, with the proposed input/output fields and retention controls.
6. A privacy and release plan, including examples of pseudonymized derived maps.

Identifiable photographs, personal data and permission documents will not be sent through public repositories or unsecured email.

## 7. Requested written determination
Please provide:
- the formal classification of the existing and proposed work (review required, exempt, not human-participant research, or other category);
- the institutional rule or basis for that determination;
- any required review, waiver, consent, guardian/assent, exclusion, privacy or remote-processing conditions;
- whether any further analysis may proceed before those conditions are met;
- a dated determination reference or letter suitable for accurate reporting to the journal, if one can be issued.

**Corresponding author:** Ezzaldeen Al-Tayar (verify exact institutional author details before signing)  
**Affiliation:** Faculty of Engineering and Information Technology, Taiz University, Yemen (verify official institutional designation)  
**Date:** [insert actual submission date]  
**Signature:** [author to sign]

---
**Internal author checklist — do not submit until verified**
- [ ] Confirm actual committee/office name, addressee and submission route.
- [ ] Verify all dataset counts and the four-image/eight-target proposed pilot scope against the final frozen manifest.
- [ ] Attach the current protocol and a data-flow diagram.
- [ ] Privately collate permission/licence evidence; do not upload it to public GitHub.
- [ ] Confirm exact Roboflow data-processing terms and retention settings.
- [ ] Sign and submit through the institution's authorized channel.
- [ ] Preserve the institution's actual response verbatim; do not paraphrase an approval/exemption more broadly than it states.
