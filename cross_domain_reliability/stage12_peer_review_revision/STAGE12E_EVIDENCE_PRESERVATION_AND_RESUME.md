# Stage 12E — evidence preservation and continuation rules
Date: 2026-12-09. Author requested persistent preservation of each completed stage before continuing. Deadline unchanged: 2026-12-20.
## Durable locations
This branch/directory is the canonical aggregate research record. Keep stage-specific reports, code without private identifiers, aggregate CSV/JSON, evidence register, response draft, manuscript patches, and dated checkpoint here. Keep private source images, sample keys, individual observations, sensitive manuscript/reviewer materials and model weights in the appropriate restricted university Drive folder, never in public GitHub. The semantic audit location is Stage12_Annotation_Audit. No sharing change was made.
## Verified preservation through extension
The restricted folder now contains the original structural audit plus nine new objects. Each new object's remote size and SHA-256 matched local bytes; remote metadata reports shared=false and the intended parent. Review packet upload as one object failed; it was preserved losslessly in four ordered parts instead.
| File | Bytes | SHA-256 |
|---|---:|---|
| Stage12E_PRIVATE_semantic_screening_evidence_2026-12-09.zip | 6916003 | 315c3588d11e303b39f82d3136c05d9c4039932501933fcd89b8ea94df0b9cd5 |
| Stage12E_PRIVATE_semantic_extension_evidence_2026-12-09.zip | 4024297 | 71fbf78ade73e3633e130e32fb4621084d7c1963c528982edbcd4253fab80bdd |
| Stage12E_PRIVATE_admin_2026-12-09.zip | 13894 | b7329132982622458b07bd37e16fe08cfcc287d3316497a251dcdece4d4831cc |
| Stage12E_semantic_audit_preparation_2026-12-09.json | 1845 | 5ecb85978876535432e6b24b2383de01361ace3bb5969c24fee53f9da0b902d5 |
| Stage12E_prepare_cross_domain_semantic_review.py | 9936 | 1343ffabc7b7c976a627b8249bb235b2f2ec3af455d6b26bc691d5aca7b77d05 |
| Stage12E_PRIVATE_review_packet.zip.part_00 | 50000000 | c8c02425a949c58d4b854a99ed4491c59ef0578aec13b3dd5edc6dbce6137552 |
| Stage12E_PRIVATE_review_packet.zip.part_01 | 50000000 | a7dc5459ab2dcb8510b6ac7054a69ada77d792fafb4011b74ad085e293d97a0d |
| Stage12E_PRIVATE_review_packet.zip.part_02 | 50000000 | 40f7ed4a0753d3e238c724a178ba0f0c710c5406199ac5bf6bb720fef73356cf |
| Stage12E_PRIVATE_review_packet.zip.part_03 | 3965484 | 0d26239412957430f22f0b4ae1ae96d2eb7194d09f842419336aeb96a0ef872b |
Reassemble parts 00,01,02,03 by binary concatenation; expected total 153965484 bytes and SHA-256 3895e3f4edc99876e6687a14aef3d1154f8797dbbbc1765800942bd367fd5cd0; verify before extraction. Preserve admin ZIP separately.
## Required save gate for each future interactive execution
1. Reopen latest checkpoint and verify inputs and frozen hashes; exclude already inspected IDs unless explicit re-review.
2. Preserve exact selection, code, actual observations, outputs, status (including failure or incomplete work), denominators, conditions and limitations. Keep previous versions.
3. Save private artifacts to restricted Drive and verify parent, size, hash, sharing metadata; store aggregates and reproducible non-sensitive documentation in the appropriate GitHub stage. Record actual commit/readback.
4. Update evidence register, dated checkpoint, reviewer mapping and proposed manuscript text when warranted. Never claim manuscript integration until the actual manuscript is edited.
5. Do not label an artifact saved until confirmed. If write fails, retain local copy and explicitly report the failed destination.
This is a workflow rule for subsequent interactive turns, not an autonomous background service.
## Resume point
134/486 unique images explored; 103 target ratings (72 compatible, 18 uncertain, 13 suspected localization), 36 unconditioned images (6 candidate-omission flags, all Construction-PPE). AI-assisted descriptive screening, not validated human judgments. Next: distinct remaining Construction-PPE no_boots/no_gloves positive images, separate re-review of ambiguous cases, no changes to frozen labels or model/test choices. Human validation pending. No new training or submission. See extension report and prior checkpoint.

