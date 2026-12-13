# Construction-PPE historical archive recovery — 2026-12-13

## Status

**BLOCKED — the current Ultralytics release URL no longer serves the September 2026 archive.**

The recovery workflow was executed on the isolated branch `recovery/stage2-construction-ppe-2026-12`. Its SHA-256 and size gate correctly stopped before extraction.

No files on the default branch, original Stage 2 scripts, source data or model checkpoints were changed. No extraction, Stage 2 audit or training was run against the mismatched download.

## Historical identity

The original Stage 2 run was:

- Workflow run: `35471342526`
- Source commit: `77d688b7d5d7408859c1bc118e569cc2b733773b`
- Job: `105972754557`
- Original audit artifact: `stage2-Construction-PPE-official.zip`
- Artifact ID: `10592549093`
- Artifact size: `361007963` bytes
- Artifact SHA-256: `3e72aeb7f4201f17da05d12ccdd8fbd165fe9c88a6722d79e1358a94541c4d9c`

The original downloaded source archive was recorded as:

- URL: `https://github.com/ultralytics/assets/releases/download/v0.0.0/construction-ppe.zip`
- SHA-256: `bef8dcb599aa4e9d9f5e602cb6fa7143d3c84d7f6a0ff40463d7f2a4c2632ccc`
- Size: `178415813` bytes
- Expected split counts: train 1,132; val 143; test 141
- Historical YAML commit: `42044baf5eda3d52aa4bd7d8a098375d2c7fdad7`

The original workflow artifact used a 30-day retention period. The historical artifact is now expired; the original run's artifact listing is empty and the artifact is no longer downloadable. Its logs and provenance metadata remain available.

## Current official asset — verified mismatch

GitHub's current release API identifies the asset as:

- Asset ID: `705336072`
- Created: `2026-11-03T11:19:12Z`
- Updated: `2026-11-03T11:19:41Z`
- Size: `647666037` bytes
- SHA-256: `e5817aa9c73f33e525d76ca6bc6af4e4eac9dcea9bcfef1cfd1a71c09fbc1232`

The recovery run downloaded exactly this asset: both the downloaded size and SHA-256 match the GitHub release API metadata, but neither matches the historical archive. This rules out a partial download as the explanation for the observed mismatch.

Ultralytics' November 4, 2026 release announcement states that the November dataset replaces the legacy 1,416-image release. The current dataset is 1,000 images, 12 classes, an 800/200 train/validation split, and has no test split. It adds `forklift` and `no_vest`, removes `none`, and changes class IDs. The legacy archive had 1,416 images, 11 classes and train/val/test splits of 1,132/143/141.

Official references:
- https://www.ultralytics.com/blog/missing-ppe-detection-yolo
- https://github.com/ultralytics/ultralytics/blob/main/ultralytics/cfg/datasets/construction-ppe.yaml
- https://docs.ultralytics.com/datasets/detect/construction-ppe

## Recovery execution record

- Recovery branch: `recovery/stage2-construction-ppe-2026-12`
- Workflow: `.github/workflows/reproduce-construction-ppe-stage2.yml`
- Run: `49116484014`
- Result: failed closed at the archive identity gate, as intended.
- Downloaded archive: retained in the run artifact for inspection.
- Artifact ID: `16677196766`
- Artifact name: `stage2-Construction-PPE-official-REPRODUCED-49116484014`
- Artifact size: `647618499` bytes
- Artifact digest: `sha256:9d0e99f2e7e31832a190c92b8990116153e61abed5f772464fb666152a8b6ec1`
- Artifact retention expiry: `2027-01-12T13:38:28Z`

Run link: https://github.com/EZZALDEEN049/Y-PPE-Detection-RFDETR/actions/runs/49116484014

The current ZIP was not extracted. All downstream audit and review-bundle steps were skipped.

## Independent corroboration of the historical archive fingerprint

Public third-party repositories independently record the same legacy archive SHA-256 and size, including:
- https://github.com/andreiamaral/pucpr-sri-defesa/blob/541b4c5faebf734d7615ba1cfd5e548bdc70b54a/atividades/05_visao_yolo/experimento/resultados/download_manifest.json
- https://github.com/ThunderWZL/Summer-projects/blob/3bf84851ece1af316ca1fcff153f84a983767910/ml/reports/construction-ppe-audit.json
- https://github.com/Pandulc/e-ovrt_datasets/blob/9b7e87f61eb1f7319544b6fdf8698965e3fe8675/datasets/registry/download_log.md

These are independent provenance records, not recovered ZIP bytes. The public repository holding the detailed October 18 download manifest records the final release-asset object UUID, but its signed query was removed; the unsigned URL is not a usable download link. The ZIP itself is stated to remain outside that repository's portable copy.

## Alternate source investigated — not adopted

The public Roboflow Universe project `disitech-0pg5l/construction-ppe-unha4-5njlk` reports 1,416 images, the same 1,132/143/141 splits and 11 classes. Its aggregate class-instance counts match the historical audit counts.

However, the only published dataset version returned by the project has 3,679 images and applies three augmented image versions, horizontal flips, brightness changes, blur and 640×640 stretch resizing. That published version is not a raw equivalent of the legacy Ultralytics archive and must not be substituted for Stage 2.

No new Roboflow version was generated and no export was started. Creating a no-transform version from the base project would create a new derivative and requires explicit authorization; it would still not recreate the original ZIP byte stream.

## Decision and next actions

