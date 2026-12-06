# E1 execution checkpoint — 2026-12-07

## Current native annotation correction candidates
- Consolidated candidate manifest: correction_candidates/E1_CURRENT_RF_TRAIN_CORRECTION_CANDIDATES_2026-12-07.json, commit e4098cfce98460e90f2537b93f77bf3a6b804af3.
- All 1625 Train images and 11897 boxes re-read. 65 distinct candidate exclusion rows with box IDs across 13 images; three near pairs in three images. All counts and IoUs reconcile with the previous audit. Seven page files were re-read and consolidated.
- Exact geometry grouping and first-row keep are proposed derivative-only rules. Full metadata and revision/row identity must be revalidated before application. Near cases require visual adjudication. No deletions or writes to Roboflow performed.

## Historical COCO execution
- Audit script: tools/audit_historical_coco.py, commit b90cfdf7e09e4532939a62695bf32d07c1ed3050.
- Local Python compilation and synthetic archive self-test passed. Local Git blob hash 378d782053139d133ab0620c480b2c3e4ee74067 matches fetched GitHub blob exactly.
- Workflow: .github/workflows/y-ppe-e1-historical-coco-audit.yml, commit 8d7cb599791f78ccdb1c89590ae4885176f0cf92.
- Explicitly scoped main-branch push of the new workflow triggered run 47711266087, job 146277238446. At the last status check, checkout, Python setup, pinned dependency installation and synthetic self-test succeeded; historical retrieval/audit was in progress; aggregate artifact was not yet available.
- This establishes ability to start the workflow and execute its synthetic tests, not successful historical downloads or validation of the live secret. No real archive SHA-256 or split comparisons have yet been retrieved. Only aggregate evidence is configured for artifact upload; no raw images or secret values.
- Audit version 1 checks ZIP paths/CRC, COCO references, per-split class/count/dimension and box properties, image byte and decoded RGB hashes, and cross-version image/label multiset parity. It does not yet adjudicate perceptual near duplicates or source-family independence. Fresh export hashes do not prove byte identity with an original training-time export. The script aborts safely on version ID mismatch; live endpoint compatibility is not yet verified.
- Trigger design: manual dispatch plus a narrowly scoped push of the workflow file on main; no PR trigger, no training, read-only repository permission.

## Gate
E1 NOT PASSED; E2/E3 HOLD. Inspect actual workflow status and aggregate report before interpreting any historical result. No new progress percentage. No external peer-review claim.
