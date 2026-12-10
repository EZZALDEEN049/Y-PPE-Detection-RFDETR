# G03 — Batch 18: fifteen positive-only target judgments and original-label verification
Date 2026-12-10. Executed 15 new unique images. No training, inference, dataset changes or manuscript editing.

## Pre-execution and methods
Branch identical to checkpoint 9e43cbbcb42c47157ac64acf406a073be33c8246; restricted Drive folder latest semantic archive Batch17. No earlier Batch18 found in checked sources; unavailable historical chats cannot be exhaustively searched. Reopened Batch17 ZIP and checked SHA256/CRC; rechecked the previously reassembled frozen archive (262777058 bytes, SHA256 dd8ce20f2650848133ce4323b00139684b0d4ac8b7db618e8df469244221cee9, CRC passed), admin key, review packet and source-similarity v02 against recorded hashes. Used Batch17 remaining_after.csv: 116 distinct unused IDs, all positive-only and members of original 486-ID key. Selected two unused images per negative class in C and three per class in Y, processing sorted domains and classes no_boots/no_gloves/no_helmet in order by ascending SHA256 UTF-8 "20261210|batch18-positive|{dataset}|{class}|{audit_id}", excluding already selected IDs. One original class-matching box per image chosen by ascending SHA256 "20261210|batch18-box|{audit_id}|{zero_based_row_index}". Actual C train/val/test 5/1/0, Y 6/1/2. Selection is not representative or split balanced. No model outcomes used. All 15 original image/label pairs matched frozen manifest hashes and packet raw bytes matched original images. Parsed 117 label rows (C43/Y74); all structurally valid with finite normalized coordinates, integer class IDs 0–8, positive dimensions and boundary tolerance 1e-6; zero exact numeric duplicates and zero same-class IoU>=0.50 pairs. All EXIF orientation values 1. Directly viewed 15 full-image and raw/highlighted crop panels. No independent human reviewer or blinding.

## Results
| Domain | Target judgments | Compatible | Uncertain | Suspected localization |
|---|---:|---:|---:|---:|
| C |6|1|1|4|
| Y |9|7|2|0|
| Total |15|8|3|4|

| Class | Compatible | Uncertain | Suspected localization |
|---|---:|---:|---:|
| no_boots |3|1|1|
| no_gloves |2|1|2|
| no_helmet |3|1|1|

C no_boots suspected localization: box covers sock/shin and dirt just above athletic shoe and excludes most of visible shoe. Two C no_gloves suspected localization boxes span forearm and background or shirt above visible hands, excluding most hand region. C no_helmet suspected localization covers forehead/eyes/lateral background and excludes much crown (annotation-region convention unresolved). C cropped footwear image uncertain (extent and protection type unresolved); cap/crown target compatible. Y two small distant targets (hand and head) uncertain despite enlargement; visible bare feet/open sandals, bare hands and crown regions otherwise compatible. Several nonconstruction and stock/product-style contexts observed; no occupational noncompliance, PPE certification or image-license determination inferred. No confirmed annotation errors or causal model failure claims. No new completeness or source-pair endpoint evaluated.

## Cumulative
385/486 unique screened (79.2181%, 79.22%); 101 unused, all positive-only. C remaining 17 train, Y remaining 41 train/29 val/14 test. C remaining no_boots member=1, no_gloves=7, no_helmet=9. Y membership includes two multi-class records. 224 target judgments (142 compatible, 40 uncertain, 42 suspected localization). Unconditioned 166/180 unchanged, 14 different-endpoint observations pending on previously screened images. Negative omission candidate images C23/Y1 unchanged. Batches8–18 original image/label checks 144/144, 824 rows, zero invalid or exact duplicate rows; 10 same-class IoU>=.50 pairs across five images and five >=.75 across three, unchanged. Qualified human validation and source authentication pending; priority 99-image packet predates Batch14–18. G03 OPEN, R1.2/R2.3 partial. Exploratory observations do not estimate population prevalence or demonstrate semantic equivalence.

## Preservation
Restricted ZIP Stage12E_PRIVATE_semantic_batch18_evidence_2026-12-10.zip, 2102084 bytes, 39 members, SHA256 79c693db0e15762a6f030933d2567bffa7cca4aa0ed3e7cfe9bd850d72d9b1b4. Local CRC passed, remote metadata size/SHA256/intended parent/shared=false owner-only matched. Contains 15 original label files, 15 visual panels, deterministic selection, actual observations, remaining-before/after membership, row/overlap verification, captured executed notebook cells and status (not independent replay). No private image IDs, labels or pixels published. Next Batch19 from 101 unused positive-only IDs; C no_boots only one remains, cap allocation without repetition; preserve endpoint distinctions. No new training, inference, data or manuscript changes.