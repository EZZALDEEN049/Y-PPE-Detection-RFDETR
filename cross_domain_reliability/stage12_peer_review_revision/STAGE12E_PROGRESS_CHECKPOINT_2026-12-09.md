# Stage 12E — project progress checkpoint

**Checkpoint date:** 9 December 2026  
**Branch:** `revision/stage12`  
**Scope:** reviewer-response evidence and remaining work  
**Training performed in this checkpoint:** no

## Newly preserved evidence

The inference-resolution sensitivity experiment for `no_boots` has been documented in [STAGE12E_NO_BOOTS_RESOLUTION_INTERVENTION.md](STAGE12E_NO_BOOTS_RESOLUTION_INTERVENTION.md). The author-provided Colab screenshots show:

- Six original YOLO11m final-epoch checkpoints (three seeds per training domain) evaluated on the two frozen test domains.
- Two inference sizes: 640 and 960.
- Fixed confidence threshold 0.25, NMS IoU 0.70, and matching IoU 0.50.
- CPU inference; no retraining and no checkpoint reselection.
- 24 model/domain/resolution result rows and `NO_BOOTS_RESOLUTION_INTERVENTION: PASS`.

For Y-trained models evaluated on Y-PPE, mean recall across seeds was 0.36667 at 640 and 0.26667 at 960; pooled TP/FP/FN changed from 33/3/57 to 24/10/66. All tested C-domain and cross-domain cells had zero TP at both resolutions. This is a class-specific result on positive-image subsets only; it must not be represented as whole-test-set FPPI or an operational false-alarm rate.

## Current reviewer-item status

| Reviewer item | Status after this checkpoint |
|---|---|
| R1.4 | Partial — inference-resolution sensitivity added; annotation/visibility and object-scale causes not isolated |
| R2.5 | Partial/open — inference-time intervention completed; controlled training/data intervention still needed |
| R2.6 | Partial — persistent `no_boots` failure documented; mechanism not established |
| R1.2 / R2.3 | Partial — semantic annotation consistency still requires evidence |
| R2.2 | Open — additional architecture comparison not completed |
| R2.8 | Open — controlled standard-training recipe not completed |
| R2.7 | Object-detection metrics addressed in the manuscript evidence register; operational alarm-rate evidence remains outside the measured scope |

## Completed analysis — paired image-cluster bootstrap

The author-provided Colab output now reports `PAIRED_IMAGE_BOOTSTRAP: PASS` for the Y-trained/Y-PPE comparison, with 15 image clusters, fixed seeds 17/42/2026, and 10,000 paired image-cluster bootstrap replicates. Full screenshot-transcribed results and limitations are recorded in [STAGE12E_NO_BOOTS_PAIRED_IMAGE_BOOTSTRAP.md](STAGE12E_NO_BOOTS_PAIRED_IMAGE_BOOTSTRAP.md).

For 960 minus 640, the reported differences were:
- Precision: -0.2108; 95% interval [-0.3756, -0.0455] (interval excludes zero).
- Recall: -0.1000; 95% interval [-0.2963, 0.0889] (interval includes zero).
- F1: -0.1367; 95% interval [-0.3351, 0.0839] (interval includes zero).

These estimates are conditional on 15 positive-image clusters and the three fixed checkpoints. They do not quantify retraining/seed variability or whole-test-set operational false alarms. The 10,000 replicates do not compensate for the small number of independent images.

## Evidence limitations

The Colab screenshots were inspected, but the run's CSV/JSON outputs were not independently downloaded and re-read when this checkpoint was written. The checkpoint therefore records screenshot-supported results and explicitly preserves that verification limitation.

The Colab screenshots confirm the JSON summary and PASS status. The executed source cell, per-image input table, and saved CSV/JSON artifacts have not yet been independently retrieved and audited. This checkpoint therefore records screenshot-supported results, not a full reproducibility audit.

No manuscript source file was edited by this checkpoint. The revised manuscript and point-by-point response still require final page/line anchors and final integration after remaining empirical decisions are resolved.

