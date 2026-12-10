# G03 — Batch 17: fifteen positive-only target judgments with original label verification
Date 2026-12-10. Executed 15 new unique images, as requested. No training, inference, dataset modification or manuscript editing.

## Pre-execution and provenance
Revision branch identical to checkpoint 956c5ddcdaaafe6b80d240ef7ed9dfac4946255a; latest restricted Drive screening archive Batch16. No prior Batch17 in checked sources; unavailable chats cannot be exhaustively searched. Batch16 ZIP SHA256 and CRC matched; admin key, review packet and source-similarity v02 hashes matched. The prior local assembled frozen ZIP was truncated (237043712 bytes, SHA256 5592bb2a3b38043c85f2277f7e648d1eddf74b0dd9041bb0de5a14c870921c2f) and excluded. Reassembled three intact original parts (94371840/94371840/74033378 bytes) into a new 262777058-byte archive, SHA256 dd8ce20f2650848133ce4323b00139684b0d4ac8b7db618e8df469244221cee9, matching historical fingerprint; CRC passed, 6193 members. Read Batch16 remaining_after.csv: 131 unique IDs, all positive-only, subset of original 486-member key.

## Selection and execution
Selected two unused images per negative class in C (6 total), three per negative class in Y (9 total), reflecting remaining unequal domain support and preserving sparse C no_boots membership. Processed sorted domains and no_boots/no_gloves/no_helmet in that order, ascending SHA256 UTF-8 "20261210|batch17-positive|{dataset}|{class}|{audit_id}", excluding already selected IDs. One class-matching original box per image selected by ascending SHA256 "20261210|batch17-box|{audit_id}|{zero_based_row_index}". Actual split selection C train=6; Y train=4, val=5. Not representative or split balanced; no model outcomes used. All 15 original image/label pairs matched frozen manifest hashes and packet raw bytes matched original images. Parsed 105 original YOLO rows (C56/Y49), all structurally valid with normalized bounds tolerance 1e-6, integer class IDs 0–8, finite coordinates and positive dimensions. Zero exact numeric duplicate rows, zero same-class IoU>=0.50 pairs. Direct visual inspection of 15 full-image/highlighted original-box crop panels and enlarged crop for the small uncertain head. No independent human reviewer or blinding.

## New observations
| Domain | Target judgments | Compatible | Uncertain | Suspected localization |
|---|---:|---:|---:|---:|
| C |6|1|0|5|
| Y |9|8|1|0|
| Total |15|9|1|5|

| Class | Compatible | Uncertain | Suspected localization |
|---|---:|---:|---:|
| no_boots |3|0|2|
| no_gloves |4|0|1|
| no_helmet |2|1|2|

C suspected localization: no_boots box covers garment/leg above visible footwear; another covers partial boot-like shoe/trouser/floor, protective type unresolved; no_gloves box mostly covers clothing and excludes most of hand; no_helmet box covers arm/shoulder/background instead of head; another excludes substantial crown while covering lower hair/face (target-region convention unresolved). C compatible bare hand gripping microphone stand. Nonconstruction contexts are present; no occupational noncompliance implied. Y compatible visible bare feet/open sandals, hands and hair/crown; one distant dark head target remains uncertain despite enlargement (normalized width .0265625, height .0234375). Neither structural validity nor these exploratory judgments prove correctness, source independence, safety certification, or causal model performance effects. No completeness endpoint evaluated and no new source-pair comparison executed.

## Cumulative
370/486 unique screened (76.13%), 116 unused, all positive-only (C train/val/test 22/1/0, Y 47/30/16). 209 target judgments: 134 compatible, 37 uncertain, 38 suspected localization. Unconditioned 166/180 unchanged (Y86/C80), 14 different-endpoint observations on previously viewed images remain. Negative omission candidate images C23/Y1 unchanged. Batches8–17 original-label checks 129/129, 707 rows, zero invalid or exact duplicate rows; 10 same-class pairs IoU>=.50 across five images and five >=.75 across three, unchanged. Human ratings still pending; source identity unresolved; priority 99-image packet predates Batch14–17. No population prevalence estimate or confirmed annotation errors. G03 OPEN, R1.2/R2.3 partial.

## Preservation and next
Restricted ZIP Stage12E_PRIVATE_semantic_batch17_evidence_2026-12-10.zip, 2622986 bytes, 39 members, SHA256 8b7ecd867f6fe3e9a0513192bf4b14a8b1a0059f69ac007bf40a3f7e3761d028. Local CRC passed; Drive metadata size, SHA256, intended parent, shared=false and owner-only permission matched. Includes 15 original label files, 15 panels, selection, remaining lists, structural/overlap checks, actual target observations, captured code and status. Code captured from executed notebook, not separate independent replay. No private identifiers, labels or images published in GitHub. Next Batch18 from 116 unused positive-only IDs; cap per class to remaining support (C no_boots only two exclusive plus one multi-class member), document allocation, avoid repeated IDs. No training, inference, dataset or manuscript changes.