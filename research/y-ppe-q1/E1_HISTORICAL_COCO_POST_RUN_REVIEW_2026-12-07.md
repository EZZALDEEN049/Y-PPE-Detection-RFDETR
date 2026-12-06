# E1 post-run review — 2026-12-07

## Execution and evidence chain
GitHub Actions run 47711266087, job 146277238446, conclusion success. Checkout, Python environment, dependency installation, synthetic test, historical retrieval/audit and artifact upload all succeeded. Artifact 16013471046 (2086 bytes) was downloaded through the GitHub connector and opened locally; it contained one report.json with valid ZIP CRC. Artifact ZIP SHA-256: 13b21fd3296611e555f05da708543e4fb07f40d6cfa2ed315d6ffa1c77403f4f. Report JSON SHA-256: 718dc504ab14f1020cae6945e73d3887bdbb5ee0a9d3edd3cb16a27ea86e269a. Report was preserved as E1_HISTORICAL_COCO_AUDIT_RUN_47711266087.json; after correction of RF class-count key ordering (no numeric changes), repository blob 25c283675380ef0365011db6c7901856a48afca2 exactly equals the original downloaded JSON Git blob hash, commit a42640901b426dfa0d378d98658268739386a032. Raw historical ZIPs were inspected on the runner, not downloaded to this local environment or committed. No API key or signed link stored.

## Historical generated COCO findings
| Target | Archive bytes | SHA-256 |
|---|---:|---|
| MASTER YOLOv11m v1 | 329326929 | f07e4ac3651a96ab54eabe968bcc397157a6e3c86bd7d0e1f7fe8ecb03e22eb0 |
| SoftyYemen RF-DETR Small v2 | 329523979 | d0cce7cc974314b40f444734e4d4ce911950d2f416a64e869fec335f83cccc91 |

Both version IDs match requested targets; COCO format and ZIP CRC pass; both have 5584 ZIP members. Each has 4875 Train, 468 Validation, 234 Test images. All reported per-class counts independently sum to their reported annotation totals. Seventeen used classes; an unused objects category is declared in both. Train annotations YOLO 62586 vs RF 62353 (difference 233); Validation 3492 and Test 1131 each. No unknown used class, dimension mismatch, nonpositive box, or unreferenced supported image file reported. Train boundary flags (strict >1e-6 pixels) 107 and 110; magnitude and cause not evaluated. Two within-Train duplicate byte/RGB excess images in each archive; none in Validation or Test.

## Parity and leakage
Per-split multisets of image SHA-256, decoded RGB SHA-256 and RGB plus sorted annotation tuples (class name, bbox, iscrowd, segmentation; IDs/other metadata ignored) all agree for Validation 468/468 and Test 234/234. Train matches only 1625/4875 multiplicities (33.3333%); 3250 left-only and 3250 right-only each under all three signatures. This is consistent with different generated augmentation realizations but does not authenticate augmentation lineage or prove the matched records are precisely the original source images. Both archives contain one distinct common byte hash and one distinct common decoded RGB hash across Train/Test; this establishes exact cross-split content overlap in each retrieved export. No assertion that the overlap is the same file across both archives or that it is ppe_0466; individual hashes/filenames were not output by audit v1. Train/Validation and Validation/Test exact overlap counts zero do not establish source-family independence.

## Independent-style internal verdict
- C1 historical export retrieval/CRC/hashing COMPLETE for newly retrieved historical-version exports. Remaining limitation: no contemporaneous training-time archive digest/manifest to prove those bytes were exactly consumed by the original runs.
- C2 confirmed exact Train/Test content overlap in both exports, current video source-name groups and unresolved near-duplicate/source-family evidence; E1 FAILS independence gate. No scoring eligibility.
- C3 generated training data are not identical between architectures; no controlled attribution of performance to architecture. E2 not initiated.
- M1 three correction-manifest mappings unresolved at exact export-to-ID level; V15 one prior technical mapping.
- M2 native correction candidate manifest complete: 65 exact geometric excess rows and 3 near pairs, none applied; near pairs need visual adjudication; scope distinct from historical export.
- M3 historical geometry flags need magnitude audit; class semantic completeness and acquisition-group independence remain open. Audit v1 outputs aggregate counts, not per-image identity/lineage manifests.
- ED: distinguish generated historical exports, native source records and clean derivative; label parity is only defined tuple parity, not all COCO metadata.
- No original data edited, no new training or inference. E1 NOT PASSED; E2/E3 HOLD. No change to prior weighted administrative progress estimate.

## Next required actions
Extend historical audit to emit approved minimal per-image hashes/identifiers for cross-split exact duplicate groups, check identity against the previous correction manifest and audit augmentation/source lineage and near-duplicates. Quantify boundary excess and reconcile source groups. Freeze a separate clean derivative only with explicit documented protocol amendment and independent adjudication; preserve originals and protected Test. Do not treat identical held-out sets as proof of independence, and do not reuse historical model metrics as controlled architecture-comparison evidence. Re-review before E2.