## Superseding checkpoint — independent count-level verification
The original Drive CSV/JSON artifacts were recovered; independent paired bootstrap and leave-one-image-out analyses completed. See [audit](STAGE12E_PAIRED_BOOTSTRAP_INDEPENDENT_AUDIT.md). The Y→C 640 FP transcription was corrected. Response and manuscript patch H updated, not the actual DOCX. Author screenshots show CPU-only Colab and both exact frozen manifest hashes. Visual review packet execution and human ratings remain unverified. Next: private semantic review, GPU-dependent architecture/standard-training/targeted intervention, final manuscript and response anchors. No new training.

## Superseding checkpoint — semantic review preparation
Historical Stage 3 qualitative evidence recovered. Frozen archive and all 6,188 image/label hashes independently verified; private review packet generated and checked (486 unique ordinary images, 1,458 blank image/category rows per reviewer, two separate duplicate cases). See STAGE12E_CROSS_DOMAIN_SEMANTIC_AUDIT_PREPARATION.md. SEMANTIC_AUDIT_PREPARATION: PASS; human review not completed. Next gate: actual qualified-reviewer ratings, followed by analysis, in parallel with GPU-dependent experiments. Author declined extension; original deadline remains 20 December 2026. No new training or submission.

## Superseding checkpoint — AI-assisted semantic screening
AI_ASSISTED_EXPLORATORY_SCREEN_COMPLETED; HUMAN_VALIDATION_PENDING. 70 existing targets plus 24 unconditioned images (89 distinct total) visually screened; 18 non-compatible/uncertain target records and five candidate-omission images flagged for priority human verification. See STAGE12E_AI_ASSISTED_SEMANTIC_SCREENING.md. No human agreement or completeness claims. Next: author/qualified reviewer validation of flagged cases, with independent review of compatible cases for broader claims; GPU-dependent R2.2/R2.8 and controlled intervention remain open. No change to original data or submission deadline.

## Superseding checkpoint — extended semantic screening
AI_ASSISTED_SEMANTIC_SCREEN_EXTENSION: COMPLETED (33 new targets + 12 new unconditioned images; 134 distinct images cumulative). HUMAN_VALIDATION: PENDING. See STAGE12E_AI_ASSISTED_SEMANTIC_SCREENING_EXTENSION.md. Priority verification: 31 flagged target records (18 uncertain, 13 suspected localization) and six candidate omission images; review compatible cases for broader claims. Full 486-image protocol remains incomplete. No new training or modified labels. Original submission deadline remains 20 December 2026.

## Verified preservation gate — 9 December 2026
See [evidence preservation and resume rules](STAGE12E_EVIDENCE_PRESERVATION_AND_RESUME.md). Nine new private Drive objects saved in Stage12_Annotation_Audit, all size/SHA-256 verified, including the complete review packet as four ordered parts, private keys and both screening evidence bundles. Aggregate evidence and reviewer draft history preserved. Author requested save/readback after each subsequent execution. No new visual ratings in this preservation operation.

## Superseding checkpoint — priority semantic review saved and verified
149/486 distinct image IDs inspected; 118 target observations (76 compatible, 20 uncertain, 22 suspected localization), 36 unconditioned image observations (6 omission candidates), eight separate re-reviews retained uncertain. 337 remaining IDs. New private archive saved in Stage12_Annotation_Audit, SHA-256 354923ba6c285af44138b50c3a27e826b557f0d1f9258c3f36b7feee33e7b3f2. Next select remaining distinct records, apply preservation gate. Human validation pending; no new training, no revised DOCX edit. Original deadline 20 December 2026.

## Superseding checkpoint — semantic batch 4 saved and verified
181/486 distinct image IDs inspected; 150 target records (99 compatible, 26 uncertain, 25 suspected localization), 36 unconditioned records unchanged (six possible omissions). 305 remaining IDs. Private ZIP Stage12E_PRIVATE_semantic_batch4_evidence_2026-12-09.zip, SHA-256 c67ec296f0d3ccc50d17f8ef3888c1d8442b3be70a017f1bfc3df6d9eb72d1a9, verified on Drive. See STAGE12E_AI_ASSISTED_SEMANTIC_BATCH4.md. Continue unused images and maintain separate re-review records; no human validation, no GPU training. Deadline remains 20 December 2026.

