# V37-A — GitHub Evidence Search Results: Rights, Roboflow Processing, Case C and Ethics
**Date:** 2026-12-22  
**Manuscript:** *Cross-Resolution Consistency of Target-Matched Perturbation Sensitivity Maps for Personal Protective Equipment Detection*  
**Target journal:** Array (Elsevier)  
**Repository searched:** EZZALDEEN049/Y-PPE-Detection-RFDETR  
**Search scope:** repository tree at main and the current research branch, targeted GitHub code searches, and direct inspection of the source-rights records.  
**Disposition:** additional relevant records FOUND; no documentary instrument sufficient to close all three gates was found in the inspected GitHub records.

## 1. Search conclusion at a glance
| Evidence gate | New/relevant GitHub evidence found | Does it close the gate? |
|---|---|---|
| Source rights for derived outputs | Y-PPE author attestations and CC BY 4.0 project badge; Case C first-person capture attestation; PWP publication match; rights register and scope checklist | **No.** Rights to research use, journal publication of derivatives, employer/project ownership and privacy are not established by the badge or attestation alone |
| Roboflow processing / retention | No account-specific DPA, data-processing terms, retention/deletion record, training-use setting or subprocessor evidence located in searched repository paths/queries | **No.** No applicable contractual evidence found |
| Case C / PWP chain | Detailed provenance record, exact PWP article and photo match, researcher's self-reported capture of Case C, contact draft and rights JSON | **Partly clarified, not cleared.** Capture attribution is recorded; employment/project assignment and reuse/publication scope remain undetermined |
| Institutional ethics | Prior-study adoption decision and bilingual institutional request drafts; routing check; author attestation that no application had been made | **Narrative closed only.** No institutional response, approval, exemption or waiver found |
| Child/privacy | Record of 31 Child annotation instances across 22 images; cautious interpretation; public-release restrictions | **Disclosure wording/release controls closed.** Person-level age, identifiability and guardian-consent basis not established |

## 2. Source-rights records located

### 2.1 Existing general source-rights register
File: `research/seer-ppe/submissions/array/V42_C2L2_SOURCE_RIGHTS_EVIDENCE_REGISTER_2026-12-09.md`

It records the author's prior statements:
- personally captured field photographs and reported ownership;
- people agreed to photography at capture;
- organizations reportedly permitted research, analysis and development of safety solutions;
- separate research-specific informed consent was not obtained;
- guardian permissions were unavailable where applicable;
- author reports that external-image research-use licences had previously been checked.

Crucial limitation in the same register: actual source-specific licence copies, exact versions/terms, rights-holder identity, cloud-processing scope, derivative-map publication scope and raw-image redistribution scope were not independently inspected. The register is explicitly a private evidence checklist, not a clearance certificate.

### 2.2 Prior-study ethics adoption
File: `research/seer-ppe/submissions/array/V42_C2L1_PRIOR_STUDY_ETHICS_ADOPTION_2026-12-09.md`

This records the author's explicit decision to adopt the prior Y-PPE ethics and image-governance approach for the retrospective computational paper. It says no new participants, photographs or intervention; reports photography agreement and organizational permission; records no separate research-specific informed consent; and explicitly does not claim formal approval, waiver or exemption. It records 31 `Child` annotation instances across 22 images and says these are not unique-person or verified-age counts.

### 2.3 Author attestation update
File: `research/seer-ppe/submissions/array/V42_ETHICS_AUTHOR_ATTESTATION_UPDATE_2026-12-09.md`

The author answered affirmatively that third-party research-use licences had previously been checked. The record explicitly says exact source-specific licence documents and the scopes for identifiable publication, redistribution and remote processing were not independently verified. This is evidence of an author statement, not an independently inspected licence.

## 3. Case C / PWP rights chain — important additional evidence found

Files:
- `research/seer-ppe/CASE_C_EXTERNAL_SOURCE_PROVENANCE_AND_RIGHTS_V01.md`
- `research/seer-ppe/CASE_C_EXTERNAL_SOURCE_PROVENANCE_AND_RIGHTS_V01.json`
- `research/seer-ppe/CASE_C_RIGHTS_CONTACT_AND_POLICY_CLEARANCE_V01.md`
- `research/seer-ppe/CASE_C_RIGHTS_CONTACT_AND_POLICY_CLEARANCE_V01.json`

These records establish:
1. Case C visually matches a photograph published in PWP's article **“Kathiah Gets a Chance”**; the repository records the public article and image URL.
2. The public Roboflow Universe project displays **CC BY 4.0**, but the record explicitly says this badge is not image-specific rights clearance.
3. The PWP article contains a general copyright footer; no photo-specific licence or explicit reuse permission was found in the inspected article.
4. **Important author statement:** the researcher directly stated that he personally took and collected Case C during field-engineering work. The JSON records this as a first-person researcher attestation, with the limited scope of Case C only.
5. The same JSON expressly leaves employment relationship, assignment of copyright under any employer/project contract, thesis display rights, public dataset redistribution rights and workers' privacy basis undetermined.
6. PWP contact and the rights request were found/prepared, but the status is `CONTACT_FOUND_NOT_SENT` / `PREPARED_NOT_SENT`. No permission reply exists in the record.

