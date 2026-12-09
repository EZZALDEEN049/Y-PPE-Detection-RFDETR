# Stage 2 ↔ V06/V13 original-source ↔ Stage 12E exact-source crosswalk
**Date:** 9 December 2026  
**Branch:** `revision/stage12`  
**Status:** partial source-to-export crosswalk established using read-only annotation geometry; no split, label, model, or training changes.

## 1. Additional source evidence and scope boundaries

A separate original-source audit is available in the repository:
- Project: `softyyemen/altayyar-0oflt-lafos-qqauz`, Version 3 (created 19 September 2026), 2,327 images: Train 1,625 / Valid 468 / Test 234.
- The 21 November V06 audit processed Train and Valid only: 2,093 sources, 760,500 cross-split comparisons, zero equal raw SHA-256 pairs, zero equal EXIF-corrected RGB SHA-256 pairs, and 46 dHash pairs at Hamming distance ≤8. Test bytes were not accessed.
- The V06 queue records the original Source IDs and filenames. V13 (22 November) adds four named-site pairs, giving 50 source-pair records; 7 were classed as high automated same-frame candidates and 43 remained non-high/unresolved. No human source-family signoffs were added.
- V06/V13 are independent source-evidence records, **not** the missing September Stage 2 run #3/#4 ZIPs or ND contact sheets. V06 used Train↔Valid only, whereas Stage 2 reviewed all three splits. Its 46-pair set is not interchangeable with the 38 Stage 2 dHash candidates.

Relevant source records:
- `research/seer-ppe/SOURCE_ORIGINAL_FULL_AUDIT_2026-11-21_V01.md`
- `research/seer-ppe/SOURCE_FAMILY_REVIEW_QUEUE_2026-11-21_V06.json`
- `research/y-ppe-q1/Y_PPE_SEER_V13_SOURCE_OVERLAP_TRANSFER_2026-11-22.json`
- `cross_domain_reliability/stage2_data_audit/results/Y-PPE_v2_conservative_file_correction_manifest_2026-09-19.csv`
- `cross_domain_reliability/stage2_data_audit/results/Y-PPE_v2_clean_stage2_closure_2026-09-20.md`

The Stage 5 frozen h9_v2 bundle inspected locally has SHA-256 `dd8ce20f2650848133ce4323b00139684b0d4ac8b7db618e8df469244221cee9`; it contains 1,778 Y-PPE and 1,316 Construction-PPE images. The Stage 12E private similarity archive is separately checksum-verified (SHA-256 `e4b94571d47dafb2fb36aa8426210092bb0d045ea500a3a43493d6118ad93359`). These are different artifacts and different dataset stages.

## 2. Exact source-to-Stage 5 export correspondence by saved annotation geometry

For the rows below, the original Roboflow source annotation boxes were read with `annotations_get`. Their class names were mapped to the frozen 9-class ontology, source classes outside that ontology were omitted, and the resulting normalized YOLO rows were compared with the Stage 5 frozen label files. All listed matches have maximum absolute normalized-coordinate deviation ≤0.00040. This establishes **annotation-geometry correspondence**, not raw image-byte identity.