## Superseding checkpoint — semantic batch 5 saved and verified
193/486 distinct image IDs inspected; 150 target records unchanged (99 compatible, 26 uncertain, 25 suspected localization); 48 unconditioned records (11 candidate omission images, all Construction-PPE). 293 unused IDs. Private ZIP Stage12E_PRIVATE_semantic_batch5_evidence_2026-12-09.zip, SHA-256 c1ba19635226ca0d7a9e36339b2f2c6a269e25b6ad6f88fd5f86a9a61aabb6d3, verified on Drive. See STAGE12E_AI_ASSISTED_SEMANTIC_BATCH5.md. Continue unused records, preserve separate review types and counts. Human validation pending; no new training or actual DOCX edit. Deadline 20 December 2026.

## Superseding checkpoint — semantic batch 6 saved and verified
223/486 distinct IDs inspected; 180 target records (117 compatible, 34 uncertain, 29 suspected localization), 48 unconditioned records unchanged (11 candidate omission images). 263 unused IDs. Private archive Stage12E_PRIVATE_semantic_batch6_evidence_2026-12-09.zip SHA-256 69c18f84c458caacd59829a8c2084895de4332e9b4adad1dc24287fb908b82a5 verified on Drive. See STAGE12E_AI_ASSISTED_SEMANTIC_BATCH6.md. Continue unused IDs with separate screen types; 63 flagged/uncertain targets and 11 omission records remain for qualified verification. No independent human validation, new training or actual DOCX edit. Deadline 20 December 2026.

## Superseding checkpoint — semantic batch 7 saved and verified
241/486 distinct image IDs inspected; 180 existing-box ratings unchanged (117 compatible, 34 uncertain, 29 suspected localization); 66 unconditioned records (12 possible omission images, all Construction-PPE). 245 unused IDs. Private ZIP Stage12E_PRIVATE_semantic_batch7_evidence_2026-12-09.zip SHA-256 1d9cf9ae449821c0a0d000290937b61c994bb62c83747ff47ed138eb10d5b486 verified on Drive. See STAGE12E_AI_ASSISTED_SEMANTIC_BATCH7.md. Continue distinct images; consider separate scene-level similarity audit without changing frozen labels or splits. Qualified human validation pending; no new training or actual DOCX edit. Deadline 20 December 2026.

## Superseding checkpoint — full-dataset split/source audit saved and verified
Semantic annotation audit remains at 241/486 distinct images (180 target-box records; 66 unconditioned screens). Separate integrity audit completed on all 3,094 frozen images; image and label SHA-256 checks passed for all 3,094. Results: one exact duplicate pair within Y-PPE train; 27 same-domain multi-split candidate components/83 images; nine cross-domain components/32 images; four pHash-zero cross-domain pairs with differing labels. One high-similarity Construction test ↔ Y train pair and a separate seven-frame Construction test rooftop sequence overlap visually with Y train source material. These are candidate source/scene dependencies, not proven leakage. Private archive Stage12E_PRIVATE_full_dataset_split_similarity_2026-12-09.zip (2,893,309 bytes; SHA-256 58de1ba05babe47f1456e1da141db91f8d5566c0bb41573f62bdff8841609c39) saved in restricted Drive and metadata/hash verified. See STAGE12E_FULL_DATASET_SPLIT_SIMILARITY_AUDIT.md. Next: confirm experiment train/test direction, recover source/video/site IDs if possible, independently adjudicate groups, and plan a group-wise re-evaluation. No retraining, no label/split change, no DOCX edit. Deadline remains 20 December 2026.

