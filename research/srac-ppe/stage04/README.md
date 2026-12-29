# Stage 04 — Single-site access, provenance and feasibility gate

**Stage:** 04 — Target-domain data acquisition and provenance  
**Current status:** **BLOCKED — no verified authorized site or acquisition frame is recorded.**  
**Prepared:** 30 December 2026  
**Governing design:** [Stage 03 protocol v1.0](../stage03/v1.0/PROTOCOL.md) — do not alter its quotas or sampling rules informally.  
**Current checkpoint:** [CP-04](../CHECKPOINT_CP-04_2026-12-29.md).

This document prepares Stage 04; it does not establish site permission, ethics approval, data access, dataset independence or feasibility.

## 1. Non-negotiable restrictions

1. Do not collect or process worker imagery until the site owner/employer and the institution have provided the required written permission and ethics determination (approval, exemption or other formal determination, as applicable).
2. Do not use identifiable worker images, faces, names, badges, audio, location trails or employment records in the public GitHub repository. Keep raw data, linkage keys, consent/permission records and identifiable annotations in an institutionally approved restricted environment.
3. Do not expose workers to hazards, ask them to remove PPE, or alter site operations to create violations. This is observational research only.
4. No automatic CLEAR decisions may be deployed or used to direct work. The protocol is an offline research evaluation, not a safety certification.
5. Do not use historical RF-DETR/Y-PPE data, generated derivatives, previous probes or related scenes as target calibration or test data. The historical export has a confirmed exact train–test overlap pair and remains excluded.
6. Do not claim that the new site is independent of detector training data until the training-source inventory and target source inventory have been compared at file, image and scene levels.

## 2. Site-selection and authorization gate

Use the first site in the dated permission log that satisfies every requirement below. If multiple qualifying sites have the same permission date, apply the preassigned site-code tie-break in the registered protocol. Do not choose a site because its footage contains visible PPE violations or because the detector performs well there.

Required evidence (retain restricted copies with the institution/site custodian; record only non-sensitive references in the public project log):

- Written site-owner/employer authorization specifying research purpose, approved areas/cameras, dates/shifts, capture method, retention, access and permitted publication.
- Institutional ethics committee/IRB determination, or documented institutional exemption/non-human-subject determination where applicable. The researcher must not self-declare exemption.
- Site/task/zone helmet rules and the authoritative source that can supply policy status prospectively at runtime.
- Data-controller/custodian identity and approved data-processing/transfer route.
- Privacy plan: minimization, access controls, encryption, retention/deletion schedule, de-identification/pseudonymization and restrictions on face/identity processing.
- A complete capture-frame description: period, shifts, work zones, camera roster, recording cadence, outages and capture exclusions.

**Stop condition:** missing permission, unresolved ethics status, unauthorized camera footage, or no auditable policy source means Stage 04 remains BLOCKED.

## 3. Acquisition-frame and independence audit

Before viewing model outputs or selecting any positive cases:

1. Create an immutable inventory of all authorized recording windows and source files.
2. Record cryptographic file hashes, source video IDs, camera/session IDs, time ranges, frame rate, resolution, orientation, transformations and custody history.
3. Build connected acquisition components using transitive links across: same source video, camera session, continuous work episode, overlapping cross-camera event, repeated worker, or related scene family.
4. Use source logs, exact hashes, perceptual hashes and blinded human scene review. A new filename, camera angle or time gap alone does not prove independence.
5. Keep all linkage keys and identity resolution restricted. Use pseudonymous component/frame/worker IDs in analysis.
6. Quarantine uncertain links. Merge plausible related groups or withhold binomial inference; do not split a component merely to satisfy quotas.
7. Compare target files and scenes against the full known RF-DETR training-source inventory and all prior development/probe sources. The current audit does not yet possess verified training-time bytes or a complete source map; this remains an explicit dependency.
8. Preserve an immutable manifest and its SHA-256 digest before randomization.

The sampling unit is **one randomly selected index worker in one randomly selected worker-bearing frame per independent acquisition component**. It is not an image, bounding box, video frame, or every worker in a crowded frame.

