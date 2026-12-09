# V42-C2-L — Closure execution plan
Date: 2026-12-10 (Asia/Aden)

## Objective
Close the remaining V42-C2-L gates using evidence, without reopening completed work, repeating the V42-C2-F live smoke, changing the source dataset, or consuming inference credits before explicit authorization.

## Current gate ledger

| Gate | Current state | What is required to close it |
|---|---|---|
| L1 — Manuscript ethics disclosure | **CLOSED** by author decision using the prior Y-PPE study approach | Keep the approved wording consistent. Do not claim formal approval, waiver or exemption. Reopen only if the target journal or competent authority explicitly requires a formal determination. |
| L2 — Source rights and permissions | **OPEN** | Complete a private source-by-source register. For each source group, record evidence reference, rights holder, research use, cloud processing, derived figures, publication, attribution and redistribution scope. Use CLEARED / RESTRICTED / EXCLUDE / PENDING decisions. |
| L2b — Roboflow processing terms | **OPEN** | Verify the actual account/workspace data-processing, retention, deletion, access and training-use settings/terms. General product terms alone do not prove the workspace's settings or the source-specific permission scope. |
| L3a — Offline connector adapter and historical response replay | **CLOSED within stated scope** | Do not repeat the 2-call smoke or offline tests already accepted. |
| L3b — Host-to-runner StageStore bridge | **OPEN / BLOCKED** | Recover the exact private V42-C2-K ZIP and inspect its code/schema/tests; verify the package hash before extraction; run fixture-only end-to-end persistence, restart, idempotency, cap and fail-closed tests. |
| L3c — Root, cap and schedule authorization | **OPEN** | Author explicitly approves the exact frozen root, cap, request order, models, thresholds, and failure policy in a written execution record. Preparation is not authorization. |
| V42-C3 pilot | **NOT STARTED / HOLD** | May start only after L2, L2b, L3b and L3c are closed. Keep Test protected and describe the pilot as retrospective/development-exposed feasibility, not independent validation. |

## Separate Stage12E annotation/split-audit workstream

The Stage12E V02 ZIP was subsequently located in the connected university Drive and directly verified on 2026-12-10: 2,893,802 bytes, 21 members, ZIP CRC passed, and SHA-256 exactly `e4b94571d47dafb2fb36aa8426210092bb0d045ea500a3a43493d6118ad93359`. It contains the SD/CD contact sheets, membership files, relation records and aggregate audit evidence described below. It does not contain the original Stage 2 ND pair-level review bundles/contact sheets.
- `Stage12E_PRIVATE_full_dataset_split_similarity_2026-12-09_v02.zip`
- 2,893,802 bytes; 21 members
- SHA-256 `e4b94571d47dafb2fb36aa8426210092bb0d045ea500a3a43493d6118ad93359`
- SD/CD Contact Sheets, membership files and image-relationship records
- Original ND bundles required for Stage 2 are absent.

This is **not** the V42-C2-K connector package. The Stage12E ZIP has now been directly inspected and verified. The archive does not contain the historical Stage 2 ND pair-level contact sheets/manifests. The earlier Y-PPE Stage 2 PASS remains valid for its original dHash/source-prefix scope; the ND crosswalk and the newer Stage12E source/scene independence questions remain separate unresolved items.

## Exact artifacts needed next

1. **V42-C2-K private connector ZIP**
   - Expected size: 28,461 bytes
   - Expected SHA-256: `981c845c38e46ba9f76f1c9d6240dc528d671940c531e5972590852c863b6999`
   - Required to inspect original `native_connector.py`, StageStore, response ledger, manifest and tests.
2. **Stage12E archive**
   - **RECOVERED AND VERIFIED**; no further upload required.
   - Size: 2,893,802 bytes; 21 members; ZIP CRC passed.
   - SHA-256: `e4b94571d47dafb2fb36aa8426210092bb0d045ea500a3a43493d6118ad93359`.
3. **Original ND bundles**
   - Not found in the inspected Drive folders/search or current GitHub Actions artifacts.
   - Required only to reconstruct the historical pair-level Stage 2 ND crosswalk/contact-sheet evidence; do not recreate the old adjudications from memory or substitute Stage12E contact sheets.
4. **Restricted rights evidence**
   - Source-specific licences/permissions and any correspondence establishing research, cloud-processing and publication scope. Do not upload sensitive permission records to public GitHub; provide redacted copies or a private evidence index.

## Execution order
1. Keep L1 closed; reconcile any old documents that still imply a mandatory new ethics application.
2. Close L2/L2b from source-specific documentary evidence and actual Roboflow account settings. Exclude or restrict uncleared sources rather than assuming blanket permission.
3. Recover and hash-verify the C2-K package; inspect it safely; run fixture-only host-to-StageStore bridge tests. No new inference calls.
4. Obtain explicit author approval of the exact root/cap/schedule and verify the attempt ledger before any new call.
5. Run V42-C3 only after all gates pass; persist each attempt and stop on unknown outcome, schema drift or cap.
6. Stage12E archive inspection is complete. Continue a targeted offline search for the original ND bundles; if unrecoverable, issue a documented scope amendment that preserves the historical Stage 2 PASS only within its original scope and treats Stage12E source/scene findings as a separate unresolved limitation.

## Non-negotiable safeguards
- No repeated V42-C2-F smoke calls.
- No direct HTTP substitute for the authenticated native connector.
- No image, credential, personal data or permission form committed to public GitHub.
- No raw Test access for development or tuning.
- No model inference, training, image transfer or credit spend before explicit approval.
- No false closure: a gate is CLOSED only when its specified evidence is inspected and recorded.

## Immediate user action
The Stage12E ZIP is already recovered and verified. The only missing binary input for C2-M is the exact V42-C2-K ZIP (28,461 bytes; SHA-256 `981c845c38e46ba9f76f1c9d6240dc528d671940c531e5972590852c863b6999`). The original ND bundle remains not found after Drive/GitHub searches; continue from offline backup if available. Source-rights evidence must be reviewed privately or through a redacted evidence index.


## Read-only Roboflow project inventory snapshot (2026-12-10)
The connected Roboflow workspace `softyyemen` was inspected read-only. No images, annotations, versions, projects, models, or settings were changed.

### Existing source project
- Project: `softyyemen/altayyar-0oflt-lafos-qqauz` (ALTAYYAR)
- Current project image count: 2,327; unannotated: 0
- Current splits: Train 1,625 / Valid 468 / Test 234
- Latest listed version: v4, 2,327 images, same split counts, generation complete.
- Labels include `Child` (312 annotations), `Persons` (2,374), and the PPE classes.
- This snapshot does not independently establish image rights, annotation correctness, or source independence.

### Research project
- Project: `softyyemen/y-ppe-h9-v2-research` (Y-PPE-h9-v2-Research)
- Project image count: 1,592; unannotated count reported: 1,591
- Project split summary: Train 1,236 / Valid 356 / Test 0
- Latest listed version: v1, 1,591 images, Train 1,235 / Valid 356, generation complete.
- This is a distinct project/version from ALTAYYAR. Do not assume it is the approved final dataset or that its membership exactly matches the 2,193-image V4.4 record without a manifest-level reconciliation.

### Required reconciliation before closure
Compare the frozen manuscript/source manifest and the V4.4/Stage12 evidence against the two live project inventories by stable image IDs and hashes. Determine which Roboflow project/version is the actual frozen source for the manuscript and for each experiment. Do not modify either project during reconciliation. Treat the 1,591 unannotated count and the differing project totals as an audit discrepancy to explain, not as an error to silently fix.