## Reconciliation update — do not reopen prior PASS automatically
Earlier Stage 2 Y-PPE and Construction-PPE closures remain PASS for their defined exact-duplicate, dHash-adjudication and explicit source-prefix scope. The new full-dataset DCT-pHash/ORB/SSIM screen is a supplementary, broader scene/subject and cross-domain comparison, not the same algorithm or gate. Historical pair-level Stage 2 review artifacts were not retrievable for ND mapping, and h9_v2 manifests have no source/video/site IDs. Thus the new 27/83 within-domain candidate groups and nine/32 cross-domain components are not confirmed leakage and do not automatically overturn Stage 2; they leave source/scene independence unproven. Private archive v02 saved and verified: 2,893,802 bytes; SHA-256 e4b94571d47dafb2fb36aa8426210092bb0d045ea500a3a43493d6118ad93359. Next: recover prior Stage2 review artifacts, reconcile candidates, and obtain independent source-family adjudication before any split change or model re-evaluation.


## Preservation readback — full-dataset similarity audit
The full-dataset audit now has a public sanitized aggregate CSV and a dedicated preservation receipt. CSV: `evidence/STAGE12E_FULL_DATASET_SPLIT_SIMILARITY_AGGREGATE.csv`; receipt: `STAGE12E_FULL_DATASET_SPLIT_SIMILARITY_PRESERVATION.md`. Both new GitHub files were fetched back from `revision/stage12` and content-matched. Restricted Drive archive v02 metadata was re-read: 2,893,802 bytes; SHA-256 `e4b94571d47dafb2fb36aa8426210092bb0d045ea500a3a43493d6118ad93359`; parent `Stage12_Annotation_Audit`; `shared=false`. The full report remains `STAGE12E_FULL_DATASET_SPLIT_SIMILARITY_AUDIT.md`. This is a preservation/readback step, not a new audit run or independent validation.


## Superseding checkpoint — Stage 2 reconciliation and component triage (9 December 2026)
Historical Stage 2 summary reports, correction manifests and audit/source-group scripts recovered from the repository. Original pair-level Stage 2 review bundles/contact sheets and complete candidate manifests remain unavailable in current GitHub Actions artifact listings and restricted Stage12 Drive search/folder; exact ND-to-current-component crosswalk is therefore incomplete. Stage 2 dHash (64-bit horizontal, radius 4) and source-prefix PASS remains scoped to its original protocol. Current h9_v2 dHash rerun yielded eight within-domain candidates (two Construction residual pairs from the 20 September closure and six Y-PPE pairs); the pHash<=6 graph has zero pair overlap with those eight candidates. Cross-domain pairs were outside Stage 2 scope.

AI-assisted visual triage completed for all 27 within-domain components (21 high, four medium, two likely false-positive product comparisons) and all nine cross-domain components (two critical test-risk extensions, six high, one medium). A CD-05–CD-09 ID permutation was found between the code-generated membership CSV and the separate summary/contact-sheet labels. Canonical IDs now follow the code-generated membership table; the public report provides the legacy crosswalk. Two overlapping test-risk extensions were documented: rooftop (seven Construction test frames linked visually to one Y-PPE train frame) and fence (Construction test vs Y-PPE train: pHash 8, SSIM 0.858, 804 ORB matches, 793 RANSAC inliers). Neither is confirmed shared-source leakage.

Public sanitized report and aggregate CSV committed and fetched back from revision/stage12; see [Stage 2 reconciliation and component triage](STAGE12E_STAGE2_RECONCILIATION_AND_COMPONENT_TRIAGE_2026-12-09.md) and [aggregate CSV](evidence/STAGE12E_STAGE2_COMPONENT_TRIAGE_AGGREGATE_2026-12-09.csv). Filename-bearing decisions and canonical cross-domain crosswalk saved in the restricted Stage12_Annotation_Audit Google Doc; readback verified and shared=false. No labels, splits, test identities, model weights, predictions, training, re-evaluation, or manuscript DOCX were changed. Independent qualified human/source adjudication remains pending.


