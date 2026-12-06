# Y-PPE common clean-data protocol v1.0 — technically frozen candidate
Date: 2026-12-07
Status: TECHNICAL SPECIFICATION FROZEN FOR V4.2 RECONSTRUCTION; SCIENTIFIC E1 NOT PASSED; NOT RELEASED FOR TRAINING OR SCORING.
This freezes the reconstruction policy and identified candidate, not approval of its scientific eligibility. No retrospective preregistration or independent human signoff is claimed.

## 1. Canonical input and fixed evidence
Use MASTER unaugmented v2 COCO, SHA-256 da96b70a95f527d3e3168d31358f093a74a5d5df5de72b9e3e8e494890c26543. Later RF v3 reference has equal image/label signature multisets per V2.1; it is not the same ZIP. The original historical generated YOLO v1/RF v2 exports are separate evidence, with exact ppe_0466 Train/Test contamination and unequal training contents. Historical metrics remain descriptive. Protect originals and all historical Test image/annotation bytes. Unknown provenance remains unknown.

## 2. Frozen exclusions and annotation policy
1. Read the V3 unified register E1_V3_UNIFIED_ADJUDICATION_CORRECTION_REGISTER_2026-12-07.json at commit 0c1332e3522c60521d33c1436faa604542939d05; register SHA-256 4fe0af9db75f51d06546d239bbf017ee70b6a7277083c06a99d8c05c255ac283. Reconstruct 79 image quarantines and 67 exact full-COCO-row exclusions by scoped IDs, validating identical payload except annotation ID. Reproduce all three V3 COCO hashes.
2. V4 exact RGB duplicate groups in retained Train have conflicting bbox and area, despite equal class/count. Quarantine all members 308, 1314, 556, 1457; do not pick disputed labels. Total image quarantine 70 Train, 13 Valid, 0 Test = 83. These are conservative exclusions, NOT 83 proven leaks. All 21 uncertain pair edges are contained by existing quarantines, not authenticated source-family decisions.
3. Native near-box visual review: all three pairs concern the same visible object in each image. The export-level 2233 row was already removed (2222 retained); both possible image_166 reference candidates 474 and 695 were already quarantined. Native-to-export identity is not authenticated by exact bytes/RGB, so no native-ID deletion. Direct COCO review of retained image 1601 confirms annotations 11739 and 11740 describe the same single vest (IoU 0.9961489088575096). Keep lower COCO ID 11739 unchanged; exclude only 11740. This is an explicitly documented derivative-only duplicate-row correction, not new semantic labeling, geometry adjustment, or a claim that the retained box is optimal. Internal assistant visual review, not independent human review. No changes to Validation or Test annotations. Retain original source records. Total row exclusions on retained Train = 68 (67 exact + 1 near). Total annotations absent relative to reference = 355 (287 in excluded images + 68 row exclusions).
4. Never use model performance, confidence or test outcomes to select records. Do not reinterpret uncertain families as independent. Any change to membership, labels or rule requires a new protocol version and a new full audit.

## 3. Deterministic construction
Use committed audit and reconstruction code:
- e1_deterministic_rebuild_v4.py (e0c3d6dbe22207fcc3a98cb51e2bd86495472dbf)
- e1_direct_coco_review_candidate_v4_2.py (ff8d767a65a64dfd64967c5c6f2d92ea10d8d401)
- workflow .github/workflows/y-ppe-e1-direct-coco-v4-2.yml (b85db9ada50b4288f25678883243a53d961a264e).
The code uses Python 3.11, Pillow 12.3.0, requests 2.32.5, cryptography 46.0.3 in the recorded runner. Preserve member order, ZIP_STORED, fixed timestamps/permissions, canonical JSON for Train/Valid, exact raw Test JSON. Check the input and register digests and require the exact output digests below; mismatch is fail-closed, no training. Raw ZIP is built ephemerally, not published. Full membership metadata is downloadable from the evidence artifact; retain compact digests and reconstruction records in GitHub.

Expected final:
| Split | Images | Annotations |
|---|---:|---:|
| Train | 1555 | 11576 |
| Validation | 455 | 3458 |
| Test | 234 | 1131 |
| Total | 2244 | 16165 |
ZIP SHA-256 a55f19b0c573589bd5473160140dc171814e6cd654d245e2e74a459a002149b9.
Membership manifest SHA-256 102bc21e32ea4464d4bf6bbe1e52548ab683bd266a925cfab71cc2588a1d9d77.
COCO digests Train d06fad5c02cb4c25e4a87a13c5607ab9b7319f0615e48654fa8c041f99f1630f; Valid 287e5b1d82c45a573dade4e6cc7d54b546781e61320ec9032bb4a12e48073d16; Test 40c82d4dc0d61a8657251b0a20bbb9b2cae3214d530794eabe3b89117959b627.
Run 47715611733 reproduced two equal ZIP digests in one runner. Independent-environment repeat not yet established.

## 4. Mandatory acceptance tests and limitations
Require all 17 used classes in every split; no unknown used category, invalid box, out-of-bound box under implemented rule, dimension mismatch, orphan/unreferenced image, exact byte/RGB duplicate within or across splits, cross-split dHash64 Hamming <=8 candidate, or same-image same-class box pair IoU >=0.995. Preserve Test file set, image bytes and full COCO JSON. Named video groups previously identified occur only in Test. On V4.2, 1,177,865 cross-split comparisons, all implemented checks pass. Screen thresholds do NOT prove all near duplicates, semantic label correctness or acquisition independence. "objects" is an unused declared category, not an 18th used class.

## 5. Scientific hold and future experimental rules
E1 does not pass solely from technical screening. Source/site/session/scene identities are not authenticated globally; 21 uncertain edges were conservatively contained, two historical Mosaic endpoints remain unlinked, source roster metadata/tags do not establish provenance, historical Test is exposed, and independent human review of source/label evidence is absent. Prior Q3/Q6/Q12/Q15 remain binding. No new human annotations, no unrestricted relabeling. Keep final scientific dataset release, model eligibility E2, and training E3 blocked. If provenance cannot be recovered, require a documented methodological amendment specifying the attainable independence level, estimand/uncertainty limitations, test exposure, and eligibility decision rather than silently treating E1 as passed.

Upon eventual gate approval, use one common frozen source and held-out manifest, same documented augmentation policy or matched offline augmentation realizations, fixed seeds and explicit Mosaic parents only from eligible Train. Preserve Q4/Q5/Q7/Q9/Q13/Q14: separate class-wise FNR and pooled FPPI, validation-only operating threshold, group bootstrap only with authenticated groups; conditional image-level descriptive fallback; no unsupported safety weights, causal architecture claims or external generalization. No new training or inference under this specification.

## 6. Governance
V1.0 freezes the technical construction under the requested workflow, not a final scientifically certified cohort. No original Roboflow edits, raw-image publication, or new dataset version. Any later correction or change must increment the version and rerun checks. Internal visual and methodological review is not external peer review.
