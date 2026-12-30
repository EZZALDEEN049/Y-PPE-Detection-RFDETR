# SRAC-PPE — Stage 04-R Roboflow Import and Metadata Gate

**Date:** 31 December 2026 (Asia/Aden)  
**Status:** BLOCKED — workspace image-capacity restriction; no candidate project imported  
**Scope:** External candidate datasets Construction Site Safety v30 and APD PPE v2  
**Authorization:** Researcher approved import and subsequent audit in chat on 31 December 2026.

## 1. Executive result

The two public Roboflow candidates were re-checked against live project and version metadata. Both selected versions are ready for YOLOv8 export. The attempt to fork either public project into the connected `softyyemen` workspace was rejected by Roboflow with:

`Your workspace has a hard limit of 10000 images. Please contact support if you need to increase your limit.`

A fresh `projects_list` immediately after the failed fork attempt returned the same six projects as before. No new project was created and no partial copy was observed. No existing project, image, model, annotation, or version was deleted or modified.

**Decision:** the authorized import was attempted but did not complete. Do not report the candidate datasets as imported, locally downloaded, or audited at pixel/annotation-file level.

## 2. Connected workspace inventory

The connected Roboflow workspace is `softyyemen`. The fresh workspace listing contains six existing projects:

| Project | Images |
|---|---:|
| 1-500 | 499 |
| ALTAYYAR (original) | 2,327 |
| ALTAYYAR (copy 1) | 2,327 |
| ALTAYYAR (copy 2) | 2,327 |
| ALTAYYAR (older variant) | 2,390 |
| Y-PPE-h9-v2-Research | 1,592 |
| **Listed project-image total** | **11,462** |

The aggregate of listed project image counts is not assumed to equal the platform's quota accounting (for example, shared assets or deduplication may affect accounting). The server nevertheless returned the explicit hard-limit error. No destructive cleanup was attempted. The repeated ALTAYYAR projects may be historical/duplicate copies, but their provenance and dependency status must be checked before any deletion or archival action.

## 3. Live metadata for the two external candidates

### 3.1 Construction Site Safety — version 30

- Public project: `roboflow-universe-projects/construction-site-safety`
- Selected version: 30, `raw-images_latestversion`
- Version images: 717
- Split counts: train 521, valid 114, test 82
- Project classes: 25
- License shown by Roboflow: CC BY 4.0
- YOLOv8 export: ready
- Export size reported by Roboflow: 82.155119 MB

The source project metadata lists the following class instance counts: bus 1; Excavator 166; truck and trailer 7; truck 35; NO-Mask 552; mini-van 7; vehicle 122; trailer 15; Safety Vest 453; Gloves 306; NO-Safety Vest 629; fire hydrant 6; semi 7; van 28; Mask 207; wheel loader 127; NO-Hardhat 479; Ladder 58; Safety Cone 600; SUV 16; dump truck 157; sedan 54; Person 1,231; machinery 45; Hardhat 900; helmet 3.

These are live project metadata counts; they are not a substitute for version-specific label-file validation. The project-level metadata returned `unannotated=0`, but this is not accepted as proof that every image in version 30 has complete PPE annotations.

### 3.2 PPE Detection for Construction Site — version 2

- Public project: `apd-td356/ppe-detection-for-construction-site-vrrwz`
- Selected version: 2, `DETEKSI APD`
- Version images: 670
- Split counts: train 470, valid 135, test 65
- Classes: Safety-Boots, Safety-Helmet, Person, Safety-Vest (4 classes)
- License shown by Roboflow: CC BY 4.0
- YOLOv8 export: ready
- Export size reported by Roboflow: 161.227758 MB

Live project metadata reports class instance counts: Safety-Boots 659; Safety-Helmet 837; Person 921; Safety-Vest 678. These are metadata counts and do not replace archive-level validation. Although project-level metadata returned `unannotated=0`, a sampled project-wide Universe image search returned some records with empty annotation arrays; those search results span versions and cannot establish version-2 completeness. The exact version-2 unannotated-image count remains unresolved.

