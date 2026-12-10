# G03 — Batch 19: fifteen positive-only target judgments and original-label verification
Date 2026-12-10. Executed 15 new unique images, no training, inference, dataset modification or manuscript editing.

## Pre-execution and methods
Branch identical to checkpoint c6b02d0420ea1f0f9ece21dc63b1c5c946ac0f54; latest restricted Drive screening archive Batch18. No Batch19 found in checked sources; inaccessible historical chats cannot be exhaustively searched. Verified Batch18 ZIP SHA256/CRC and admin key, review packet and source-similarity v02 fingerprints. Prior local assembled frozen archive was truncated (221478912 bytes, SHA256 c9e7a1c93833e940092cf86054252f6fb2a6823a8f41560d13dd7ef4a987cd75); excluded it and reassembled the original parts (94371840/94371840/74033378 bytes), total 262777058 bytes, SHA256 dd8ce20f2650848133ce4323b00139684b0d4ac8b7db618e8df469244221cee9, historical fingerprint matched, CRC passed. Read Batch18 remaining_after.csv: 101 unique unused IDs, all positive-only, subset of original 486-member key.
Selected C 1 no_boots (all remaining membership), 2 no_gloves, 3 no_helmet; Y 3 per negative class. Shifted one C quota from exhausted footwear membership to head, maintaining six C/nine Y. Processed sorted domains and classes no_boots/no_gloves/no_helmet in order, ascending SHA256 UTF-8 "20261210|batch19-positive|{dataset}|{class}|{audit_id}", excluding previously selected IDs. Selected one original class-matching box per image by ascending SHA256 "20261210|batch19-box|{audit_id}|{zero_based_row_index}". Actual C train=6; Y train/val/test 4/3/2. Not representative or split-balanced; no model outcomes used. All 15 original image/label pairs matched manifest hashes and packet raw bytes matched original images. Parsed 55 rows (C23/Y32), all structurally valid (finite normalized coordinates, integer IDs 0–8, positive dimensions, boundary tolerance 1e-6), zero exact numeric duplicates and zero same-class IoU>=0.50 pairs. EXIF orientation all 1. Directly inspected 15 full-image and raw/highlighted crop panels. No independent human reviewer or blinding.

## Results
| Domain | Targets | Compatible | Uncertain | Suspected localization |
|---|---:|---:|---:|---:|
| C |6|1|0|5|
| Y |9|9|0|0|
| Total |15|10|0|5|

| Class | Compatible | Uncertain | Suspected localization |
|---|---:|---:|---:|
| no_boots |3|0|1|
| no_gloves |4|0|1|
| no_helmet |3|0|3|

C footwear box covers grass/lower leg and part of shoe, excluding substantial visible footwear (golf context); one hand box covers sleeve/forearm above visible bare hand, excluding hand; three head boxes cover lower head/face and background or shoulder while excluding all or part of upper crown. Head-region annotation convention remains unresolved. C bare hand gripping utensil compatible. Y visible feet in open sandals, bare hands, crown/hair without visible hard hats compatible with assessed regions. Nonconstruction contexts and a visible stock watermark observed; no occupational noncompliance, certification or license conclusion. These are exploratory flags, not adjudicated errors or causal model effects. No new completeness or source-pair assessment.

## Cumulative
400/486 distinct screened (82.30%); 86 unused all positive-only. C 11 train (5 no_gloves, 6 no_helmet, zero unused no_boots membership), Y 75 (37 train/26 val/12 test; one multi-class record). Target judgments 239 (152 compatible, 40 uncertain, 47 suspected localization); completeness 166/180 unchanged, 14 distinct-endpoint observations pending on previously viewed target images. Candidate negative omissions C23/Y1 unchanged. Batches8–19 targeted original-label checks 159/159, 879 rows, zero invalid or exact duplicate rows; ten same-class IoU>=.50 pairs across five images, five >=.75 across three, unchanged. No human validation, source authentication or population prevalence inference. Priority 99-image human packet predates Batch14–19. G03 OPEN, R1.2/R2.3 partial.

## Preservation
Restricted ZIP Stage12E_PRIVATE_semantic_batch19_evidence_2026-12-10.zip, 1588382 bytes, 39 entries, SHA256 f5d5e8120b8dfcdadb80f8e3b7d52a13cb97ba89c8f5cbef8f64c6535a2871c2. Local CRC passed; Drive metadata SHA256, size, intended parent, shared=false and owner-only matched. Contains 15 panels, original label bytes, actual observations, selection/remaining lists, structural checks, status and captured code (not independent replay). No private IDs, labels or images committed publicly. Next Batch20 from 86 unused IDs; C no_boots exhausted, select remaining C glove/head and Y classes with documented capped allocation. No training, inference, data or manuscript modifications.