## Priority batch — verified backup and new resume point
Stage12E_PRIVATE_semantic_priority_evidence_2026-12-09.zip saved privately; 1983490 bytes, SHA-256 354923ba6c285af44138b50c3a27e826b557f0d1f9258c3f36b7feee33e7b3f2. Metadata size/hash/parent and shared=false verified. Aggregate and report committed; 149/486 distinct IDs, 118 target ratings and 36 unconditioned observations, eight separate re-reviews retained uncertain. Prior 134-image resume point superseded. See STAGE12E_AI_ASSISTED_SEMANTIC_PRIORITY_REVIEW.md.

## Batch 4 — verified backup and superseding resume point
Stage12E_PRIVATE_semantic_batch4_evidence_2026-12-09.zip saved privately (2490731 bytes; SHA-256 c67ec296f0d3ccc50d17f8ef3888c1d8442b3be70a017f1bfc3df6d9eb72d1a9). Remote size/hash/parent/shared=false verified. Aggregate and report committed. 181/486 distinct IDs, 150 target judgments and 36 unconditioned records; previous separate eight re-reviews not recounted. 305 unused IDs remain. Full human protocol remains incomplete. See STAGE12E_AI_ASSISTED_SEMANTIC_BATCH4.md.

## Batch 5 — verified private archive and superseding resume point
Stage12E_PRIVATE_semantic_batch5_evidence_2026-12-09.zip saved privately (4808342 bytes; SHA-256 c1ba19635226ca0d7a9e36339b2f2c6a269e25b6ad6f88fd5f86a9a61aabb6d3). Remote size/hash/parent/shared=false verified. Aggregate and report committed. 193/486 distinct IDs; 150 target judgments and 48 unconditioned records. 293 unused IDs. See STAGE12E_AI_ASSISTED_SEMANTIC_BATCH5.md. Full human review remains incomplete.

## Batch 6 — verified archive and superseding resume point
Stage12E_PRIVATE_semantic_batch6_evidence_2026-12-09.zip saved privately (2758612 bytes, SHA-256 69c18f84c458caacd59829a8c2084895de4332e9b4adad1dc24287fb908b82a5). Remote size/hash/parent/shared=false verified. Aggregate and report committed. 223/486 distinct IDs; 180 target records and 48 unconditioned records. 263 unused IDs; full human protocol remains incomplete. See STAGE12E_AI_ASSISTED_SEMANTIC_BATCH6.md.

## Batch 7 — verified archive and superseding resume point
Stage12E_PRIVATE_semantic_batch7_evidence_2026-12-09.zip saved privately (3823791 bytes; SHA-256 1d9cf9ae449821c0a0d000290937b61c994bb62c83747ff47ed138eb10d5b486). Remote size/hash/parent/shared=false verified. Aggregate and report committed. 241/486 distinct IDs, 180 target judgments, 66 unconditioned records; 245 unused IDs. See STAGE12E_AI_ASSISTED_SEMANTIC_BATCH7.md. Full human protocol incomplete.

