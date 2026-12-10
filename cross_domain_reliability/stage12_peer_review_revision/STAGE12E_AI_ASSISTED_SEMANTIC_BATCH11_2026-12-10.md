# G03 — Batch 11 exploratory AI-assisted semantic screening
Date 2026-12-10. Executed 12 new image screens. No training, inference, label changes or manuscript editing.

## Pre-execution and methods
Branch was identical to checkpoint commit eec624e25fc0e0c4f4f37468595ac8eead3b5b13; latest restricted annotation-audit archive was Batch 10. No Batch 11 found in checked sources; inaccessible chats not exhaustively searchable. Verified Batch10, original review packet, and source-similarity v02 SHA256 and ZIP CRC. Read 209 unique remaining IDs, subset of 486-member key. Selected two unused unconditioned IDs per dataset/split by ascending SHA256 of UTF-8 "20261210|batch11-unconditioned|{dataset}|{split}|{audit_id}". All 12 raw image hashes matched the archived frozen manifest. Inspected all 12 paired raw/overlay panels at 640px display resolution. Original label text rows not reopened, no independent human review or blinding. No model outcomes used for selection.

## New observations
| Domain | New images | Possible negative-state omission | No clear omission | Uncertain | Not assessable |
|---|---:|---:|---:|---:|---:|
| Y-PPE |6|1|2|0|3|
| Construction-PPE |6|2|3|1|0|

Y-PPE: one image apparently presenting jeans and low-cut footwear shows visible bare hands without displayed hand-state boxes. This is a context-dependent no_gloves candidate, not evidence of occupational noncompliance. Footwear annotated boots has ambiguous protective type. Three product-only images lack assessable worn states. Construction-PPE: one PPE-clad indoor person with apparently bare hands lacking displayed hand-state boxes (no_gloves); one posed person wearing a baseball-style cap without helmet/no_helmet boxes (no_helmet), context-dependent. A visible glove also lacks a displayed positive glove box in the latter image, recorded separately and not counted as a negative-state omission. One multi-person test image has obscured/small hands, marked uncertain. No-clear-omission screens do not establish completeness. No confirmed missing instances or population prevalence estimates.

## Source/scene evidence
Three C images (two train, one test) show similar rooftop setting and PPE appearance. Three pair distances from archived pHash: train/test 28, train/train 22, test/train 20; all absent from prior 2801 <=14 pair rows and 107 test-relevant pair rows. One train image is already in SD-11, test image in SD-08, other train image outside strict components. Thus new pairwise visual leads connecting existing components and an outside member, not three wholly new independent source groups, nor authenticated leakage. Do not merge components or alter existing sensitivity masks without evidence and protocol decision. No identity claim.

## Cumulative
289/486 unique images screened (59.4650%, rounded 59.47%); 197 unused (52 with unconditioned membership, 145 positive-only). 180 existing target judgments unchanged (117 compatible, 34 uncertain, 29 possible localization). 114 unconditioned screens, 57/domain. Cumulative candidate omission images C=19, Y=1 (context-dependent). Separate state and footwear ambiguity flags preserved. Remaining unconditioned endpoints 66 (52 unused plus 14 already viewed under distinct target endpoint); not equivalent to number of all-box annotations. No independent human validation, established semantic equivalence, causal effects or source-disjoint inference. R1.2/R2.3 remain partial; G03 OPEN.

## Preservation
Private ZIP Stage12E_PRIVATE_semantic_batch11_evidence_2026-12-10.zip, 3020990 bytes, SHA256 cc34f6c8aa1d3abb563f38e035dd935e165a6e63e054312ab9f26189994d2820, 22 entries: selection, observations, image hash checks, 12 panels, source pair flags, remaining-before/after keys, code, status and README. Uploaded to restricted university Drive; listed shared=false, downloaded readback matched SHA256/CRC. No private IDs/images published. Batch12 next from 197 unused IDs; no repeated screen, training, inference, changes to frozen data or manuscript. Original label-row and qualified reviewer verification remain pending.