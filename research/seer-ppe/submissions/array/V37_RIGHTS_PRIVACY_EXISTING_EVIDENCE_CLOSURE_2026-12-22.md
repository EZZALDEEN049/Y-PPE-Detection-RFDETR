# V37 — Rights & Privacy Existing-Evidence Closure
Date: 2026-12-22
Scope: **Cross-Resolution Consistency of Target-Matched Perturbation Sensitivity Maps for Personal Protective Equipment Detection** — Array submission only.
Method: read-only reconciliation of existing project records; no new participant data, image transfer, model inference, training, annotation changes, or public release.
Disposition: **PARTIAL CLOSURE — NO-GO FOR SUBMISSION UNTIL EXTERNAL RIGHTS / PROCESSING / PRIVACY BASIS IS DOCUMENTED**

## 1. Decision and approach
The author requested rapid resolution using evidence already held in the project repository, without repeating completed work or asking again for facts already supplied. This report adopts existing author statements and prior study documentation, and closes only the manuscript-disclosure and release-control tasks that those records support. It does not create institutional approval, a waiver, a consent record, a third-party licence, or a data-processing agreement.

## 2. Evidence reopened and adopted
- `V42_C2L1_PRIOR_STUDY_ETHICS_ADOPTION_2026-12-09.md`: the author expressly directed adoption of the prior Y-PPE ethics/image-governance approach for this retrospective computational paper. It records routine field monitoring, no new participants/photos/intervention, reported agreement to photography at capture, organizational permission reported by the author, no separate research-specific informed consent, no formal ethics approval identifier or documented waiver/exemption, and 31 `Child` annotations across 22 images (annotation instances, not unique children or verified ages). Guardian permissions were unavailable where applicable.
- `V42_ETHICS_AUTHOR_ATTESTATION_UPDATE_2026-12-09.md`: adopts the author's statement that third-party image research-use licences were previously checked; it explicitly records that exact source-specific licences and cloud-processing/publication scope were not independently inspected.
- `V42_C2L2_SOURCE_RIGHTS_EVIDENCE_REGISTER_2026-12-09.md`: detailed per-source ledger requirements and distinctions between research use, cloud processing, derived outputs, publication, and raw-image redistribution.
- `V43_03B_ARCHIVE_RIGHTS_AND_PRIVACY_CHECKPOINT_2026-12-10.md`: existing release scope limited to derived maps/plots/conceptual schematic, no raw photographs; source text checks on the then-current manuscript/S1/S2 found no UUID-pattern matches, Markdown raster-image links, or email-pattern matches. Those checks are limited and do not establish complete anonymization or inspect every binary/rendered file.
- `V43_04B_EXISTING_EVIDENCE_ADOPTION_AND_ZENODO_LAST_2026-12-10.md`: prior ethics narrative and author declarations adopted, while formal approval, source rights, portal requirements and final author proof were not inferred.
- `V36_F_PRIMARY_REFERENCE_AND_IMAGE_RIGHTS_GATE_2026-12-21.md`: no independently inspected source-specific permission/licence instruments, Roboflow DPA/retention evidence, or Child-specific guardian documentation; raw-image redistribution not cleared; Case C/PWP chain unresolved.
- `V42_C2L1_REQUEST_ETHIQUE_INSTITUTIONAL_DRAFT_AR_2026-12-09.md` and English counterpart: drafts only; no evidence they were submitted or that an institution responded.
- `V42_C2L3_NATIVE_CONNECTOR_HOST_BRIDGE_PLAN_2026-12-09.md`: technical processing bridge plan; it is not evidence of contractual cloud-processing authorization.

## 3. What is closed now
| Item | Decision | Scope limitation |
|---|---|---|
| Prior-study ethics narrative for this retrospective paper | **CLOSED** | Adopt the existing author-approved disclosure; do not claim approval, exemption or waiver |
| Accurate Child-label description | **CLOSED** | Say 31 annotation instances across 22 images; do not infer unique persons or verified ages |
| No new recruitment / photography / intervention for this analysis | **CLOSED AS DOCUMENTED** | Based on existing study description and author record |
| Remove raw source photos from manuscript, S1/S2, public GitHub and Zenodo release | **CLOSED AS RELEASE CONTROL** | Keep this restriction unless separate rights/privacy clearance is documented |
| Use only non-identifying derived plots/maps in the public paper package | **CLOSED AS RELEASE CONTROL** | Still subject to source-derived-output rights and residual disclosure review |
| Preserve existing metadata-removal statement with cautious wording | **CLOSED FOR WORDING** | Metadata removal is not equivalent to full anonymization |
| Do not repeat author questionnaire already answered | **CLOSED** | Seek documentary evidence, not repeated attestations |