1. Keep the historical SHA-256 and size as immutable acceptance criteria for the original archive.
2. Do not change the expected fingerprint to the November asset.
3. Search the user's private Colab/local storage or an independently held backup for the exact legacy ZIP.
4. If the exact ZIP cannot be recovered, request an explicit decision before generating a separately labelled reconstructed dataset from the Roboflow base project.
5. Any reconstructed dataset must be labelled `RECONSTRUCTED — NOT ORIGINAL HISTORICAL ARCHIVE`, carry its own manifest and checksums, and undergo independent content validation before any Stage 2 audit is considered reproducible.

**No scientific metrics or training results were generated by this recovery workflow.**


## Non-extractive inspection of the mismatched ZIP

A second workflow downloaded the preserved evidence artifact from run `49116484014` and inspected the ZIP central directory and CRCs **without extracting any member**.

- Diagnostic workflow run: `49117937196` — successful.
- Diagnostic artifact ID: `16677368880`
- Diagnostic artifact: `construction-ppe-current-archive-structure-49117937196`
- Diagnostic artifact digest: `sha256:e854a9e60afc38ba58f8910945bfe2759b4a63fa06ab4ec421655e12f6e0fc8d`
- Archive SHA-256: `e5817aa9c73f33e525d76ca6bc6af4e4eac9dcea9bcfef1cfd1a71c09fbc1232`
- ZIP entries: 2,004
- Uncompressed member bytes: 647,834,864
- Image counts: train 800; val 200; test absent
- YOLO label counts: train 800; val 200; test absent
- Classes: `helmet`, `gloves`, `vest`, `boots`, `goggles`, `Person`, `no_helmet`, `no_goggle`, `no_gloves`, `no_boots`, `forklift`, `no_vest`
- ZIP CRC test: PASS
- Unsafe member paths: none
- Duplicate member names: none
- Extraction performed: **false**

This confirms the downloaded archive is a valid ZIP and is internally consistent, but it is structurally the November replacement, not the legacy 1,416-image/11-class/three-split dataset. The current documentation page also describes a later December addition; that later documentation state must not be confused with the inspected November 3 archive, whose actual contents were counted above.

Diagnostic run: https://github.com/EZZALDEEN049/Y-PPE-Detection-RFDETR/actions/runs/49117937196


## Additional recovery search — 13 December 2026

### Connected Google Drive

Searched both connected Drive accounts using the exact historical filename, SHA-256, byte size, and metadata filters for names containing `construction`, `ppe`, `stage2`, `zip`, and archive-related terms. No original `construction-ppe.zip` or file matching the historical checksum/size was returned. No ZIP archive was returned by the tested MIME-type filters.

Two Drive folders named `Construction-PPE-h9-v2` were found. Their `data.yaml` files identify Stage11A filtered derivatives with nine classes (`person`, `helmet`, `gloves`, `vest`, `boots`, `goggles`, `no_helmet`, `no_gloves`, `no_boots`) and paths under the Stage11A dependence/sensitivity workflow. These are not the original 11-class Ultralytics archive and were not used as substitutes.

### Historical CDN object identifier

A public independent download manifest records the exact old redirect target:

- Old CDN object UUID: `77f1f9a8-5399-4310-af88-c1e1154fa0df`
- CDN host/path: `release-assets.githubusercontent.com/github-production-release-asset/521807533/77f1f9a8-5399-4310-af88-c1e1154fa0df`
- Download time: `2026-10-18T23:48:54.845727+00:00`
- Size and SHA-256 match the historical identity above.
- The manifest explicitly states `signed_query_removed: true`.

The manifest therefore preserves the old storage-object UUID but not the signed query required to retrieve that historical redirect target. The unsigned CDN URL could not be opened through the available retrieval path. Exact-UUID GitHub code search returned the same manifest, not another copy of the archive or a usable signed URL.

Source: https://github.com/andreiamaral/pucpr-sri-defesa/blob/541b4c5faebf734d7615ba1cfd5e548bdc70b54a/atividades/05_visao_yolo/experimento/resultados/download_manifest.json

### Other public copies investigated

- `andreiamaral/pucpr-sri-trabalho-final` records that its owner preserved a local original ZIP and excluded it from portable synchronization. Its public Git tree contains only the 141-image test subset under `datasets/original`, not the full 1,416-image dataset or ZIP. The recorded local path belongs to that external repository owner and is not accessible here.
- `phppp-1701/PPE_Project` records a 26 October 2026 download with the exact 178,415,813-byte size and SHA-256, and reports 2,852 ZIP entries. Its public Git tree contains a data card/README, not the archive binary.
- `ThunderWZL/Summer-projects` and `Pandulc/e-ovrt_datasets` contain provenance/audit metadata for the legacy archive, but their inspected Git trees contain no Construction-PPE ZIP.
- The inspected public repositories and code-search results did not expose a complete original archive binary or a complete extracted 1,416-image copy that could be accepted as the original ZIP.

### Upstream change record

Ultralytics PR #27015 (`Correct Construction-PPE naming and provenance`, merged 3 November 2026) confirms that the November dataset archive was renamed from `construction-ppe-v2.zip` to the canonical `construction-ppe.zip` URL. The currently published release asset was created on 3 November 2026 and matches the 647,666,037-byte / `e5817aa9…` replacement. The PR does not expose the deleted legacy asset's numeric GitHub release-asset ID.

PR: https://github.com/ultralytics/ultralytics/pull/27015

### Current recovery status

The old CDN object UUID is a stronger locator than the generic release URL, but it is not a retrievable file without the missing signed query or another independently held copy. Exact archive recovery remains **unresolved**. No Roboflow export, derivative reconstruction, archive substitution, model training, or Stage 2 rerun has been performed.
