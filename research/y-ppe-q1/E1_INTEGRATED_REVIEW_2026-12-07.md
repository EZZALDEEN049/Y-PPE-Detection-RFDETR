# E1 integrated internal peer review — 2026-12-07

## Decision
E1 **NOT PASSED**. Current RF-DETR basic geometry coverage is complete; historical provenance and cross-split independence are not established. E2/E3 remain on hold. The historical 48.75% project-management estimate is not recalculated; it is not a scientific validity score.

## Verified current RF-DETR annotation audit
| Split | Images | Boxes | Missing/invalid geometry | Boundary flags >1e-6 px | Boundary flags >1 px |
|---|---:|---:|---:|---:|---:|
| Train | 1625 | 11897 | 0 | 157 | 0 |
| Validation | 468 | 3492 | 0 | 45 | 0 |
| Test | 234 | 1131 | 0 | 18 | 0 |
| Total | 2327 | 16520 | 0 | 220 | 0 |

All 17 Train class totals reconcile exactly with the current roster report. Train and Validation maximum observed excess ~0.005 px. Test maximum was not recorded; all 18 flags <=1 px. No clipping or annotation edits. Full coverage refers only to recorded checks, not a semantic completeness or intra-image duplicate audit. Train pagination was re-read: seven page boundaries/counts matched, 1625 distinct IDs in re-read. No transactionally frozen per-ID geometry manifest.

## Cross-evidence reconciliation
Sources:
- E1_CURRENT_RF_CROSS_SPLIT_FILENAME_AUDIT_2026-12-07.json (54 candidate pairs, 11 geometry compared, zero exact geometry matches among those 11).
- Y_PPE_SEER_V13_SOURCE_OVERLAP_TRANSFER_2026-11-22.json (Train/Validation only).
- Y_PPE_CURRENT_DATASET_PARITY_2026-11-22.json (current cross-workspace metadata parity, 19 sampled geometry matches).
- cross_domain_reliability/stage2_data_audit/results/Y-PPE_v1_visual_adjudication_2026-09-19.md
- cross_domain_reliability/stage2_data_audit/results/Y-PPE_v2_conservative_file_correction_manifest_2026-09-19.csv
- cross_domain_reliability/stage2_data_audit/results/Y-PPE_v2_clean_stage2_closure_2026-09-20.md

Re-read all 2327 current RF-DETR source records through Roboflow. For SEER V13, matched train_id to current Train and valid_id to current Validation. All 50 pairs are present by ID and correct split, including all 7 automated high-priority same-frame candidates; 3 exact ID pairs also occur in the 54 same-filename cross-split candidates, including 1 of the 7. The prior high-priority set includes one further-review case; it is not seven confirmed duplicates. No new image-byte or human provenance verdict obtained.

For the prior correction manifest, parsed its 65 rows and 24 components. Removed the Roboflow export suffix and normalized the stem to lowercase alphanumeric characters; compared with normalized current original filenames within the specified split. 61 rows uniquely match by normalized name/split, 4 ambiguous, 0 missing; 21 components have all rows uniquely matched. 39 rows are previous exclusions, not new corrections. Name correspondence is not file-byte identity and cannot authenticate historical training membership.

For the three previously documented video/source groups, normalized current filenames to lowercase alphanumeric stems and counted group prefixes:
| Group | Train | Validation | Test |
|---|---:|---:|---:|
| Sapi-7_mp4 | 5 | 4 | 2 |
| RPReplay_Final1667001201_MP4 | 3 | 0 | 1 |
| 43_MOV | 0 | 1 | 1 |

These are strong documentary source-group leakage flags for the current source roster, supported by prior adjudication; not newly inspected historical image bytes. The September clean derivative pass (2288 images, 16300 labels, 39 exclusions and duplicate-row correction) applies only to that derivative. Do not equate it with uncorrected current or historical generated datasets.

## Independent-style internal review register
- Critical C1: exact historical YOLOv11m v1 and RF-DETR v2 archives remain uninspected; matching aggregate splits are insufficient. Obtain archive hashes and image/annotation membership through an authorized reproducible execution route.
- Critical C2: current cross-split source-group flags and near-duplicate evidence preclude a claim of independent splits. Authenticate source groups and resolve ambiguous records; if a clean derivative is adopted, document protocol amendment, immutable manifests and new independent audit. Do not claim historic model eligibility on the basis of a later clean derivative.
- Major M1: 4 manifest rows have ambiguous normalized-name matching; resolve using original IDs or byte hashes.
- Major M2: intra-image exact duplicate-row/near-box audit not completed for current source annotations; the prior derivative correction cannot substitute.
- Major M3: full cross-workspace geometry and semantic completeness, including No Safety Attire, remain unresolved. Prior 19 paired geometry matches are sample-level only.
- Minor m1: subpixel boundary flags; retain original values; evaluate export conventions before any correction.
- Editorial: distinguish current project, generated historical versions and clean derivative in manuscript tables.

## Correction and next actions
No original project data or splits altered, no new training or inference. Correct the evidence interpretation by explicitly limiting the scope. Next: resolve 4 ambiguous manifest mappings; perform duplicate-row audit; inspect feasibility of historical archive hashing through existing authorized GitHub execution infrastructure; establish source-group independence and then repeat E1 review. No transition to E2 until E1 passes. This is an internal independent-style review, not an external human peer review.
