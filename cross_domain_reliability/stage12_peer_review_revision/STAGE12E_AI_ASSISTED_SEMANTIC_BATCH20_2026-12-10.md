# G03 — Batch 20: fifteen positive-only target judgments and original-label verification
Date 2026-12-10. Executed 15 new unique images. No training, inference, dataset modification or manuscript editing.

## Pre-execution and methods
Revision branch identical to checkpoint 7f9036632c4303f3b902b9bf52a9ad8b3e81e414; latest restricted Drive semantic archive Batch19. No previous Batch20 in checked sources; inaccessible historical conversations cannot be exhaustively searched. Verified Batch19 evidence ZIP SHA256 f5d5e8120b8dfcdadb80f8e3b7d52a13cb97ba89c8f5cbef8f64c6535a2871c2 and CRC. Verified frozen Stage5 reassembled archive size 262777058 and SHA256 dd8ce20f2650848133ce4323b00139684b0d4ac8b7db618e8df469244221cee9 and CRC; admin key, private review packet and source-similarity v02 SHA256 checked against recorded values. Used exact Batch19 remaining_after.csv: 86 distinct unused positive-only IDs within original 486-member key.
C no_boots membership exhausted; allocated C 0 no_boots/3 no_gloves/3 no_helmet and Y three per negative class. Sorted domains and classes no_boots/no_gloves/no_helmet in order, ascending SHA256 UTF-8 "20261210|batch20-positive|{dataset}|{class}|{audit_id}", excluding previously selected IDs. Selected one original class-matching box per image by ascending SHA256 "20261210|batch20-box|{audit_id}|{zero_based_row_index}". Actual C train=6; Y train/val/test 6/2/1. Not representative or split-balanced; no model outcomes used. All 15 image/label pairs matched frozen manifest SHA256 and packet raw bytes matched original images. Parsed 133 original YOLO rows (C29/Y104), all structurally valid (finite values, integer class IDs 0–8, positive dimensions, normalized boundaries tolerance 1e-6), zero exact numeric duplicates and zero same-class IoU>=0.50 pairs. EXIF orientation all 1. Directly viewed all 15 full-image/highlighted box and raw/highlighted crop panels. No independent human reviewer or blinding.

## Results
| Domain | Targets | Compatible | Uncertain | Suspected localization |
|---|---:|---:|---:|---:|
| C |6|0|0|6|
| Y |9|5|4|0|
| Total |15|5|4|6|

| Class | Compatible | Uncertain | Suspected localization |
|---|---:|---:|---:|
| no_boots |1|2|0|
| no_gloves |2|1|3|
| no_helmet |2|1|3|

C hand targets: one box spans microphone/shirt and upper part of bare hand, excluding most of palm/wrist; one mainly covers trousers, excluding substantial hand; one covers upper arm/biceps rather than hands. C head targets: one spans face and instrument while excluding upper crown; one covers right portion of non-hard-hat cap and wall, omitting substantial cap/crown; one covers lower head/face/neck excluding upper crown/hair. Annotation-region convention unresolved. Y uncertain: unworn slide sandal in product-only scene (object versus worn state); small shoe/leg target (protection type/extent unresolved); orange/red hand near tablet (lighting versus covering unresolved); very small distant head (hair versus headwear unclear). Five Y targets visually compatible, including foot in open sandal, two hands and two crown regions. Nonconstruction scenes and stock watermark observed; no occupational noncompliance, PPE certification, image-license determination or causal attribution. These are exploratory findings, not adjudicated errors. No new completeness or source-pair endpoint evaluated.

## Cumulative
415/486 distinct images screened (85.39%), 71 unused all positive-only. C five train (2 no_gloves, 3 no_helmet); Y 66 (31 train/24 val/11 test; 16 no_boots, 31 no_gloves, 19 no_helmet; remaining membership exclusive). 254 target judgments (157 compatible, 44 uncertain, 53 suspected localization). Completeness 166/180 unchanged; 14 separate endpoint observations pending on previously screened target images; negative omission candidates C23/Y1 unchanged. Batches8–20 direct original image/label checks 174/174, 1012 rows, zero invalid or exact numeric duplicate rows; ten same-class IoU>=.50 pairs across five images, five >=.75 across three, unchanged. Human ratings unavailable; source authentication unresolved. Priority 99-image packet predates Batch14–20. G03 OPEN; R1.2/R2.3 partial. No population prevalence estimates.

## Preservation
Restricted ZIP Stage12E_PRIVATE_semantic_batch20_evidence_2026-12-10.zip, 1854336 bytes, 39 entries, SHA256 83bee6c29473b57da02746bf1091473c564ad863719337ed0af3691d8f300464. Local CRC passed. Drive metadata SHA256, size, intended parent, shared=false and owner-only permissions matched. Contains 15 original label files, 15 panels, deterministic selection, actual observations, remaining-before/after lists, structural checks, status and captured code (not independent replay). No private identifiers, images or label rows published. Next Batch21 from 71 unused IDs: all five C plus ten Y if 15-image allocation retained; explicitly document allocation and no repeat. No training, inference, dataset or manuscript changes.