**Decision:** Case C's photographer attribution is clarified by the researcher's own statement, but this does not settle whether project/employer terms allocate rights, whether workers may be shown, or whether the photograph and its derivatives may be published. Do not ask again who took Case C. If a rights clarification is required, inspect the original file and applicable work/project agreement first; contact PWP only for matters within its authority.

The PWP record concerns three photographs in one article. The direct capture attestation is explicitly limited to Case C; do not extend it to photos 01/02 without evidence.

## 4. Roboflow processing / retention search
Targeted GitHub searches were run for:
- Roboflow terms, privacy policy, uploaded-image retention;
- data processing agreement (DPA);
- deletion/retention;
- subprocessors;
- training-use settings and cloud processing.

The recursive repository tree was also searched for paths naming Roboflow terms, privacy, DPA, data processing or retention. The inspected tree exposed dataset download scripts and workflow/connector plans, but no account-specific contract, DPA, retention schedule, deletion confirmation, subprocessor list, processing-region record or training-use setting.

Relevant file:
- `research/seer-ppe/submissions/array/V42_C2L3_NATIVE_CONNECTOR_HOST_BRIDGE_PLAN_2026-12-09.md` is an execution/technical plan, not proof of contractual permission or retention terms.

**Decision:** no Roboflow processing/retention evidence was found in the searched GitHub records. This is a bounded search result, not proof that no such terms or account records exist outside GitHub. Gate remains OPEN.

## 5. Institutional ethics evidence search
Located:
- `V42_C2L1_REQUEST_ETHIQUE_INSTITUTIONAL_DRAFT_AR_2026-12-09.md`
- `V42_C2L1_INSTITUTIONAL_ETHICS_DETERMINATION_REQUEST_DRAFT_EN_2026-12-09.md`
- `V42_C2L_TAIZ_UNIVERSITY_ETHICS_ROUTING_CHECK_2026-12-09.md`
- `V42_C2L1_PRIOR_STUDY_ETHICS_ADOPTION_2026-12-09.md`
- `V42_ETHICS_AUTHOR_ATTESTATION_UPDATE_2026-12-09.md`

The requests are drafts; the records do not show that they were sent or answered. The author attestation states that no ethics application had been made. No approval identifier, formal exemption, waiver or written institutional determination was located in the inspected GitHub files.

**Decision:** prior-study manuscript ethics narrative remains adopted/closed as wording, but institutional determination is not evidenced. Do not represent the draft as an application or as an approval.

## 6. Practical closure strategy without redoing completed work
1. Keep the previously approved ethics disclosure and exact Child-label wording. Do not re-ask the author the already answered questions.
2. For sources whose licence is documented, preserve exact licence title/version and attribution in a restricted source ledger. A public project-level CC BY 4.0 badge must not be used as a blanket licence for every underlying image.
3. For Case C, preserve the first-person capture attestation; privately inspect the original image file and any employment/project agreement or authorization that governs publication. Do not extend the attestation to the other PWP images.
4. Exclude Case C and any output materially dependent on it from public release unless rights/privacy are cleared or the affected image/output is removed from the paper's analysis and claims through a documented sensitivity/consistency check. Do not change scientific data silently.
5. Retrieve the Roboflow account's applicable terms/DPA and account-level data controls from the account/contract records for the relevant processing period; GitHub contains no substitute evidence in the search scope.
6. Preserve the no-raw-photograph release restriction. Review final rendered figures and supplements for any image-derived disclosure risk.
7. If an institutional determination is required by the journal or competent institution, use the existing bilingual draft and obtain an actual written response; do not fabricate a waiver or approval.

## 7. Final gate decision
- General source-rights evidence: **PARTIAL**.
- Case C capture attribution: **FOUND / AUTHOR ATTESTATION**.
- Case C rights to public display/derived publication: **OPEN**.
- Third-party source licences: **AUTHOR-ATTESTED, DOCUMENTS NOT INSPECTED**.
- Roboflow DPA/retention/deletion: **NOT FOUND IN SEARCHED GITHUB RECORDS / OPEN**.
- Institutional ethics approval/exemption/determination: **NOT FOUND / OPEN**.
- Child annotation disclosure and raw-photo release restriction: **CLOSED WITH SCOPE LIMITS**.

**Overall: PARTIAL / NO-GO.** No experiments, model calls, source-image transfer, annotation edits or Zenodo publication were performed in this search.