## 4. Manuscript-ready ethics and privacy disclosure
Use this text consistently in the manuscript and submission declarations, subject to final author confirmation:

> **Ethics and image governance.** This study is a retrospective computational analysis of the existing Y-PPE image corpus. The source photographs were originally captured during routine field monitoring in Yemeni development projects by the researcher in his professional occupational-safety role; no new participants were recruited, no additional photographs were collected, and no intervention was performed for the present study. The source study describes removal of geographic and personal metadata before analysis and frames the AI application as a proactive safety-management and decision-support tool rather than punitive surveillance. The author reports that individuals agreed to photography at the time of capture and that the relevant organizations permitted research use. Separate research-specific informed consent was not obtained. The available source materials do not provide a formal ethics approval identifier or documented institutional waiver/exemption; no formal approval or exemption is therefore claimed. The dataset contains 31 annotation instances labelled `Child` across 22 images; these labels do not establish the number or verified ages of distinct individuals. Guardian permissions were not available where applicable. Raw photographs and potentially identifying source material are excluded from the planned public release. Shared figures are restricted to derived plots, maps and diagrams that do not reproduce source photographs, subject to source-rights and residual disclosure review.

Do not replace "the author reports" with an unqualified statement of independently verified written permission. Do not describe the data as fully anonymous or assert that no minors are present.

## 5. What remains OPEN (cannot be solved by rewriting)
1. **Source-specific image rights:** actual evidence must establish that the relevant rights holder permitted the intended research use and journal publication of derived outputs. Author attestations that licences were checked are retained but are not equivalent to inspection of each licence.
2. **Case C / PWP provenance:** source/rights chain remains unresolved. Exclude Case C images and any dependent outputs from the manuscript/public supplements unless the chain is documented and cleared.
3. **Roboflow/cloud processing:** applicable terms/DPA and retention/deletion/subprocessor scope for the period of processing have not been inspected. Do not claim this gate is closed.
4. **Institutional determination:** no approval, exemption, waiver, or formal determination is present in the reviewed evidence. The prior ethics narrative is adopted, but that does not create an institutional determination. If the journal or competent institution requires one, obtain it; do not fabricate or retrospectively claim it.
5. **Residual identifiability:** the existing metadata checks are not a complete image-level privacy assessment. Because raw photos are excluded, public disclosure risk is reduced, but any image-specific map or derivative that could reveal a person/site must be reviewed before release.
6. **Construction-PPE historical embedded licence:** prior audit did not recover the exact historical archive/embedded notice or independently establish all third-party image rights.

## 6. Immediate manuscript/release instructions
- Keep original images, face crops, raw image URLs, direct source identifiers, person-level records and any identifying metadata out of Manuscript, S1, S2, public GitHub and Zenodo.
- Exclude Case C/PWP-dependent content until its rights chain is cleared.
- Do not make the Zenodo v2 record public while the above rights/privacy/processing gates remain open.
- The existing Zenodo v2 technical preflight remains accepted for archive integrity and numerical reproduction only; it is not a rights/privacy certificate.
- No experiments, training, inference, or source-image reprocessing are required for this gate.

## 7. Final V37 status
**CLOSED:** prior-study ethics narrative; precise Child-label wording; no-raw-photo public release control; no-repeat author questionnaire; cautious metadata/privacy wording.
**OPEN:** source-specific rights for intended derived publication; Case C/PWP rights chain; Roboflow processing/retention terms; any required institutional determination; residual disclosure review of final rendered outputs; Construction-PPE historical licence evidence.
**Overall:** **PARTIAL — NO-GO for final submission/public release until the open items are either evidenced or the affected sources/outputs are excluded and the remaining required ethics/privacy basis is accepted.**

No source images, annotations, splits, model checkpoints, metrics, or manuscript results were changed. No external request was sent. No Zenodo draft was published.
