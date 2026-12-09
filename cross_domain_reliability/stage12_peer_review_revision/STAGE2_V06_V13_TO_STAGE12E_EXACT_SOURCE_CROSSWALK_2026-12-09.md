# Aggregate Stage 2 ↔ V06/V13 ↔ Stage 12E source crosswalk
**Date:** 9 December 2026  
**Status:** aggregate crosswalk recorded; sample-level identifiers and source keys are retained only in the restricted evidence record.

## Scope
The separate V06/V13 source audit covers the original Y-PPE Train/Validation source roster (2,093 images; 760,500 comparisons), with 46 dHash candidates at Hamming distance ≤8. V13 adds four named-site pairs, for 50 pair records total; seven were classed as high automated same-frame candidates and 43 remain non-high/unresolved. It is not the missing September Stage 2 ND archive and does not include Test.

## Aggregate source-to-export reconciliation
Read-only comparison of source annotations against the frozen Stage 5 h9_v2 label geometry established 10 source-to-export correspondences with maximum normalized-coordinate deviation ≤0.00040. The detailed Source IDs and filenames are intentionally not published in this repository; they are retained in the restricted Drive audit record.

The reconciliation:
- Confirms current component membership for SD-24 and SD-25 and selected members of CD-01/CD-09.
- Resolves one same-basename collision: the current Stage 5 export is a different source record from the historical high-similarity pair. The historical pair is therefore only partially represented in the current frozen derivative.
- Maps the Validation side of one timestamped capture pair, but not its Train counterpart.
- Does not establish raw byte or decoded-pixel identity for these source pairs.

## Component-level findings
| Current component(s) | V06/V13 evidence | Current interpretation |
|---|---|---|
| SD-24 | dHash 8; V13 SSIM 0.19662; 234 ORB inliers; current pHash distance 4 | Same-domain Train/Validation source/scene candidate; low SSIM means not a same-frame finding |
| SD-25 | dHash 8; V13 SSIM 0.90125; 26 ORB inliers; current pHash distance 6 | Stronger same-image/derivative candidate; no raw-byte or RGB equality |
| CD-09 ↔ CD-01 | Several historical dHash 5–8 links; current pHash evidence is weak/borderline | Inter-component review link only; do not merge without independent review |

Two group-level historical Stage 2 correspondences remain supported:
- The sandal source family represented by correction component 1 corresponds at group level to the historical ND001/ND020/ND038 cluster. The exact one-to-one ND pair mapping is not recovered.
- The Sapi-7 source-video group represented by correction component 3 corresponds at group level to ND005/ND022. The exact one-to-one ND pair mapping is not recovered.

Other correction components cannot be assigned exact ND IDs because the original ND pair-level manifest is still unavailable. V06/V13 pair IDs do not replace the original ND IDs.

## Interpretation
V06/V13 similarity metrics are automated evidence, not human source-family signoff. V06 covers Train/Validation only and cannot be used to contradict or replace the separate Stage 2 Train/Test findings. Stage 2 dHash, V06 dHash, and Stage 12E pHash/ORB/SSIM have different scopes and thresholds.

No source-family verdict, split edit, label edit, model change, or retraining decision is made by this aggregate crosswalk. Detailed source keys and the exact annotation-geometry crosswalk remain in the restricted Drive evidence record.
