# V36-F — Primary-reference and image-rights gate update
Date: 2026-12-21
Branch: `research/v30-progressive-xai-2026-11-22`
Overall disposition: **OPEN / NO-GO**

## A. IEEE primary-source verification for references [3] and [4]

### Identifiers under review
- [3] DOI: `10.1109/ESMARTA70636.2026.11652079`
- [4] DOI: `10.1109/ESMARTA70636.2026.11652190`

### Search and access performed
- Searched exact DOI strings with an IEEE Xplore domain restriction.
- Searched exact DOI strings independently.
- Attempted direct DOI resolver opens for both identifiers.
- Attempted direct IEEE Xplore document opens using the numeric article identifiers.

### Outcome
No IEEE Xplore article record or final IEEE publisher PDF was retrieved through the available web access in this run. DOI resolver and direct IEEE Xplore page opens returned inaccessible/internal-error results. Therefore **primary IEEE verification remains OPEN**. This is an access limitation, not evidence that the DOI is invalid or that the papers are unpublished.

### Secondary corroboration available (not a substitute for IEEE)
- EurekMag record for [3]: title, author sequence, eSmarTA 2026, DOI 10.1109/ESMARTA70636.2026.11652079.
- EurekMag record for [4]: title, author sequence, eSmarTA 2026, DOI 10.1109/ESMARTA70636.2026.11652190.
- Aegean University library catalogue reports [3] pages 1–9 and [4] pages 1–8, with expanded author names.
- J-GLOBAL independently indexes [4] with pages 1–8 and the five author names.
- Conference program evidence in prior audit corroborates the conference context, but not the publisher's final bibliographic record.

### Reference-list treatment
The working bibliography keeps DOI and title but does not insert page spans for [3]/[4]. Editorial notes explicitly mark publisher record/pagination as pending. These notes must be removed only after a primary publisher record or final PDF is inspected. Do not state that IEEE Xplore has been verified.

## B. Image-rights and privacy evidence discovery

### Repository evidence
The current source-rights register states:
- Author reports personally captured images and reports that individuals agreed to photography at capture.
- Author reports organizational permission for research use.
- Author reports having checked third-party research-use licences.
- Separate research-specific consent was not obtained.
- Guardian permissions are unavailable where applicable.
- Actual source-specific licence documents, exact versions/terms, remote cloud processing, derivative maps, academic publication and raw-image redistribution scope were not independently inspected.
- Case C / PWP publication rights chain remains unresolved.
- The register is a template/checklist, not a clearance certificate.

### Current manuscript/source-document evidence
Drive search and inspection located current and prior manuscript/checkpoint documents. They consistently describe:
- routine field monitoring in the researcher's professional safety role;
- removal of geographic/personal metadata;
- a non-punitive safety-management purpose;
- no formal ethics approval or exemption identifier in the available source material;
- public dataset-page license declarations that do not automatically clear third-party source photographs.

The earlier source document and manuscript contain narrative descriptions, not the underlying signed consent forms, organizational permission letters or source-specific licences. They cannot establish the scope of third-party permissions by themselves.

### Child/minor privacy
The research archive records 31 annotations labelled `Child` across 22 images. This does not establish 31 distinct children or verified ages. No guardian permission evidence was found in the inspected materials. Do not publicly release raw images, identifiable crops or potentially identifying derivatives from these records unless the relevant rights/consent basis is documented and the privacy review permits it. Avoid describing every such annotation as a verified minor.

### Drive evidence search
Searched the connected Drive for:
- PPE image permissions / consent;
- source rights / licences;
- project photography permissions;
- PWP Case C publication permission;
- Roboflow data processing / retention terms;
- guardian consent / Child annotations.

Search results surfaced manuscript drafts, stage-gate assessments, source-governance narrative and working files, but did not surface signed source-specific permissions, licence copies or a PWP rights instrument in the inspected results. This is not proof that such records do not exist elsewhere in Drive or institutional storage.

## C. Rights gate decisions
| Scope | Current evidence | Decision |
|---|---|---|
| Author-captured images: photography agreement | Author attestation; no inspected contemporaneous record | PENDING evidence/scope assessment |
| Organizational permission for research use | Author attestation; no inspected permission letter | PENDING |
| Third-party open-source images | Author reports licences checked; no per-source licence files inspected | PENDING |
| Remote cloud processing via Roboflow | No applicable account-specific DPA/terms/retention evidence inspected | PENDING |
| Derived heatmaps/figures | Existing figures avoid embedding raw source photographs, but source-specific derivation rights still require review | RESTRICTED pending source scope |
| Public raw-image redistribution | No blanket redistribution authorization established | NOT CLEARED |
| Case C / PWP source chain | Underlying rights chain not found | PENDING / exclude if not cleared |
| Child/minor-related records | 31 Child labels across 22 images; no guardian evidence found | HIGH-PRIORITY PRIVACY HOLD |

## D. Important distinction
Permission to take a photograph is not necessarily permission for research processing, transfer to a third-party cloud processor, publication of derived outputs, or public redistribution. A dataset code licence (MIT/CC BY or similar) does not grant rights to every photograph contained in the dataset. No blanket license or consent is inferred.

## E. Remaining actions
1. Obtain the final IEEE Xplore record or final publisher PDFs for [3] and [4] through an accessible institutional/library route; capture exact title, authors, proceedings title, date, pages and DOI.
2. Complete a restricted per-image/per-source rights ledger with exact permission/licence title/version and scope: research use, cloud processing, derivative maps, journal publication, and public raw-image redistribution.
3. Resolve Case C/PWP chain or exclude its images and any dependent outputs from publication.
4. Obtain applicable Roboflow account terms / DPA and confirm processing region, retention, deletion, model-training use, access controls and subprocessor scope for the relevant period.
5. For the Child-labelled images, assess identifiability and the basis for use; keep raw images and potentially identifying derivatives out of public supplementary files and public repositories unless a defensible documented basis is established.
6. Do not alter source images, labels, experimental results or frozen data in this gate.

## F. Current gate status
- IEEE primary-source verification: **OPEN**.
- Secondary metadata corroboration: **AVAILABLE; NOT PRIMARY**.
- Documentary image rights: **OPEN**.
- Roboflow remote-processing/retention review: **OPEN**.
- Child/minor privacy clearance: **OPEN / HIGH PRIORITY**.
- Supplement cleanup and final Word build: **NOT STARTED**.
- Submission: **NO-GO**.
