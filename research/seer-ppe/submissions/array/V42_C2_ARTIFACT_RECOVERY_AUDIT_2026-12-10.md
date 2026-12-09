# V42-C2 — Artifact recovery audit (Drive + GitHub)
Date: 2026-12-10 (Asia/Aden)

## Executive result
- **Stage12E full-dataset split-similarity archive: FOUND, downloaded, SHA-256 verified, ZIP CRC verified, 21 members inspected.**
- **Stage12E review packet: FOUND as four Drive parts, reassembled, ZIP CRC verified, 985 members inspected. It is a semantic/annotation review packet with raw/overlay image sets and blank reviewer forms; it is NOT the missing Stage 2 ND pair-level bundle.**
- **Original Stage 2 ND review bundles/contact sheets: NOT FOUND** in the accessible Drive search/folders or currently available GitHub Actions artifacts.
- **V42-C2-K private native-connector/StageStore ZIP: NOT FOUND** in either connected Drive account, the inspected project folders, the current GitHub branch tree, or the workflow artifacts for the C2-K documentation commit.
- No inference, model calls, image upload to Roboflow, training, split changes, or label changes were performed.

## 1. Stage12E full-dataset archive — verified
Drive folder: `Stage12_Annotation_Audit` (university Drive account).
File: `Stage12E_PRIVATE_full_dataset_split_similarity_2026-12-09_v02.zip`
Drive file ID: `1N87I93gCREKeKIPVWZR8gkWhuKC1jnX4`

Verified directly in the execution workspace:
- File size: **2,893,802 bytes**
- SHA-256: `e4b94571d47dafb2fb36aa8426210092bb0d045ea500a3a43493d6118ad93359`
- ZIP members: **21**
- ZIP CRC check: **passed** (`ZipFile.testzip() == None`)

The SHA-256 matches the value shown in the author's screenshot. The earlier archive-receipt record is therefore upgraded from screenshot-reported to archive-verified.

### Archive contents
The 21 members include:
- Full 3,094-image manifest/hash register
- All pHash candidate pairs through distance 14
- Candidate component membership and same-/cross-domain component summaries
- Test-relevant pair metrics
- Duplicate annotation comparison and exact-duplicate groups
- Private audit reports/status JSON/manual review notes
- SD/CD and test-risk contact-sheet images
- The audit script and aggregate CSVs

The archive contains no filenames or paths identified as original Stage 2 `ND###` pair-level review bundles or historical Stage 2 contact sheets.

### Independently checked internal structure and aggregates
- Manifest: **3,094 rows**, comprising Construction-PPE-h9-v2 **1,316** and Y-PPE-h9-v2 **1,778**.
- Split counts: Construction 1,046/132/138; Y-PPE 1,236/356/186 (train/validation/test).
- Manifest hash-column uniqueness: image SHA-256 **3,093 unique values**, decoded-pixel SHA-256 **3,093 unique values**, label SHA-256 **3,092 unique values**. The single duplicated image/pixel hash group is two Y-PPE training filenames; their labels differ. This agrees with the archive's exact-duplicate records.
- pHash pairs <=14: **2,801**; pHash pairs <=6: **254**.
- Same-domain multi-split components <=6: **27 components / 83 images** (Construction 70; Y-PPE 13).
- Cross-domain components <=6: **9 components / 32 images**, based on 37 candidate edges.
- Test-relevant retrieval: **69 within-domain pairs** (test involved, pHash <=8) and **38 cross-domain pairs** (test involved, pHash <=14), with ORB/SSIM diagnostics for 107 candidate pairs.
- Four cross-domain pairs have pHash distance zero; three have SSIM >=0.99 and one has SSIM 0.932. Their annotation files differ; 49 same-class Hungarian matches have mean IoU 0.578, with 32/49 >=0.50 and 11/49 >=0.75.
- Strong cross-domain test-risk candidate: Construction-PPE test `image708.jpg` vs Y-PPE train `image_158_jpg.rf.9289407f0ca236037a9720dd8a0d1fc6.jpg`: pHash distance 8, SSIM 0.858075, 804 ORB good matches, 793 RANSAC inliers.

### Interpretation limits
These are candidate similarities and source/scene dependence risks, not confirmed leakage. The archived visual triage was AI-assisted; no independent blinded human review or source/video/site/subject provenance was available. The archive's embedded manifest is evidence of the audit's recorded inputs and outputs, but the original 3,094 image/label files are not members of this ZIP, so their source hashes were not recomputed against the underlying image bytes in this verification pass. Do not claim independent source/scene generalization until provenance adjudication or group-wise sensitivity work resolves this risk.

## 2. Stage12E review packet — found, but not ND
The same Drive folder contains four parts:
- `Stage12E_PRIVATE_review_packet.zip.part_00` — 50,000,000 bytes
- `Stage12E_PRIVATE_review_packet.zip.part_01` — 50,000,000 bytes
- `Stage12E_PRIVATE_review_packet.zip.part_02` — 50,000,000 bytes
- `Stage12E_PRIVATE_review_packet.zip.part_03` — 3,965,484 bytes