## Superseding checkpoint — Stage 2 original artifact recovery (9 December 2026)
The original Y-PPE Stage 2 Run #3 and Run #4 review ZIPs and the Construction-PPE original visual-review ZIP were not found in the local filesystem or connected Drive. However, their original GitHub Actions logs were recovered. They prove successful upload before the final audit-gate failure: Y-PPE #3 artifact 10576277052 (21 files; 2,376,138 bytes; SHA-256 a050e22e9258179cfb005022ab180099633e15bc94972ab2376b62c4f1bded03); Y-PPE #4 artifact 10576164094 (33 files; 3,188,722 bytes; SHA-256 41b944d31e81a88a553b93044acf74b769e9004a46dc362eeb9e60273ea6829f); Construction-PPE original artifact 10592549093 (2,878 files; 361,007,963 bytes; SHA-256 3e72aeb7f4201f17da05d12ccdd8fbd165fe9c88a6722d79e1358a94541c4d9c). A Construction clean companion artifact 10593326807 (15 files; 183,428 bytes) was also identified. All relevant workflows specified 30-day retention; current artifact listing omits these records and direct download by the four artifact IDs returns 404. Exact historical ZIP bytes therefore remain unavailable. The three original failed audit jobs can be rerun at their original commits to regenerate the review bundles, subject to credential/upstream availability; any regenerated archive must be labelled reproduced, not original. No rerun was started. See [Stage 2 artifact recovery audit](STAGE2_ORIGINAL_ARTIFACT_RECOVERY_AUDIT_2026-12-09.md).


## Superseding checkpoint — Stage 2 rerun authorization and dispatch preparation (9 December 2026)
User authorized reproduction of Y-PPE Run #3, Y-PPE Run #4, and Construction-PPE original Stage 2. The GitHub rerun-failed-jobs endpoint rejected all three original runs (35417099735, 35418509146, 35471342526) with HTTP 403 because they were created over one month ago. No new workflow attempt was created. The original workflow YAMLs were fetched at their exact commits; both are active and declare `workflow_dispatch`.

Created and verified exact-SHA temporary refs:
- `recovery/stage2-y-ppe-run3-20260919` -> `7d0ded16ea494946709b9501b754aa7f18218c01`
- `recovery/stage2-y-ppe-run4-20260919` -> `15d994505564342e829b8bee0057e705c87da231`
- `recovery/stage2-construction-original-20260919` -> `77d688b7d5d7408859c1bc118e569cc2b733773b`

The available GitHub connector has no workflow-dispatch write action. Actual dispatch is pending a user click in the GitHub Actions UI, selecting each corresponding temporary branch and clicking **Run workflow**. The direct workflow links and original inputs are in [STAGE2_RERUN_DISPATCH_GUIDE_2026-12-09.md](STAGE2_RERUN_DISPATCH_GUIDE_2026-12-09.md). No code, data, labels, splits, model weights, predictions, training, or evaluation were changed. Keep temporary refs until all newly reproduced archives are downloaded, checksum-verified, and preserved.


## Additional checkpoint — structured Stage 2 run-log metrics recovered (9 December 2026)
Fetched the retained full job logs for all three original Stage 2 runs and transcribed their console-printed split/class counts, issue totals, dHash distance distributions, contact-sheet page counts, annotation-duplicate provenance counts, near-box issue counts, source-group findings, source archive checksum, and artifact metadata. The detailed record is [STAGE2_RUN_LOG_DATA_RECOVERY_2026-12-09.md](STAGE2_RUN_LOG_DATA_RECOVERY_2026-12-09.md).

Key metrics: Y-PPE v1 Run #3/#4 each show 5,577 images, 67,209 instances, 364 issues (2 critical), 38 dHash candidates, 316 raw exact duplicate-row groups, and 8 near-identical box issues. Run #4 additionally detects three explicit filename-derived cross-split video groups. Construction-PPE shows 1,416 images, 11,521 instances, 87 issues (10 critical), 76 dHash candidates, one raw exact duplicate-row group, and no explicit filename-derived video groups.

These values are log-derived. No original binary artifact contents were restored; no new workflow run has started. Manual workflow dispatch remains required. No dataset, labels, splits, model weights, predictions, training, or manuscript content were changed.