| Original Source ID | Original filename / split | Stage 5 frozen export file / split | Current Stage 12E component | Matched retained boxes | Max normalized deviation |
|---|---|---|---|---:|---:|
| `TBsuPnS1fL27ZV03VWqm` | `image_153-1-.jpg` / Valid | `image_153-1-_jpg.rf.7b1ae44805b6563b108c5dc606fa1e5c.jpg` / Y-PPE Valid | CD-09 | 8 | 0.0002813 |
| `TtoQYmBWwscJhG6wCeK9` | `image_153.jpg` / Train | `image_153_jpg.rf.9b3e660e4b34df94dcc12408744b1db3.jpg` / Y-PPE Train | none | 4 | 0.0003879 |
| `KyVAIRsbyvwqi0NdShr1` | `TimePhoto_٢٠٢٤١١٠٩_١٥٢٨٢٠.jpg` / Valid | `TimePhoto_-_-_jpg.rf.c3fb1444c724e16bac8803a84cd023d9.jpg` / Y-PPE Valid | none | 10 | 0.0003901 |
| `grt6fZBL0Z050Ov9p2Do` | `20.jpg` / Valid | `20_jpg.rf.7610adad809bd794aa1e32a1808c22c3.jpg` / Y-PPE Valid | SD-24 | 7 | 0.0003650 |
| `AmiD6dzDEWAVUi9qNeFl` | `19.jpg` / Train | `19_jpg.rf.d839f3d4c5b279702f567ae4dbbd296e.jpg` / Y-PPE Train | SD-24 | 7 | 0.0003900 |
| `jeB2NmucImurFBeFkyIz` | `d3febe75f2cb4cb5875ff430dcdb2b95.jpg` / Valid | `d3febe75f2cb4cb5875ff430dcdb2b95_jpg.rf.86474858e6ac90c8d93f9b80651655d6.jpg` / Y-PPE Valid | SD-25 | 1 | 0.0002813 |
| `Cvh5UIGM4gTaPhriIh4Y` | same basename / Train | `d3febe75f2cb4cb5875ff430dcdb2b95_jpg.rf.72cb471e6ee747fae426e65f94214ba4.jpg` / Y-PPE Train | SD-25 | 1 | 0.0002813 |
| `FSquN9Caaj56UBFJsU44` | `image_166.jpg` / Train | `image_166_jpg.rf.a53f45d2ab8cc3c527bcf1ac46873620.jpg` / Y-PPE Train | CD-01 | 8 | 0.0003594 |
| `ZihgdSDzUxIyCGxW1y2d` | `image_166.jpg` / Train | `image_166_jpg.rf.095726c2e8394111921cec9280583a71.jpg` / Y-PPE Train | CD-01 | 5 | 0.0003854 |
| `ZyQvbdPdlVkXiVfmEP6o` | `image_168.jpg` / Train | `image_168_jpg.rf.ea764014a2278d057b89116b90e123fc.jpg` / Y-PPE Train | CD-01 | 8 | 0.0003594 |

### Two important filename-collision resolutions

**image_153:** V13's high automated candidate is Valid Source ID `TBsu...` versus Train Source ID `zDkY0VBVHxe1BRvK4FZO` (dHash 1, SSIM 0.98378, 771 ORB inliers). The current Stage 5 same-basename Train export `image_153...9b3e...` does **not** map to `zDk...`; its four retained 9-class boxes match the different Train Source ID `TtoQ...` (830×1390). The `zDk...` source geometry has no exact 9-class annotation-geometry match anywhere in the 1,778-image Stage 5 Y-PPE label set. The historical correction export suffix `ec39...` is not authenticated to `zDk...`. Therefore the V13 high pair is **not** a confirmed Train↔Valid pair in the current Stage 5 h9_v2 bundle. CD-09 contains the Valid endpoint only; do not use the current same-basename Train `TtoQ...` as its counterpart.

**TimePhoto:** Valid Source ID `KyVA...` maps to Stage 5 Validation export `c3fb...` (10/10 retained 9-class boxes match). Train Source ID `6VoOPkvjtr3SefLzUwD3` (`TimePhoto_٢٠٢٤١١٠٩_١٥٢٨١٩.jpg`) has no exact 9-class annotation-geometry match among the 20 Stage 5 Y-PPE Train TimePhoto label files. The correction-manifest Train suffix `bfbcc...` is not present in the Stage 5 bundle. The pair remains one-sided in the current export; do not claim a complete crosswalk or source-family closure.

## 3. V06/V13 source-pair links to current SD/CD components

| Original source pair | V06 dHash | V13 SSIM / ORB inliers | Current Stage 12E component | Interpretation |
|---|---:|---:|---|---|
| `20.jpg` (grt6...) ↔ `19.jpg` (Ami...) | 8 | 0.19662 / 234 | SD-24 | Both Source IDs map by annotation geometry to the exact SD-24 Train/Valid files. pHash distance is 4. Cross-split source-family candidate; low SSIM means not a same-frame finding. Human review required. |
| `d3febe...` (jeB2...) ↔ `d3febe...` (Cvh5...) | 8 | 0.90125 / 26 | SD-25 | Both Source IDs map to the exact SD-25 Train/Valid files. pHash distance is 6. Stronger same-image/derivative candidate, but raw-byte and RGB equality are false; human review required. |
| `image_153-1-` (TBsu...) ↔ `image_168` (ZyQv...) | 5 | 0.81904 / 251 | CD-09 ↔ CD-01 | Exact source-to-export annotation mapping places the endpoints in different cross-domain components. Stage12E pHash distance is 14. Keep components separate; record as a weak inter-component review link. |
| `image_153-1-` (TBsu...) ↔ `image_166` (FSqu...) | 8 | 0.84194 / 340 | CD-09 ↔ CD-01 | Source IDs map to the CD-09 and CD-01 endpoints. No pHash pair ≤14 was recorded for this exact export pair. Review link only. |
| `image_153-1-` (TBsu...) ↔ `image_166` (Zihgd...) | 8 | 0.83983 / 345 | CD-09 ↔ CD-01 | Second same-basename Source ID maps to a separate CD-01 export. No pHash pair ≤14 was recorded for this exact export pair. Review link only. |

