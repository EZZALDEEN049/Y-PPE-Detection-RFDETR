# G03 — Batch 12 exploratory AI-assisted semantic screening
Date 2026-12-10. Twelve new image screens executed. No training, inference, dataset changes or manuscript editing.

## Pre-execution and method
The revision branch was identical to checkpoint commit 16d011ad1771cc18b41e78d6cd12a9192a5ea263 and the latest restricted Drive semantic archive was Batch 11. No Batch 12 found in checked sources; inaccessible chats cannot be exhaustively searched. Verified SHA256 and ZIP CRC of Batch11, original review packet and source-similarity v02 against prior fingerprints. Read 197 unique unused IDs, subset of original 486-member key. Deterministically selected two unused unconditioned IDs per dataset/split using ascending SHA256 of UTF-8 "20261210|batch12-unconditioned|{dataset}|{split}|{audit_id}". All 12 raw hashes matched archived frozen image manifest. Inspected all 12 raw/archived-overlay pairs at up to 640px display size. Original label rows not reopened; no independent human review or blinding.

## Observations
| Domain | New images | Possible negative-state omission | No clear omission | Uncertain | Not assessable |
|---|---:|---:|---:|---:|---:|
| Y-PPE |6|0|6|0|0|
| Construction-PPE |6|1|5|0|0|

One C test image has an apparently bare visible hand of a partially shown background person without displayed hand-state box; possible no_gloves omission, background-person annotation scope uncertain. Foreground gloves annotated. This is not an occupational noncompliance finding or confirmed missing instance. Separate observations: two footwear ambiguities (one Y, one C); one rotated C validation rooftop image displays overlapping same-class boxes around helmet, vest, gloves and footwear, not established exact duplicate rows. One Y stock-style image has a possible positive eyewear omission, excluded from negative-state counts. In one C speech/podium image, no_helmet and two no_gloves boxes displayed; one Y garment advertisement has two no_gloves boxes. These show negative-state annotations outside evident construction work, not by themselves labeling errors. No-clear-omission means no clear omission in assessable visible regions, not whole-image completeness. Cropped, distant and occluded regions remain unevaluable.

## Scene lead
Two C images, validation and test, visually resemble each other in rooftop tiles, parapet and PPE appearance. Archived pHash Hamming distance 24; pair absent from 2801 prior pairs <=14 and 107 test-relevant pairs, both images outside strict component membership. Possible shared setting only; source identity and leakage not authenticated. No changes to components, masks or benchmark.

## Cumulative
301/486 unique images screened (61.9342%, rounded 61.93%); 185 unused (40 unconditioned-member, 145 positive-only). Existing target observations 180 unchanged (117 compatible, 34 uncertain, 29 suspected localization). Unconditioned screens 126, 63/domain. Cumulative possible negative-state omission images C=20, Y=1; descriptive, not comparable population rates. Remaining full unconditioned endpoints 54 (40 unused IDs plus 14 previously viewed under distinct target endpoint). G03 OPEN; R1.2/R2.3 partial. No qualified independent human validation, original label-row confirmation, established semantic equivalence, source independence or causal effects.

## Preservation
Private archive Stage12E_PRIVATE_semantic_batch12_evidence_2026-12-10.zip, 3126060 bytes, SHA256 d090d35ada88bd0cd8e014435037e583f5bb22002863ea927313a116e2c937ca, 22 entries: deterministic preparation and record scripts, selection, observations, raw hash checks, 12 panels, scene pair flag, remaining-before/after, status and README. Uploaded to restricted university Drive; metadata shared=false; downloaded readback SHA256 and ZIP CRC matched. No individual image IDs or pixels published in this report. Next Batch13 from 185 unused IDs. Remaining unconditioned strata C train/val/test 8/5/4; Y 9/7/7. No repeat screening, training, inference, data or manuscript changes.