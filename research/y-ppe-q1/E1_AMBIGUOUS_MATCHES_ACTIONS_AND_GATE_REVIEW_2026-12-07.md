# E1 follow-up internal review — 2026-12-07

## Scope
This review follows E1_INTEGRATED_REVIEW_2026-12-07.md and the new E1_CURRENT_RF_INTRA_IMAGE_BOX_DUPLICATE_AUDIT_2026-12-07.json (commit 72ded225dddba3774a3cc500b87a668a1f8e06a4). Current native RF-DETR data, September clean derivative, and historical generated YOLO v1 / RF-DETR v2 must remain separate.

## 1. Four previously ambiguous correction-manifest rows

Source: cross_domain_reliability/stage2_data_audit/results/Y-PPE_v2_conservative_file_correction_manifest_2026-09-19.csv. Re-read current complete Train/Validation/Test rosters and enumerated matches by normalized filename stem and split. The normalization used previously discarded non-ASCII characters, creating TimePhoto collisions and conflating punctuation. The 32-character Roboflow filename suffixes are identifiers in exported names, not independently verified file SHA-256 hashes.

| Component and row | Initial candidates | Current disposition |
|---|---:|---|
| 4, Train TimePhoto export bfbcc836... | 27 | Source ID 6VoOPkvjtr3SefLzUwD3 (TimePhoto_٢٠٢٤١١٠٩_١٥٢٨١٩.jpg) is a plausible candidate from V13, paired with the identified Validation source one second apart by filename timestamp. V13 reports SSIM 0.09738, 246 ORB inliers and non-high automated same-frame classification. Exact Train export correspondence not authenticated. |
| 4, Validation TimePhoto export c3fb1444... | 10 | Mapped at the prior technical-correspondence evidence level to source ID KyVAIRsbyvwqi0NdShr1 (TimePhoto_٢٠٢٤١١٠٩_١٥٢٨٢٠.jpg). V12 ranked dHash best=0, second=28; V15 explicitly records technical_correspondence_sha_verified=true for this exact export filename and source ID. This is previously recorded clean17 technical correspondence, not a new hash or site/scene independence verdict. V15 source-family verdict remains unsigned. |
| 10, Train image_153.jpg export ec39e768... | 2 | Strong candidate zDkY0VBVHxe1BRvK4FZO (640x480) versus other current record 830x1390. V13 pairs the candidate with Validation image_153-1-.jpg, SSIM 0.98378, 771 ORB inliers, dHash distance 1. No exact export-to-ID crosswalk found for ec39e768...; not certified. |
| 17, Train image18.jpeg export a934dee7... | 3 normalized; 2 literal name/extension matches | The third normalized candidate is image_18.jpg, not literal image18.jpeg. Two literal records remain, 275x183 and 183x275, with differing label counts. Exact archive-member identity unresolved; no safe exclusion by current ID. |

Searches for all four full export suffixes were performed in GitHub. Three returned only the correction manifest; the Validation TimePhoto suffix also returned SEER V12/V15/V19 evidence. Read exact relevant rows in V12, V15 and V13 transfer. One of four is technically reconciled using archived evidence (not rehashed now); two have plausible/strong source candidates; one remains two-way ambiguous. Three of four exact export-to-current ID mappings are not authenticated. Do not declare independence based on any of these mappings.

## 2. Intra-image duplicate and near-box audit
Current RF-DETR: 2327 images and 16520 native boxes; 65 excess exact geometric rows in 65 groups across 13 Train images; 3 distinct near-box pairs at IoU >= 0.995 across 3 Train images, after computational collapse of exact geometry. No candidates in Validation or Test under these definitions. 23554 unordered same-class comparisons after exact collapse. All split counts reconcile with current roster evidence. See the machine-readable report for page counts and class totals. Exact geometric grouping ignores auxiliary metadata; retain originals and use a documented deterministic correction on a derivative only after candidate manifest and protocol freeze. No visual adjudication of three near pairs was performed. No per-row candidate manifest was retained in this pass; a new deterministic extraction with IDs/row signatures is required before correction. Do not equate current native 65 with September export-level 68 exact rows. No deletion applied.

## 3. GitHub Actions feasibility
Inspected .github/workflows/y-ppe-v2-clean-stage2-audit.yml and cross_domain_reliability/stage2_data_audit/download_roboflow_dataset.py. Existing workflow uses ubuntu-latest, ROBOFLOW_API_KEY from GitHub Actions secrets, workflow_dispatch, read-only repository permission, temporary runner storage, and SDK download of MASTER v2 in YOLOv11 format. Existing workflow does not target the historical COCO pair and does not compute original ZIP SHA-256. The earlier documented successful run 35470939201 has no artifacts returned by the current artifact-list request (no assertion about the reason). No historical archive has been recovered via GitHub Actions during this review. Existing secret reference is not proof that the secret still exists or grants access to both public projects.

Recommended isolated E1 workflow (design only, not implemented or triggered):
- Target only master-fylfq/altayyar-0oflt-lafos-qqauz-ty5nh/1 and softyyemen/altayyar-0oflt-lafos-qqauz/2, format COCO.
- Use existing secret only inside a restricted runner; never expose key, signed URL, or headers in logs or commits. Verify secret availability and export authorization without printing values.
- Obtain original ZIP bytes from the version-specific export link; hash as received before any extraction. An SDK-extracted or re-zipped directory is not the historical export ZIP.
- Use safe ZIP member validation, CRC, duplicate member/path checks, class mapping and COCO referential integrity. Expected counts are metadata checks, not pass assumptions. Compute per-split byte and decoded RGB hashes and cross-version multiset comparisons, then check near duplicates and provenance. Preserve archive provenance, timestamp and export version; any regeneration is a limitation.
- Produce only approved audit metadata, compact aggregate reports and restricted evidence manifests; never publish images, credentials, or temporary links. Do not train or infer.
- Use an explicitly scoped workflow_dispatch or authorized narrow push trigger. Current connector exposes read/run-artifact and rerun-existing-job methods but no dispatch-new-workflow action. A separately approved scoped execution route is needed; re-running the unrelated September workflow is not an equivalent experiment.

## 4. Scientific source independence
The prior integrated review records 50/50 V13 Train/Validation pair IDs present in current splits, 7 high-priority automated candidates and explicit three video source-name groups spanning splits. Earlier September manifest documents visual leakage and conservative exclusions in a different clean derivative. The new technical TimePhoto mapping does not remove source-family uncertainty. No new image bytes, acquisition-group attestations or authenticated historical split membership were obtained. Therefore independence is not established and evidence weighs against assuming it. No claim of absence of leakage.

## 5. Internal independent-style decision
- Critical C1 OPEN: historical raw COCO archive possession, hashes and exact historical membership unresolved.
- Critical C2 OPEN: cross-split source-family/video relationships unresolved in current and historical scope; prior clean derivative pass cannot transfer.
- Major M1 PARTIAL: one prior technical match identified, three exact historical correction-export mappings unresolved.
- Major M2 detection COMPLETE within current native geometry; correction OPEN: 65 extra exact rows, 3 near pairs. Per-row manifest and visual review required before any deletion.
- Major M3 OPEN: semantic completeness and full cross-workspace equivalence unresolved.
- Minor boundary issue unchanged. Distinguish all scopes in the manuscript.

E1 NOT PASSED. E2 and E3 HOLD. No original image/annotation/split changes, new dataset versions, training, or inference. No new publication progress percentage assigned. Next: implement and test an isolated raw archive audit route, capture row-level correction candidates on a frozen snapshot, resolve remaining mappings and source families, and re-review. This is an internal independent-style review, not external human peer review.