## Full-dataset similarity audit — verified private archive and new resume gate
Stage12E_PRIVATE_full_dataset_split_similarity_2026-12-09.zip saved in restricted university Drive (2,893,309 bytes; SHA-256 58de1ba05babe47f1456e1da141db91f8d5566c0bb41573f62bdff8841609c39); remote size/hash/parent and shared=false verified. The archive contains reproducible pHash/ORB/SSIM code, all-manifest image/label hash checks, private pair/cluster tables, label-box comparisons, and visual contact sheets. Public GitHub contains only sanitized report and aggregate CSV. Full 3,094-image manifest verification passed. Candidate split/source dependence: 27 same-domain multi-split components (83 images), nine cross-domain components (32 images), and high-similarity cross-domain test/source-train candidates. Do not change frozen labels or splits post hoc. Resume with source provenance and group-wise split review; human confirmation and controlled re-evaluation pending. Semantic annotation audit remains at 241/486 images.

### Archive v02 — Stage 2 reconciliation addendum
Updated private archive v02 saved in restricted Drive (2,893,802 bytes; SHA-256 e4b94571d47dafb2fb36aa8426210092bb0d045ea500a3a43493d6118ad93359); remote size/hash/parent/shared=false verified. It adds reconciliation with the prior Stage 2 dHash/source-prefix PASS. Do not interpret the new pHash/ORB/SSIM candidate graph as a direct contradiction or confirmed leakage; pair-level mapping to historical ND decisions remains pending because old workflow artifacts were unavailable. Continue with prior artifact recovery and independent adjudication; preserve all original splits/labels.


## Full-dataset similarity audit — preservation readback complete
Public sanitized artifacts: `STAGE12E_FULL_DATASET_SPLIT_SIMILARITY_AUDIT.md`, `evidence/STAGE12E_FULL_DATASET_SPLIT_SIMILARITY_AGGREGATE.csv`, and `STAGE12E_FULL_DATASET_SPLIT_SIMILARITY_PRESERVATION.md`. The aggregate CSV and receipt were fetched back from `revision/stage12` and content-matched. Private archive v02 metadata was rechecked in the restricted Drive folder: 2,893,802 bytes; SHA-256 `e4b94571d47dafb2fb36aa8426210092bb0d045ea500a3a43493d6118ad93359`; `shared=false`. Preserve v01 as historical archive; v02 contains the Stage 2 reconciliation addendum. No new audit computation, label/split change, retraining, or manuscript edit occurred during this preservation operation.


## Archived per-image sensitivity evidence
Executed archived per-image rescoring of 12 recovered Stage11E2 NPZs (six last.pt models, 1,944 model-image records), six masks. All image membership and class counts match frozen labels; mAP50:95 and AP50 full-cohort reconstruction exact (12/12); AP75 max discrepancy vs Stage6 5.9515e-6. Union AP YY .281711, YC .093315, CC .204279, CY .084802; gaps .188396 Y and .119477 C versus .169971 and .169680 full. Both gaps positive across six masks; magnitude sensitive. Threshold-filtered archived AP matches (conf>=.25) union negative FNR YY .692913, YC .93, CC .99, CY .984252. Zero no_boots TP persists YC/CY/CC. These are not Stage6 rematched counts (90/108 seed-class count triples differ, 23/36 negative triples); no raw box coordinates recovered. Preserve Stage6 count bounds separately. No new inference/training, label/split changes, human adjudication or causal leakage claims. Full report: `STAGE12E_ARCHIVED_PREDICTION_SENSITIVITY_2026-12-09.md`. Private archive ID 1vmMXraAG0ckTejZoo_0_W-O2uTjCrMea, 218445 bytes SHA256 85d9fc3147206e3dbd51126d3bd66aa2a88934b135ae5a40b5ecf3eb2071c148; Drive size/hash/parent/shared=false verified.
Archive contains original NPZs and metadata, script, initial failed formula diagnostic, CSVs, source fingerprints and verification JSON. Keep separate from primary evaluation. Resume status: STAGE12E_ARCHIVED_PREDICTION_SENSITIVITY_SAVED_VERIFIED.


