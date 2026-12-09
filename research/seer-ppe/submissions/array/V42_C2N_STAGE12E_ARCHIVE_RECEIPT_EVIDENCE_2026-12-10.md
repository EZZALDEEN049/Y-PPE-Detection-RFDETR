# V42-C2-N — Stage12E archive receipt evidence and recovery boundary
Date: 2026-12-10 (Asia/Aden)

## Evidence received
A screenshot supplied in the conversation reports that an archive was recovered from the local `Stage12_Annotation_Audit` folder and checked for integrity. The screenshot displays the following metadata:

- Archive: `Stage12E_PRIVATE_full_dataset_split_similarity_2026-12-09_v02.zip`
- Reported size: **2,893,802 bytes**
- Reported internal file count: **21**
- Reported SHA-256: `e4b94571d47dafb2fb36aa8426210092bb0d045ea500a3a43493d6118ad93359`
- Described contents: Contact Sheets associated with SD and CD, membership files, and relationships between images.
- Explicit limitation displayed: the archive does **not** contain the original ND bundles required for Stage 2.

## Evidence classification
**ARCHIVE-VERIFIED — 2026-12-10.**

The exact V02 ZIP was found in the connected university Google Drive folder `Stage12_Annotation_Audit`, downloaded to the active execution workspace, and independently checked:
- Actual size: **2,893,802 bytes**.
- Computed SHA-256: `e4b94571d47dafb2fb36aa8426210092bb0d045ea500a3a43493d6118ad93359` (exact match).
- ZIP members: **21**.
- ZIP CRC: passed (`ZipFile.testzip() == None`).

The archive's 21 member names and internal CSV/JSON structure were inspected. The archive includes full manifest hashes, pairwise pHash records, component membership/summaries, test-relevant pair metrics, annotation comparison, contact sheets, status, manual notes, and the audit script. It does not contain the historical original Stage 2 ND pair-level bundles/contact sheets.

The embedded manifest has 3,094 records and reports image, label, and decoded-pixel hashes for the 3,094 source records. The original image and label payloads are not members of this ZIP; therefore this verification confirms the integrity and contents of the audit archive, not a fresh recomputation of all 3,094 source-file hashes from source bytes.

The ZIP was downloaded from the connected university Drive and inspected directly. All 21 member names and their sizes were listed; the embedded reports, status JSON, manifest, membership table, component summaries, test-pair metrics, duplicate comparisons and manual-review notes were read. The archive contains no original Stage 2 ND pair-level review bundles/contact sheets. The original 3,094 source image/label payloads are not included, so this pass did not recompute their individual hashes from the original bytes.

## Research interpretation
The Stage12E archive inspection is complete. It supports the split-similarity and annotation-audit record, but it does not replace the missing original Stage 2 ND pair-level review evidence. The archived screening identifies source/scene-independence risks, not confirmed leakage; its visual triage was AI-assisted and source/video/site/subject provenance was unavailable.

This Stage12E archive is a separate artifact from the V42-C2-K private native-connector/StageStore package (previously specified as 28,461 bytes with SHA-256 `981c845c38e46ba9f76f1c9d6240dc528d671940c531e5972590852c863b6999`). Do not conflate the two packages or use one as a substitute for the other.

## Completed verification
1. ZIP byte size and SHA-256 recalculated and matched the screenshot-reported values.
2. All 21 members listed; ZIP CRC test passed.
3. Member types/sizes and the core CSV/JSON reports were inspected.
4. Manifest and component counts were independently recomputed from the archived CSVs.
5. Test-relevant pair counts and exact duplicate hashes were cross-checked against the archive's status/report.
6. The original ZIP was preserved unchanged; no source dataset was modified.

## Remaining work
1. Recover the original Stage 2 ND pair-level contact sheets/manifests if they exist in offline author storage.
2. If unrecoverable, formally separate the original Stage 2 dHash/source-prefix PASS from the newer Stage12E pHash/ORB/SSIM source/scene risk audit. Do not recreate historic ND decisions from memory.
3. Obtain source/video/site/subject provenance and independent human adjudication before calling candidate components confirmed leakage or asserting source/scene independence.

## Current disposition
- Stage12E archive found in connected Drive: **COMPLETE**
- ZIP integrity and SHA-256: **VERIFIED**
- 21-member inspection: **COMPLETE**
- Manifest/component aggregate cross-checks: **COMPLETE**
- Original ND bundle recovery: **NOT FOUND / OPEN**
- Historical Stage 2 PASS: **RETAINED FOR ITS ORIGINAL SCOPE**
- Broader Stage12E source/scene independence: **UNRESOLVED**
- V42-C2-M connector bridge: **SEPARATE OPEN WORKSTREAM**

No model inference, Roboflow request, image upload, training, Test access, or source-data modification was performed in this pass.
