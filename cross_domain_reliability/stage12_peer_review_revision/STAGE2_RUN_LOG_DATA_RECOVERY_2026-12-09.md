# Stage 2 historical run-log data recovery
**Date:** 9 December 2026  
**Repository:** `EZZALDEEN049/Y-PPE-Detection-RFDETR`  
**Branch:** `revision/stage12`  
**Evidence basis:** original GitHub Actions job logs for runs 35417099735, 35418509146, and 35471342526.

## Scope and evidentiary status
This note records structured metrics and workflow outputs that were recovered from the still-available GitHub Actions job logs after the original ZIP artifacts expired. These are **log-derived values**, not recovered JSON/CSV files or image/contact-sheet content. They support a reconstruction of the historical run summaries, but do not permit pair-level re-adjudication or checksum verification of the expired ZIP contents.

## 1. Y-PPE Stage 2 Run #3
- Run ID: `35417099735`
- Job ID: `105827745243`
- Source commit: `7d0ded16ea494946709b9501b754aa7f18218c01`
- Dataset: Roboflow workspace/project `master-fylfq/altayyar-0oflt-lafos-qqauz-ty5nh`, Version 1, YOLOv11
- Downloaded export directory reported in logs: `ALTAYYAR-1`
- Splits: train / valid / test
- Image counts: train 4,875; valid 468; test 234; total 5,577
- Instance counts: train 62,586; valid 3,492; test 1,131; total 67,209
- Every image was reported labeled; missing label files = 0 in each split.
- Core audit: issue_count 364; critical_issue_count 2; exit code 2.
- dHash candidates: 38 total; 19 train↔valid, 15 train↔test, 4 valid↔test.
- dHash distance distribution: distance 0 = 8; 1 = 9; 2 = 5; 3 = 8; 4 = 8.
- Confirmed exact pairs in near-duplicate manifest: 1.
- Contact-sheet pages: 10.
- Annotation duplicate provenance groups: 316; all logged as `train:raw_exact_duplicate` (316 extra rows).
- Near-identical same-class box issues: 8.
- Artifact upload: successful; 21 files; 2,376,138 bytes; artifact ID `10576277052`; ZIP SHA-256 `a050e22e9258179cfb005022ab180099633e15bc94972ab2376b62c4f1bded03`.
- Final workflow conclusion: failure at the final audit gate after successful artifact upload.

## 2. Y-PPE Stage 2 Run #4
- Run ID: `35418509146`
- Job ID: `105831670460`
- Source commit: `15d994505564342e829b8bee0057e705c87da231`
- Dataset/export and split counts: identical to Run #3 (Version 1, YOLOv11; train 4,875 / valid 468 / test 234).
- Instance counts and core audit summary: identical to Run #3 (67,209 total instances; 364 issues; 2 critical; core exit code 2).
- dHash, contact-sheet, annotation-duplicate, and near-box metrics: identical to Run #3 (38 candidates; 10 pages; 316 raw duplicate groups; 8 near-identical box issues).
- Additional source-group check: `cross_split_video_group_count = 3`; source-group exit code 2.
- Explicit filename-derived cross-split groups logged:
  - `43_MOV`: test 1, valid 1.
  - `RPReplay_Final1667001201_MP4`: test 1, train 9.
  - `Sapi-7_mp4`: test 2, train 15, valid 4.
- Near-identical box overlay generation step completed.
- Artifact upload: successful; 33 files; 3,188,722 bytes; artifact ID `10576164094`; ZIP SHA-256 `41b944d31e81a88a553b93044acf74b769e9004a46dc362eeb9e60273ea6829f`.
- Final workflow conclusion: failure at the final audit gate after successful artifact upload (core exit code 2; source-group exit code 2).

### Y-PPE Version-1 class instance counts logged by split
| Class name | Train | Valid | Test | Total |
|---|---:|---:|---:|---:|
| Animal | 1,814 | 80 | 32 | 1,926 |
| Child | 1,280 | 31 | 19 | 1,330 |
| Face Masks | 1,143 | 80 | 15 | 1,238 |
| Gloves | 5,107 | 278 | 90 | 5,475 |
| Goggles | 3,415 | 189 | 90 | 3,694 |
| Hard Hat | 6,932 | 390 | 115 | 7,437 |
| No Face Mask | 4,499 | 280 | 101 | 4,880 |
| No Gloves | 4,540 | 328 | 121 | 4,989 |
| No Hard Hat | 680 | 56 | 22 | 758 |
| No Safety Attire | 1,828 | 87 | 33 | 1,948 |
| No Safety Boots | 1,752 | 95 | 57 | 1,904 |
| No Safety Vest | 3,174 | 160 | 58 | 3,392 |
| Pants | 3,914 | 207 | 46 | 4,167 |
| Persons | 11,031 | 488 | 147 | 11,666 |
| Safety Boots | 5,296 | 368 | 87 | 5,751 |
| Safety Vests | 5,463 | 315 | 85 | 5,863 |
| Soft Hat | 718 | 60 | 13 | 791 |

The logs state that class order was sourced from `data.yaml`. The table above preserves the class names and counts as logged; it does not independently reconstruct numeric class IDs.