The historical Y-PPE v1 and Construction-PPE numeric class-ID orders were cross-checked against the contemporaneous Y-PPE audit report and the pinned upstream Construction-PPE YAML. See the Stage 2 run-log recovery note. This does not waive the requirement to verify the final clean Y-PPE export's actual `data.yaml` before training.


## Additional checkpoint — Stage12E archive inspected; manifests reconciled (9 December 2026)
Downloaded and checksum-verified the private h9_v2 similarity archive (2,893,802 bytes; SHA-256 `e4b94571d47dafb2fb36aa8426210092bb0d045ea500a3a43493d6118ad93359`). Inspected all five contact sheets and the CSV/JSON component, hash and similarity records.

- Strict membership: 27 SD components/83 records and 9 CD components/32 records. Four records overlap SD/CD membership (image676, image681, image690, val image705); unique strict-set image count = 111.
- Test-risk extensions overlap existing components and are not additive.
- Y-PPE correction manifest: 39 unique exclusions (30 train/9 val), 26 retain references, zero duplicate exclusion keys.
- Construction correction manifest: 64 unique exclusions (55 train/9 val), zero test exclusions, zero duplicate exclusion keys; 74 ND IDs represented, with ND015 and ND030 false positives omitted from exclusions.
- Exact ND-to-current SD/CD crosswalk remains incomplete: Y-PPE historical ND-to-filename mapping is absent; Construction excluded filenames are not in current h9_v2 manifests under the same names.
- The Stage 2 dHash screen is not equivalent to Stage12E pHash/ORB/SSIM; Stage 2 did not compare across datasets. AI-assisted triage is provisional, not independent human adjudication.

Detailed counts, crosswalk and limits are recorded in `STAGE2_STAGE12E_RECONCILIATION_AND_EXCLUSION_AUDIT_2026-12-09.md`. The restricted Drive working record was updated and verified by read-back. No labels, split membership, models, weights, predictions or manuscript were changed. No retraining is authorized by these screening candidates alone.


## Additional checkpoint — source crosswalk and test exposure (9 December 2026)
V06/V13 original-source evidence was reconciled with Stage 5 h9_v2 using saved annotation geometry. Ten Source IDs map to exact frozen exports (maximum normalized deviation ≤0.00040), resolving SD-24, SD-25, and members of CD-01/CD-09. A same-basename collision was resolved: the current Stage 5 Train export maps to a different source record from the historical high-pair candidate. One timestamped Validation-side record maps to the current export; its Train counterpart remains unmapped.

The Stage12E archive has six contact sheets and 107 test-relevant pairs involving 54 unique test images (37 Construction, 17 Y-PPE). The test pixels were used for source-integrity screening and visual triage only; no model outputs or performance metrics were used. Test is not untouched/blind. CD-02 rooftop and CD-03 fence remain critical Train↔Test scene candidates. A byte/pixel-identical Y-PPE Train image pair has conflicting boot-box extents; four cross-domain pHash-zero pairs also show label-scope differences.

September Stage 2 clean and Stage 3 semantic closures remain PASS for their original derivatives only. Current Stage12E source/scene independence is not established. Protocol disclosure amendment is required now. No splits, labels, models or weights changed; no retraining now. Retraining is conditional on independent confirmation of train/test source-group overlap or approved label correction. Detailed reports: `STAGE2_V06_V13_TO_STAGE12E_EXACT_SOURCE_CROSSWALK_2026-12-09.md` and `STAGE12E_SOURCE_SCENE_REVIEW_AND_RETRAINING_DECISION_2026-12-09.md`.