## 4. Annotation metadata discrepancy — correction

The prior feasibility note provisionally stated that Construction Site Safety had 193 unannotated images and APD had zero. The 193 figure was not reproduced in the current live project metadata check and is formally withdrawn. The live project metadata returned `unannotated=0` for both projects, but the available public image-search endpoint returns project-wide source records across versions (3,033 for Construction Site Safety and 1,161 for APD in the calls made here), not records restricted to the selected versions. Sampled search results included empty annotation arrays.

Consequently, neither the earlier 193 figure nor the project-level zero count is accepted as the selected version's annotation-completeness result. Only inspection of the exact version exports can settle this. Empty annotation arrays must not be interpreted as true negative examples.

The connected workspace credential can read public `projects_get` and `versions_get` metadata and request public version exports. However, `projects_health` and `images_search` are restricted to projects in the connected workspace and rejected these foreign public projects. The Universe image-search endpoint is not version-specific and cannot substitute for the raw archive.

## 5. Import and transfer attempts

1. `projects_list` confirmed that neither candidate was already present in `softyyemen`.
2. Live `projects_get` and `versions_get` calls confirmed the selected source projects and versions.
3. `versions_export` returned ready YOLOv8 exports for both versions (82.155119 MB and 161.227758 MB).
4. `projects_fork` was attempted for the two public projects. Roboflow returned the hard-limit error above.
5. `projects_list` was run again. The workspace still contained the same six projects; no candidate project was imported.
6. Direct transfer of the export archives into the local analysis environment was not achieved with the available transfer path. The environment could not resolve the external download host, and the browser retrieval route did not expose the archive bytes.

Export links returned by the platform are temporary/private transfer URLs and are deliberately not committed to the public repository.

## 6. No destructive action taken

The workspace contains multiple ALTAYYAR-named projects. They may represent duplicate or historical project copies, but there is no verified deletion/retention map showing that they are disposable. They were not deleted, archived, renamed, or modified. The original frozen RF-DETR model and Y-PPE source projects remain untouched.

## 7. Acceptance status

| Gate | Status | Evidence |
|---|---|---|
| Source project/version identity | PASS | Live `projects_get` and `versions_get` |
| Version split counts | PASS (metadata only) | Version metadata |
| License metadata | PASS (metadata only) | Roboflow project metadata |
| Export generation | PASS | Both YOLOv8 exports marked ready |
| Import into connected workspace | BLOCKED | Hard limit of 10,000 images |
| Archive download to analysis workspace | NOT COMPLETED | No archive bytes transferred |
| SHA-256 of candidate archives | NOT STARTED | Archives unavailable locally |
| File/label structure audit | NOT STARTED | Archives unavailable locally |
| Exact/perceptual duplicate audit | NOT STARTED | Image bytes unavailable |
| Version-specific annotation completeness | NOT RESOLVED | Metadata discrepancy; no export inspection |
| Confirmatory inference/calibration | NOT AUTHORIZED | Stage 04-R gate remains open |

## 8. Next admissible actions

1. Request an increased image allowance from Roboflow support, citing the returned hard-limit reference ID `6b3575e00000000057a5ff7e635eed4d`; or connect a separate Roboflow workspace with sufficient capacity and appropriate project permissions.
2. Do not delete existing project copies merely to force the import. If the researcher later authorizes cleanup, first produce a project dependency/provenance map and identify the exact candidates for archival/deletion.
3. Once a sufficient workspace or controlled archive-transfer route is available, import/download the exact versions 30 and 2; record archive SHA-256; inspect per-split image/label counts, empty labels, class mappings, malformed boxes, and annotation completeness.
4. Only after the archive-level gate, run exact-byte, decoded-pixel and perceptual/source-scene duplicate checks against the frozen detector's training/development sources and prior probe data.
5. Keep candidate test partitions sealed and do not run confirmatory inference or fit calibration methods before the prospective SRAC-PPE-OD protocol is frozen.

**No new model inference, training, calibration, threshold selection, or empirical performance result was produced. The project remains NOT SUBMISSION-READY.**
