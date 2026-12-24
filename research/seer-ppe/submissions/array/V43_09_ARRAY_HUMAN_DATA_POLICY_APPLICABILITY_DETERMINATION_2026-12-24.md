# V43-09 — Array human-data and image-consent applicability determination
Date: 2026-12-24
Target: Array (Elsevier)
Evidence base: current official Array Guide for Authors; V41-E, V41-F, V37, V40-A2/A3, V42-C2-L1 and V42-C2-L2; V43-08 manuscript and S2.
Status: **POLICY APPLICABILITY ASSESSED — SUBMISSION NO-GO PENDING COMPETENT DETERMINATION / SOURCE SCOPE**

## 1. Executive determination
The present work is a retrospective computational analysis of an existing image corpus, with no new recruitment, photography or worker intervention for this paper. That fact distinguishes the study from a prospective intervention, but it does not automatically place the research outside Array's human-data requirements.

Array's current Guide, section "Studies in humans", states that all studies involving humans, their data and/or biological materials must comply with relevant laws and be approved by appropriate institutional committees; informed consent is required for research with human participants and their data; consent for publication is required; identifiable participant images require explicit written consent; and appropriate safeguards are required for vulnerable populations. If approval is not required under national law or an ethics committee has granted exemption, the manuscript must explain why and confirm protective protocols. The Guide does not provide an explicit blanket exemption for retrospective computer-vision datasets.

**Conclusion:** This corpus contains images of people and data derived from their images. On the information available, it is not defensible to state that Array's human-data policy is inapplicable or that the study is exempt. A competent institutional ethics/research-governance determination is needed to establish whether the retrospective secondary analysis requires review, is exempt, or is otherwise outside the committee's remit. This conclusion is a conservative compliance interpretation of Array's published rule, not a legal opinion or an institutional decision.

## 2. Facts established in the project record
- Retrospective computational analysis of an existing Y-PPE image corpus.
- No new participants recruited, no new photographs captured and no intervention performed for this paper.
- Author reports that individuals agreed to photography at original capture and that relevant organizations permitted research use.
- Separate research-specific informed consent was not obtained.
- No formal ethics approval identifier or documented institutional waiver/exemption is present in the records reviewed; the author reports no formal application was made.
- 31 annotation instances labelled Child occur across 22 images. These labels are dataset classes, not verified ages, proof of 31 distinct children, or proof that all refer to human minors. Nevertheless, they create a reasonable possibility that images include minors and cannot be ignored in a vulnerable-population assessment.
- Guardian permissions were unavailable where applicable.
- The source study reports removal of geographic and personal metadata. This is not proof that every image is fully anonymous or that people cannot be recognized from image content/context.
- Raw photographs and source-identifying records are excluded from planned public release. This reduces public dissemination risk but does not retrospectively supply consent or institutional review for the underlying research processing.

## 3. Distinctions that must remain explicit
| Item | Existing record | Does it satisfy the other requirements? |
|---|---|---|
| Agreement to photography during field work | Author-reported | No. Does not establish research-specific consent or consent for journal publication. |
| Organizational permission for research use | Author-reported; exact instrument/scope not inspected | No. Does not establish each person's consent, guardian permission, institutional ethics approval, cloud-processing scope or publication permission. |
| Research-specific informed consent | Not obtained | Not satisfied on current record. |
| Guardian consent | Unavailable where applicable | Not satisfied for any actual minor for whom it is required. Child annotation alone does not prove actual minor status. |
| Ethics approval / exemption | No formal identifier or institutional determination | Not established. The author/project decision to close the manuscript narrative is not an institutional determination. |
| Consent for publication of identifiable images | No separate evidence located | Not established. Public release exclusion helps, but any identifiable image retained in article/supplements still requires the applicable consent. |

## 4. Implications for the manuscript and release
1. Retain the accurate disclosure adopted in V41-E. Do not state that the study received approval, waiver, exemption, research consent or guardian consent.
2. Do not use the word "anonymous" or "fully anonymized" for the corpus based only on metadata removal or distant/obscured faces.
3. Keep all raw photos, face crops, source URLs, source-identifying records and potentially identifying derivatives out of the article, S1/S2, GitHub public release and Zenodo.
4. Exclude Case C/PWP and all unresolved third-party source imagery and dependent visual outputs from public article files unless the relevant publication/derivative rights are cleared. This is already the V41-F control.
5. If any figure, crop or supplementary item shows a person or could reasonably permit recognition, do not include it without explicit publication consent or an institutional/journal-accepted lawful basis; blurring/eye bars alone are not sufficient under Elsevier's stated policy.
6. The fact that no raw photos are released does not, by itself, resolve whether the underlying use of human image data in research required institutional review or consent.

## 5. Prior author decision and trigger
V41-E records the author's decision not to send a new institutional request automatically, unless Array or the competent institution explicitly requires one. The current Array Guide expressly requires appropriate institutional committee approval for studies involving humans and their data, and requires an explanation and protective-protocol confirmation for cases claimed exempt. This is the specific journal-policy trigger contemplated in V41-E. It therefore reopens only the institutional applicability determination, not the already-closed historical questionnaire or ethics narrative. The existing draft request in V42-C2-L1 may be adapted for this limited purpose; no repeated author questionnaire is needed.

## 6. Required determination (not to be fabricated)
The competent institutional ethics committee/research-governance office must determine, based on the actual dataset and its original collection/use context, one of the following:
- approval required and obtained (with date/reference and scope);
- retrospective review/exemption granted by the competent body (with written decision, basis, and conditions); or
- the activity is formally determined not to constitute human-participant research / not to require committee review under the institution's applicable rules (with written institutional basis).

The determination must specifically consider images of people, possible minors, lack of separate research-specific consent, guardian-consent availability, image identifiability, secondary use, and publication of derived outputs. The author/project team cannot self-issue this determination.

## 7. Submission gate
**NO-GO for Array submission until the applicable institutional determination is received and the actual article/S1/S2 visual inventory is restricted to rights-cleared, non-identifying material or accompanied by the required publication permissions.**

This is not a finding of misconduct and not a conclusion that the paper is inherently unpublishable. It is a conclusion that the existing record is insufficient to claim compliance with the current Array human-data policy. The manuscript's disclosure wording is already transparent; wording alone cannot cure the missing determination.

## 8. Official sources
- Array Guide for Authors, section "Studies in humans", lines 349–367: https://www.sciencedirect.com/journal/array/publish/guide-for-authors
- Elsevier Research Ethics policy (human research, informed consent, vulnerable populations and identifiable/non-identifiable images): https://www.elsevier.com/about/policies-and-standards/research-ethics

## 9. Actions performed in this audit
Read-only review of repository records and the live official Array Guide. No institutional request was sent, no consent or approval was invented, no images were transferred, no experiments or model calls were run, and no scientific results or labels were changed.