These V06/V13 links do not authorize merging SD/CD components. The V06/V13 metrics are automated similarity evidence, not human source-family signoff.

## 4. Group-level correspondence to historical Stage 2 decisions

The original ND pair-level manifest and contact sheets are still unavailable, so individual ND IDs cannot be assigned to most source pairs. Two **group-level** correspondences are supported by exact filenames, split pattern and the historical adjudication narrative:

1. **Y-PPE correction component 1 — sandal source group:** test `images25` retained, train `10-kv165-kavsun-brown-original-imagafu3jwrkxact2` excluded, validation `images13` excluded. V06/V13 also records the `images13` ↔ `10-kv...` pair (dHash 0, SSIM 0.94934, 509 ORB inliers). The Stage 2 visual adjudication report describes the same sandal photograph across Train/Valid/Test as ND001/ND020/ND038. Thus component 1 corresponds at **group level** to that three-ND cluster; the exact ND-to-pair row mapping is not recovered.
2. **Y-PPE correction component 3 — Sapi-7 video group:** the correction manifest spans 2 Test, 5 Train and 4 Validation frames, retaining Test and excluding lower-priority Train/Valid frames. V06/V13 records `Sapi 7_mp4-223` ↔ `Sapi 7_mp4-224` (dHash 0, SSIM 0.88008, 342 ORB inliers). The Stage 2 adjudication describes Sapi-7 temporal leakage as ND005 (Train↔Valid) and ND022 (Train↔Test). This is a group-level correspondence to ND005/ND022, not a recovered one-to-one ND mapping.

Other V06/V13 pairs at dHash ≤4 map to Stage 2 correction components 2, 5, 6, 7, 10, 11, 12 and 13 by filename pair; however, the correction manifest uses component IDs, not ND IDs. The exact ND pair IDs for these rows remain unknown. TimePhoto is a possible sanitized-name correspondence to correction component 4, but the Train export/source-ID mapping is not authenticated. The pairs `safety gloves (12)/(33)` and `h55/h52` have no direct correction-manifest row. Absence from that manifest is not proof of a false-positive decision.

## 5. Scientific and procedural decision

- The September Y-PPE v2 clean closure remains the authoritative Stage 2 integrity result for that derivative: 39 non-test source exclusions, 68 exact duplicate annotation rows removed, one near-box duplicate row removed, critical integrity issues 0, and seven residual dHash candidates retained as previously adjudicated false positives. This does not certify source independence for later h9_v2 derivatives.
- The V06/V13 audit is Train↔Valid only. Its zero byte/RGB duplicates does not contradict the separate Stage 2 v1 exact Train↔Test `ppe_0466` duplicate, because Test was not accessed in V06.
- SD-24 and SD-25 are confirmed current components with source-level crosswalks; they remain human-review candidates, not proven same-source events.
- CD-01/CD-09 have weak historical candidate links; do not merge them without independent review.
- The image_153 and TimePhoto examples show why normalized filename matching alone is unsafe: same basenames can refer to different Roboflow Source IDs.
- No human source-family verdict was added. No images, labels, split membership, model weights, training runs, inference outputs, or manuscript text were changed.

## 6. Remaining blockers
1. Recover the original September Stage 2 ND manifests/contact sheets or regenerate them at the exact original source commits; preserve regenerated outputs as reproduced artifacts.
2. Recover exact ND pair IDs and source-file mappings; the V06/V13 source IDs do not replace them.
3. Conduct independent human review of SD-24, SD-25, CD-01/CD-09 bridges, TimePhoto and other high/medium candidates.
4. Reconcile any proposed source-family exclusions against the frozen h9_v2 membership before amending the protocol.
5. Do not retrain until a prespecified protocol amendment is supported by confirmed source-group or annotation changes.