## 3. Construction-PPE original Stage 2
- Run ID: `35471342526`
- Job ID: `105972754557`
- Source commit: `77d688b7d5d7408859c1bc118e569cc2b733773b`
- Official source: Ultralytics assets release v0.0.0 `construction-ppe.zip`.
- Downloaded source archive size: 178,415,813 bytes.
- Downloaded source archive SHA-256: `bef8dcb599aa4e9d9f5e602cb6fa7143d3c84d7f6a0ff40463d7f2a4c2632ccc`.
- Official YAML pinned to upstream commit: `42044baf5eda3d52aa4bd7d8a098375d2c7fdad7`.
- Image counts: train 1,132; val 143; test 141; total 1,416.
- Instance counts: train 9,098; val 1,172; test 1,251; total 11,521.
- Every image was reported labeled; missing label files = 0 in each split.
- Core audit: issue_count 87; critical_issue_count 10; exit code 2.
- Explicit filename-derived cross-split video groups: 0; source-group exit code 0.
- dHash candidates: 76 total; 21 train↔val; 55 train↔test.
- dHash distance distribution: distance 0 = 4; 1 = 7; 2 = 9; 3 = 25; 4 = 31.
- Confirmed exact pairs in near-duplicate manifest: 0.
- Contact-sheet pages: 19.
- Annotation duplicate provenance groups: 1; logged as `train:raw_exact_duplicate` (one extra row).
- Near-identical same-class box issues: 0.
- Artifact upload: successful; 2,878 files; 361,007,963 bytes; artifact ID `10592549093`; ZIP SHA-256 `3e72aeb7f4201f17da05d12ccdd8fbd165fe9c88a6722d79e1358a94541c4d9c`.
- Final workflow conclusion: failure at final core audit gate (core exit code 2; source-group exit code 0).

### Construction-PPE class instance counts logged by split
| Class name | Train | Val | Test | Total |
|---|---:|---:|---:|---:|
| helmet | 1,341 | 201 | 192 | 1,734 |
| gloves | 1,146 | 136 | 163 | 1,445 |
| vest | 1,269 | 171 | 178 | 1,618 |
| boots | 1,235 | 151 | 211 | 1,597 |
| goggles | 419 | 47 | 52 | 518 |
| none | 651 | 81 | 65 | 797 |
| Person | 1,770 | 239 | 236 | 2,245 |
| no_helmet | 400 | 45 | 40 | 485 |
| no_goggle | 337 | 41 | 33 | 411 |
| no_gloves | 442 | 56 | 58 | 556 |
| no_boots | 88 | 4 | 23 | 115 |

## 4. Interpretation and limits
1. The Y-PPE Run #3 and Run #4 core dataset metrics are identical because both audit the same Roboflow Version-1 export; Run #4 adds the explicit filename-derived source-group check and near-box overlay stage.
2. Y-PPE Version 1 is augmentation-expanded (4,875 train images) and must not be conflated with the separate Version-2 source-level audit (1,625 train images) or the later clean Version-2 derivative.
3. Construction-PPE's 10 critical issues are consistent with the separate Stage 2 correction report's 10 orphan training-label files. The job log summary alone does not reproduce the filenames; use the existing audit/correction report for the recorded adjudication.
4. The 38 and 76 dHash candidates are review candidates, not automatic proof of leakage. The existing pair-level visual adjudication reports remain the decision records.
5. This log recovery does not restore original contact-sheet JPGs, pair-level CSVs, image manifests, issue JSON files, or the original ZIP bytes. It does not replace downloading and checksum-verifying reproduced artifacts after manual workflow dispatch.
6. No data, labels, split membership, model weights, predictions, training, or manuscript files were changed in this recovery step.

## 5. Next action
Launch the three `workflow_dispatch` runs using the exact-SHA recovery branches listed in [STAGE2_RERUN_DISPATCH_GUIDE_2026-12-09.md](STAGE2_RERUN_DISPATCH_GUIDE_2026-12-09.md). Once launched, verify each run's `head_sha`, retrieve the new ZIP, compare its internal outputs with these log-derived metrics, and record the new artifact ID and SHA-256. New ZIPs must be labelled **reproduced artifacts**, not original historical archives.


## 6. Numeric class-ID order cross-check from preserved source records
The log summaries print class names and state that the order was loaded from the actual `data.yaml`. The original Y-PPE `data.yaml` itself is not part of the expired artifact, but the repository's contemporaneous [Y-PPE v1 audit result](../stage2_data_audit/results/Y-PPE_v1_audit_2026-09-19.md) records the actual Version-1 order:
0 Animal; 1 Child; 2 Face Masks; 3 Gloves; 4 Goggles; 5 Hard Hat; 6 No Face Mask; 7 No Gloves; 8 No Hard Hat; 9 No Safety Attire; 10 No Safety Boots; 11 No Safety Vest; 12 Pants; 13 Persons; 14 Safety Boots; 15 Safety Vests; 16 Soft Hat.

The Construction-PPE order was independently re-read from the official YAML at the pinned Ultralytics commit `42044baf5eda3d52aa4bd7d8a098375d2c7fdad7`:
0 helmet; 1 gloves; 2 vest; 3 boots; 4 goggles; 5 none; 6 Person; 7 no_helmet; 8 no_goggle; 9 no_gloves; 10 no_boots.

These class orders are now supported by preserved repository records and the pinned upstream YAML, respectively. The final clean Y-PPE export still requires its own `data.yaml` re-verification before training, as required by the Stage 2 configuration.