## Additional checkpoint — finite-cohort source-candidate sensitivity
The executed aggregate-count sensitivity analysis reconciled Stage11's 29 conservative candidate test images with Stage12E's 54 retrieval candidates: intersection 23; union 60 (40 C,20 Y). The virtual retained sets contain 98 C and 166 Y images and 100/103 C and 127/132 Y annotated negative-state objects. At the frozen Stage6 operating point, class-specific aggregate FN allocation bounds yield pooled FNR Y→C [0.936667,0.966667], C→Y [0.986877,0.997375], C→C [0.98,1], Y→Y [0.669291,0.708661]. Both cross-domain no_boots FNRs remain exactly 1 (45/45 and 84/84 seed-object opportunities). These are deterministic finite-cohort bounds conditional on archived counts, not confidence intervals or actual subset inference. No split/label/checkpoint changes, no new source adjudication. See `STAGE12E_SOURCE_CANDIDATE_FNR_BOUNDS_2026-12-09.md`.
No new reviewer item is closed. Actual subset rescoring and controlled experiments remain pending.


## Superseding checkpoint — archive rescoring saved and verified
Executed archived per-image rescoring of 12 recovered Stage11E2 NPZs (six last.pt models, 1,944 model-image records), six masks. All image membership and class counts match frozen labels; mAP50:95 and AP50 full-cohort reconstruction exact (12/12); AP75 max discrepancy vs Stage6 5.9515e-6. Union AP YY .281711, YC .093315, CC .204279, CY .084802; gaps .188396 Y and .119477 C versus .169971 and .169680 full. Both gaps positive across six masks; magnitude sensitive. Threshold-filtered archived AP matches (conf>=.25) union negative FNR YY .692913, YC .93, CC .99, CY .984252. Zero no_boots TP persists YC/CY/CC. These are not Stage6 rematched counts (90/108 seed-class count triples differ, 23/36 negative triples); no raw box coordinates recovered. Preserve Stage6 count bounds separately. No new inference/training, label/split changes, human adjudication or causal leakage claims. Full report: `STAGE12E_ARCHIVED_PREDICTION_SENSITIVITY_2026-12-09.md`. Private archive ID 1vmMXraAG0ckTejZoo_0_W-O2uTjCrMea, 218445 bytes SHA256 85d9fc3147206e3dbd51126d3bd66aa2a88934b135ae5a40b5ecf3eb2071c148; Drive size/hash/parent/shared=false verified.
Stage6 geometric rematching remains open if required. Prioritize GPU readiness and reviewer-requested experiments subject to protocol/source review; 245 semantic sample IDs and human signoff remain pending. No actual manuscript DOCX edits.


## R2.2 readiness and protocol gate — 9 December 2026
R2.2 readiness check executed 2026-12-09. Local torch 2.10.0+cpu, CUDA false, 0 GPUs, RF-DETR/Ultralytics not installed; remote Colab/Kaggle GPU availability not verified and GitHub runner query blocked by connector. Verified frozen archive SHA and all 6,188 image/label files; train/valid-only RF-DETR layout materialized and 5,540 file hashes rechecked, 2,770 images, no test pixels materialized in this view; RF-DETR loader check pending. Source/scene independence not established; critical candidates unresolved, last documented human signoffs zero. Full similarity audit processed 324 test images, of which 54 appeared in test-relevant pair records (clarification of earlier exposure wording). Proposed six RF-DETR Small runs, both source domains and seeds 17/42/2026, 100 epochs, 640, explicit fixed-scale controls, final EMA, separate common evaluator and source-gate release. Historical interrupted run is not a valid changed-recipe resume. No research training/test inference; R2.2 unresolved. Report: `STAGE12_R2_2_ARCHITECTURE_COMPARISON_GATE_2026-12-09.md`. Verified restricted Drive evidence ID 1IhHFkAZFcK-eY_WzkCUsLm4jexO1aVli; SHA256 aba7d543587737d88fa0a6bbd00e6a2eaf314810bcd5110b9c59f35720ffb5d7, 5650 bytes. Status HOLD_RESEARCH_TRAINING.
Next: actual GPU preflight and synthetic smoke, independent source decision and common scorer validation before research training. No new manuscript DOCX edits.


