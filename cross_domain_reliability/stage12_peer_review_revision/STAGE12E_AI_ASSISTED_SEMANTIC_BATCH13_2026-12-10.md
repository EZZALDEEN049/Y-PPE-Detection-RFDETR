# G03 — Batch 13 exploratory AI-assisted semantic screening
Date 2026-12-10. Twelve new image screens executed. No training, inference, data changes or manuscript editing.

## Pre-execution and methods
Revision branch identical to checkpoint a8584be16b378dd2b695b1a62ce02801d2de3978; latest restricted Drive semantic archive Batch 12. No Batch 13 found in checked sources; unavailable chats cannot be exhaustively searched. Verified Batch12, original review packet and source similarity v02 SHA256 and ZIP CRC. Read 185 unique unused IDs, subset of original 486-member key. Selected two unused unconditioned IDs per dataset/split by ascending SHA256 of UTF-8 "20261210|batch13-unconditioned|{dataset}|{split}|{audit_id}". All 12 raw image hashes matched frozen archived manifest. Directly inspected all 12 raw/archived-overlay panels at up to 640px display size. Original label rows not reopened; no independent human review or blinding.

## Results
| Domain | New images | Possible negative-state omission | No clear omission | Uncertain | Not assessable |
|---|---:|---:|---:|---:|---:|
| Y-PPE |6|0|4|1|1|
| Construction-PPE |6|0|5|1|0|

Y worker partly obscured by stonework has uncertain hand/foot state; glove and one boots box displayed. Y product-only glove display lacks assessable worn state. C rotated/noisy image has unclear glove/bare-hand status and no displayed hand-state box, flagged uncertain rather than candidate omission. Another C image has athletic-style footwear labeled boots, protective type ambiguous. Two Y close-ups (bare foot annotated no_boots and portrait annotated no_helmet) illustrate negative-state labels outside evident occupational work. No-clear-omission means no clear missing negative-state label in assessable visible regions, not confirmed whole-image completeness. No new candidate omissions counted; all ambiguity retained.

## Source/scene leads
Five C images (two train, two validation, one test) show similar PPE appearance and tiled setting; four have stronger rooftop/context cues, fifth is weaker (rotated noisy tiled scene). Computed all ten archived pHash pair distances, range 20–30; all absent from 2801 <=14 prior pairs and 107 test-relevant pair rows. One validation image already belongs to SD-14; other four outside strict component membership. Six stronger and four weaker pair leads are not ten independent source groups or authenticated source identity. No leakage verdict. No change to components, masks or frozen benchmark.

## Cumulative
313/486 unique screened (64.4033%, rounded 64.40%); 173 unused (28 unconditioned members, 145 positive-only). Existing target observations 180 unchanged (117 compatible, 34 uncertain, 29 suspected localization). Unconditioned screens 138, 69/domain. Cumulative possible negative-state omission images C=20, Y=1 unchanged; descriptive not comparative prevalence. Remaining full unconditioned endpoints 42 (28 unused IDs plus 14 previously screened for distinct target endpoint). Remaining unused unconditioned strata C train/val/test 6/3/2 and Y 7/5/5. R1.2/R2.3 partial; G03 OPEN. Original label verification, qualified human assessment and source authentication pending.

## Preservation
Private ZIP Stage12E_PRIVATE_semantic_batch13_evidence_2026-12-10.zip, 3263447 bytes, SHA256 ecdf19ca9ed7c7cd8a1db882f7ba8f988cb0fbcf59102d7408e6d70fe8ce066e, 22 entries: deterministic scripts, selection, observations, 12 panels, image hash checks, scene pair flags, remaining-before/after, status and README. Uploaded to restricted university Drive; metadata shared=false; raw readback size, SHA256 and ZIP CRC verified. No private sample IDs or pixels published. Batch14 next from 173 unused IDs. No re-screening, training, inference or manuscript edits.