## 4. Registered quota and feasibility gate

The registered v1.0 design is fixed:

| Partition | Acquisition components / index outcomes |
|---|---|
| F — score fitting | First 500 ranked independent components; score-fit class support must also pass the protocol |
| C — risk calibration | First 400 qualifying index violations; first 400 components for the fixed utility prefix |
| T — independent test | First 300 qualifying index violations; first 300 components for the fixed utility prefix |
| Allocation | Repeating component block CCCCTTT after F; no replacement, redraw or outcome-driven extension |

The protocol's planning calculation states that, **if** the index-violation yield is 10% per eligible independent component and the Bernoulli-yield assumptions hold, at least 8,095 eligible components are required for a 90% joint probability of meeting the C and T positive quotas, including the 500 F components. This is a planning scenario, not an observed site yield or guaranteed sample size. The actual requirement must be recalculated from the registered script for other prespecified yield assumptions. Score-fit failure, exclusions, unresolved independence and quality-rule failures can increase the practical burden.

Before full acquisition, prepare a feasibility report containing:

- Number of eligible independent components in the complete capture frame.
- A defensible, independently estimated index-violation yield, with its source and uncertainty.
- Expected C and T quota-attainment probability under the registered allocation.
- Expected number of components needed and whether the site can supply them within the authorized period.
- A documented decision: feasible, infeasible, or uncertain.

Any pilot used to estimate yield must be prospectively designated as feasibility/development-only, segregated from F/C/T, and excluded from confirmatory analysis. Do not use pilot labels or predictions to alter v1.0 thresholds, quotas or the sealed test. If the registered quota is infeasible, stop and prepare a prospective protocol amendment/new version before any confirmatory data are accessed. Do not quietly reduce sample sizes or risk tolerances.

## 5. Data protection and public repository rules

Public GitHub may contain only:
- This blank schema/checklist and non-identifying project status.
- Aggregate feasibility counts only after disclosure review and site authorization.
- Hashes of approved manifests only if the site/institution permits publication.
- Code, synthetic tests and non-identifying methodological records.

Never commit:
- Raw video, frame crops, faces, worker identities, badges, audio or precise sensitive site layouts.
- Consent forms, signed permissions, ethics correspondence, contracts or internal policy documents.
- Re-identification keys, exact timestamps linked to identifiable people, or restricted annotations.
- API keys, access tokens, credentials or private download URLs.

## 6. Stage 04 exit criteria

Stage 04 can be marked COMPLETE only when all items are evidenced:

- [ ] One site selected under the registered dated permission rule.
- [ ] Written site/employer authorization and institutional ethics determination are recorded in the restricted institutional file store.
- [ ] Target population, capture window, shifts, zones and camera roster are frozen.
- [ ] Prospective policy authority and policy version are documented.
- [ ] Complete authorized source inventory and immutable manifest exist.
- [ ] Acquisition components and independence review are complete; uncertain links are quarantined.
- [ ] Training-source and prior-source overlap audit is complete, with exclusions applied.
- [ ] Feasibility calculation demonstrates the registered F/C/T quotas can be attained, or a prospective amendment is registered before test access.
- [ ] Privacy, security, access, retention and deletion controls are approved.
- [ ] No target test labels or model outcomes were used to choose the site, sample frame or design.

**Current gate result:** BLOCKED. None of the above site-specific evidence is present in the public project records as of 30 December 2026.

## 7. Minimal information needed from the researcher to unblock

The next required input is not a large image upload. First establish whether a candidate site exists and whether written access can be obtained.

Please provide, through an approved private channel and without worker identities:
1. A pseudonymous site code and general site type.
2. Whether written permission for observational research footage can be obtained.
3. Whether the institution has an ethics committee/IRB route and whether a determination exists.
4. Whether original video/session/camera metadata and site/task helmet rules can be made available under controlled access.
5. An approximate count of available independent recording sessions/components and recording period.

Do not send raw worker footage or signed documents in this public repository. If no authorized site is available, report that explicitly; the study must then be re-scoped rather than presented as a completed target-site risk evaluation.