## Current Colab session — T4 device visible, research training still held (9 December 2026)
User-executed Cell 1 passed: frozen bundle parts reassembled and SHA256 matched dd8ce20f2650848133ce4323b00139684b0d4ac8b7db618e8df469244221cee9; manifest/materialization assertions passed. User-executed nvidia-smi returned code 0 and shows Tesla T4, driver 580.82.07, reported CUDA 13.0, 15,360 MiB VRAM, 0 used. This is device visibility only; torch CUDA runtime, package pins/imports and FP16 smoke remain pending.
Historical Stage5 resource freeze recovered from Drive: git SHA 2d4c1c0ac1289a9074dbd08c87ff4862ff48b805, torch 2.11.0+cu128, torchvision .26.0+cu128, Ultralytics 8.4.156, RF-DETR 1.10.1, T4 14.563 GiB. Historical orchestrator status (2026-10-06) reports six YOLO complete, five RF-DETR pending, current Y_RFDETR_s17. Exact notebook review found Cell 9 trains all remaining Stage5 runs and only has YOLO resume logic; incomplete RF-DETR is renamed then restarted. DO NOT run Cell 9 / Run all until checkpoint review and source-independence gate release. Safe next action: Cell 2 only, verify frozen SHA and clean tree; then Cell 3/4 package and torch CUDA verification. Full report: STAGE12_COLAB_T4_SESSION_PREFLIGHT_2026-12-09.md. No training or test inference.


## User Colab GPU allocation confirmed — 9 December 2026
A user-provided screenshot from the active Colab session shows `nvidia-smi` return code 0, NVIDIA Tesla T4, 15,360 MiB total VRAM, 0 MiB used, driver 580.82.07, driver-reported CUDA 13.0, no running processes. This confirms device allocation only; PyTorch CUDA/FP16 and compatibility with historical resource freeze remain pending. The historical Stage5 freeze records T4 14.563 GiB, torch 2.11.0+cu128/CUDA 12.8, SHA `2d4c1c0ac1289a9074dbd08c87ff4862ff48b805`. Current Stage5 Drive orchestrator: six YOLO completed; Y_RFDETR_s17 interrupted/current with metrics through epoch 49; five RF-DETR pending. Notebook Cell8 resumes YOLO only; for existing RF-DETR folder it archives it and starts from scratch. Do not run Cell8 or Run all; preserve RF-DETR checkpoints. Run Cells 2–4 individually, compare actual PyTorch runtime and package versions to freeze. Full record: `STAGE12_R2_2_GPU_ALLOCATION_NVIDIA_SMI_2026-12-09.md`. No training/test evaluation performed by this screenshot.


## Stage 5 RF-DETR S17 recovery audit — 9 December 2026
Recovered three distinct Y_RFDETR_s17 attempts from Drive; histories must not be merged. Latest canonical attempt started 2026-10-06T12:49:30Z, torch 2.11.0+cu130/CUDA13.0, T4; metrics.csv max logged epoch index 49 and last validation epoch index 48; last.ckpt (513,487,121 bytes) and periodic .ckpt files exist, but no last_ema.pth or run_manifest_post.json. Older attempts: Sep21 cu128 reached logged epoch index17; Oct5 cu130 reached index33. All six YOLO run manifests use torch2.11.0+cu128/CUDA12.8. Therefore later RF-DETR attempts deviate from original resource freeze and YOLO runtime. Exact pinned RF-DETR 1.10.1 upstream source (release commit e3fc287) supports model.train(..., resume=last.ckpt) and trainer.fit(ckpt_path=...), with full optimizer/scheduler state and metrics.csv history preservation; use same original output_dir. Current Stage5 notebook orchestrator resumes YOLO only and restarts incomplete RF-DETR from scratch. DO NOT run orchestrator for Y_RFDETR_s17. Adapter copies test split into RF-DETR view, but training script sets run_test=False; no held-out evaluation is evidenced. Full audit: STAGE5_RFDETR_S17_CHECKPOINT_RECOVERY_AUDIT_2026-12-09.md. No training, checkpoint modification, test inference, or manuscript edit. Next: execute notebook Cell 2 only, then Cell 3/4 runtime checks, then read-only checkpoint inspection; author decision required on cu130 deviation and research gate before resuming.