## R2.2 readiness and protocol gate — 9 December 2026
R2.2 readiness check executed 2026-12-09. Local torch 2.10.0+cpu, CUDA false, 0 GPUs, RF-DETR/Ultralytics not installed; remote Colab/Kaggle GPU availability not verified and GitHub runner query blocked by connector. Verified frozen archive SHA and all 6,188 image/label files; train/valid-only RF-DETR layout materialized and 5,540 file hashes rechecked, 2,770 images, no test pixels materialized in this view; RF-DETR loader check pending. Source/scene independence not established; critical candidates unresolved, last documented human signoffs zero. Full similarity audit processed 324 test images, of which 54 appeared in test-relevant pair records (clarification of earlier exposure wording). Proposed six RF-DETR Small runs, both source domains and seeds 17/42/2026, 100 epochs, 640, explicit fixed-scale controls, final EMA, separate common evaluator and source-gate release. Historical interrupted run is not a valid changed-recipe resume. No research training/test inference; R2.2 unresolved. Report: `STAGE12_R2_2_ARCHITECTURE_COMPARISON_GATE_2026-12-09.md`. Verified restricted Drive evidence ID 1IhHFkAZFcK-eY_WzkCUsLm4jexO1aVli; SHA256 aba7d543587737d88fa0a6bbd00e6a2eaf314810bcd5110b9c59f35720ffb5d7, 5650 bytes. Status HOLD_RESEARCH_TRAINING.
Evidence ZIP contains probe, actual JSON, proposed matrix, and gate status. Resume: STAGE12_R2_2_READINESS_SAVED_HOLD.


## Current Colab session — T4 device visible, research training still held (9 December 2026)
User-executed Cell 1 passed: frozen bundle parts reassembled and SHA256 matched dd8ce20f2650848133ce4323b00139684b0d4ac8b7db618e8df469244221cee9; manifest/materialization assertions passed. User-executed nvidia-smi returned code 0 and shows Tesla T4, driver 580.82.07, reported CUDA 13.0, 15,360 MiB VRAM, 0 used. This is device visibility only; torch CUDA runtime, package pins/imports and FP16 smoke remain pending.
Historical Stage5 resource freeze recovered from Drive: git SHA 2d4c1c0ac1289a9074dbd08c87ff4862ff48b805, torch 2.11.0+cu128, torchvision .26.0+cu128, Ultralytics 8.4.156, RF-DETR 1.10.1, T4 14.563 GiB. Historical orchestrator status (2026-10-06) reports six YOLO complete, five RF-DETR pending, current Y_RFDETR_s17. Exact notebook review found Cell 9 trains all remaining Stage5 runs and only has YOLO resume logic; incomplete RF-DETR is renamed then restarted. DO NOT run Cell 9 / Run all until checkpoint review and source-independence gate release. Safe next action: Cell 2 only, verify frozen SHA and clean tree; then Cell 3/4 package and torch CUDA verification. Full report: STAGE12_COLAB_T4_SESSION_PREFLIGHT_2026-12-09.md. No training or test inference.


## User Colab GPU allocation confirmed — 9 December 2026
A user-provided screenshot from the active Colab session shows `nvidia-smi` return code 0, NVIDIA Tesla T4, 15,360 MiB total VRAM, 0 MiB used, driver 580.82.07, driver-reported CUDA 13.0, no running processes. This confirms device allocation only; PyTorch CUDA/FP16 and compatibility with historical resource freeze remain pending. The historical Stage5 freeze records T4 14.563 GiB, torch 2.11.0+cu128/CUDA 12.8, SHA `2d4c1c0ac1289a9074dbd08c87ff4862ff48b805`. Current Stage5 Drive orchestrator: six YOLO completed; Y_RFDETR_s17 interrupted/current with metrics through epoch 49; five RF-DETR pending. Notebook Cell8 resumes YOLO only; for existing RF-DETR folder it archives it and starts from scratch. Do not run Cell8 or Run all; preserve RF-DETR checkpoints. Run Cells 2–4 individually, compare actual PyTorch runtime and package versions to freeze. Full record: `STAGE12_R2_2_GPU_ALLOCATION_NVIDIA_SMI_2026-12-09.md`. No training/test evaluation performed by this screenshot.