The four parts were downloaded and concatenated in numeric order. Reassembled archive:
- Size: **153,965,484 bytes**
- SHA-256: `3895e3f4edc99876e6687a14aef3d1154f8797dbbbc1765800942bd367fd5cd0`
- ZIP members: **985**
- ZIP CRC check: **passed**

Content classification:
- 489 files under `raw/` and 489 under `overlay/`
- `raw_review.html`, `overlay_review.html`, `REVIEW_INSTRUCTIONS.txt`
- Blank reviewer A/B CSVs and duplicate-review CSVs

The instructions identify this as a semantic/annotation review packet for `no_helmet`, `no_gloves`, and `no_boots`. Reviewer forms are blank. This packet is not a source for the original Stage 2 ND pair-level adjudications and must not be represented as independent two-reviewer results.

## 3. Original Stage 2 ND bundles — not recovered
Read the restricted Drive triage document `STAGE12E_STAGE2_COMPONENT_TRIAGE_PRIVATE_2026-12-09`. It explicitly records that historical Stage 2 pair-level contact sheets and complete pair manifests needed for the ND crosswalk were not recovered from the available GitHub Actions artifact listings or the restricted Stage12 Drive folder.

Additional checks:
- Listed all 20 direct items in `Stage12_Annotation_Audit`; no original ND bundle appears by filename.
- Searched the university Drive account for `ND`, `ND bundle`, `ND001`, `ND003`, `ND034`, `Stage2`, `Stage 2 contact sheets`, `near duplicate`, and `Y-PPE v2 visual adjudication`. Search results returned the triage and manuscript/report documents, not the missing ND pair-level archive.
- Checked GitHub Actions artifacts for historical Y-PPE Stage 2 run `35470939201` and Construction-PPE Stage 2 run `35473715789`; both artifact-list responses were empty. The Stage 4.5 run `35536050231` also returned no artifacts.
- Checked the historical Stage 4.5 run `35536050231`; the artifact-list response was empty.
- The public GitHub repository contains Stage 2 scripts, reports, correction manifests and summary decisions, but not the historical pair-level image contact sheets/ND crosswalk bundle.

This is an evidence-based not-found result for currently accessible sources, not proof that no local/offline copy exists.

## 4. V42-C2-K private connector package — not recovered
Expected identity from the V42-C2-K report:
- Size: **28,461 bytes**
- SHA-256: `981c845c38e46ba9f76f1c9d6240dc528d671940c531e5972590852c863b6999`
- Related SQLite ledger SHA-256: `0fe8e989817b7391535fd0d08051794d4211dd8ded781cb53763bf1d56df4339`

Recovery checks:
- Searched both connected Google Drive accounts by exact hash, V42-C2-K, native connector, `native_connector.py`, StageStore, SQLite response ledger and related terms.
- Browsed the university Drive root and relevant SEER-PPE, Stage12 and project folders. No matching private connector ZIP was listed.
- Recursively inspected the current GitHub branch and `main` trees; only V42 reports/JSON and public engineering scripts were present, not the private connector ZIP, `native_connector.py`, or StageStore database.
- Inspected the GitHub Actions runs associated with the C2-K documentation commit `55296d8f249e98708398739710c584579f0c138e`. The engineering run artifact was `SEER-PPE-V34B-Scientific-Figures` (2,876,039 bytes); the readiness run had no artifacts. No C2-K connector package was attached.

The C2-K package remains **NOT RECOVERED**. Do not use the Stage12E archive or the 154 MB semantic review packet as a substitute.

## 5. Stage 2 and C2-M disposition
- Historical Y-PPE Stage 2 closure remains PASS under its original scope and recorded corrections; it is not invalidated solely by the new Stage12E screening, which uses different pHash/ORB/SSIM methods and cross-domain scope.
- The Stage12E audit adds a material unresolved subject/scene/source-independence risk, especially for the cross-domain test candidates. It does not establish confirmed leakage.
- The historical ND pair-level review files and complete ND crosswalk remain missing. Do not claim that the current Stage12E archive closes that recovery requirement.
- V42-C2-M remains blocked until the exact C2-K package is recovered or an explicitly approved replacement design is implemented and shown equivalent through schema/test parity.
- No V42-C3 pilot is authorized by this artifact-recovery audit.

## Next actions
1. Preserve the verified Stage12E V02 archive unchanged and use its aggregate findings to update the manuscript's limitations and split-independence claim.
2. Continue searching the author's offline/local backup for the original ND review bundle and the exact C2-K ZIP.
3. If the C2-K ZIP is found, verify size and SHA-256 before extraction, then run fixture-only bridge tests.
4. If ND bundles cannot be recovered, document a formal scope amendment: retain the earlier Stage 2 PASS only for its original dHash/source-prefix scope, and treat the Stage12E source/scene candidates as a separate unresolved sensitivity/limitation. Do not recreate old ND judgments from memory or from the newer Stage12E contact sheets.
5. No new inference, training, Test access or dataset modification before separate explicit authorization.
