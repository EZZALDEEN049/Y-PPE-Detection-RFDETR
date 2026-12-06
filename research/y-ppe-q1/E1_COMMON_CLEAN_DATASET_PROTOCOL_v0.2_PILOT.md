# Y-PPE common clean-data protocol v0.2 — operational quarantine pilot
Date: 2026-12-07
Status: operational pilot specification, NOT the final frozen scientific cohort.

## Inputs and evidence
Use MASTER unaugmented v2 COCO archive SHA-256 da96b70a95f527d3e3168d31358f093a74a5d5df5de72b9e3e8e494890c26543 as a canonical reference for this pilot. RF v3 reference has identical per-split byte/RGB/RGB+label signature multisets (V2.1), not identical ZIP bytes. No historical augmentation parentage or acquisition independence established. Preserve both source projects, original archives and all historical test labels.

## Pilot rule (conservative sensitivity, not final source adjudication)
Use script tools/e1_candidate_review_pilot_v3.py (commit 48a2b435ff7ef5fa7be1a6985bc711021cc10038). Audit reference exact RGB and all cross-split dHash64 <=8 edges. Bridge 77 historical candidate pairs by exact RGB and split; include all ambiguous exact-content matches, never infer identity from normalized names alone. Incorporate prior 65-row/24-component manifest only if exact split+export name matches; preserve prior 39 non-test exclusions. Join three documented video-prefix groups. Compute connected components and quarantine records below the highest protected split (test > valid > train), retaining all Test records. Every quarantine is reversible and logged; dHash flag is not a confirmed leakage verdict. No model-performance-based selection. A later scientifically justified cohort may retain reviewed false positives, but requires a new documented rule and audit, not silent changes.

## Label policy
On retained Train rows only, collapse identical full COCO annotation payload excluding annotation ID, retaining first row and logging both IDs and signature. No geometry, class, semantic label, Validation or Test label changes; near boxes not deleted. This export-level rule is distinct from 65 native geometry candidates and earlier YOLO-format corrections. This pilot does not authorize any edits to Roboflow or final Q12 policy amendment.

## Materialization and acceptance
Build an ephemeral ZIP on authorized CI; do not publish raw image/label archives in public GitHub. Preserve exact Test image bytes and full Test COCO JSON byte-for-byte. Verify membership, reference integrity, dimensions, class supports, exact/near cross-split screen and named-video separation. Store metadata-only ledgers and audit results. Reduced-resolution review sheets are transferred only as authenticated AES-GCM ciphertext with a locally generated public-key-wrapped session key; the private key remains local; no clear images or credentials in GitHub. Do not use CI job success as E1 passage. Final cohort must separately resolve source-family evidence, scope of claims, Q12 correction authorization, and independent reviewer approval. Unknown sources remain unknown. No training, inference or threshold selection.

## Gate
E1 NOT PASSED; E2/E3 HOLD. This is a provisional sensitivity derivative only. Final protocol v1.0 and cohort freeze require evidence review and documented approval.
