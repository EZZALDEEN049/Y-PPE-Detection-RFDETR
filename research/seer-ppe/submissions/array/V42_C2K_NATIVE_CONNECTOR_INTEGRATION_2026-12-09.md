# V42-C2-K — Native Roboflow connector integration and response preservation
Date: 2026-12-09. This record closes offline adapter integration and historical response replay only. It does not authorize or report V42-C3 live pilot execution.

## Decisions adopted
1. Accept the already completed V42-C2-F two-call live compatibility smoke (2026-12-07); do not repeat either model call.
2. No additional inference calls were made during this integration.
3. Retain the authenticated native Roboflow connector as the selected connection route; do not silently substitute YOLO26s or direct HTTP.
4. Integrate the benchmark transport contract with a `RoboflowNativeConnectorTransport` callback and an append-only SQLite structured-response store.
5. Defer the expanded pilot until institutional ethics/rights gates and exact-root/budget authorization are satisfied.

## Source and root preparation
- Original Validation source preflight: 4/4 exact raw SHA-256, decoded RGB SHA-256, byte length and dimensions matched the frozen V38-B records.
- Prepared native-connector-specific root: `c232c3d2280bc99b2a207227f17ba5299bb7ec2209aac5959acf2cb8624c3174`.
- 1,296 stage-1 generation requests; stage 2 derives up to 1,152 evaluation requests after real stage-1 outcomes; nominal total 2,448; proposed pilot attempt cap 2,498 (50 unused).
- The root is PREPARED, NOT APPROVED. No image was sent during preparation.

## Native connector bridge and persistence
The adapter accepts an injected callback that maps to Roboflow `models_infer(model_id, image=<base64 JPEG>, confidence=0.20, overlap=0.50)`. It wraps the structured tool return in the benchmark capture envelope, validates resolved model ID/package, ONNX FP32 metadata, dimensions, classes, confidence, box geometry and unique detection IDs, and stores the canonicalized structured result with SHA-256. The structured connector result is not HTTP wire bytes. The internal 200 value is a success sentinel, not an observed HTTP status.

The two existing V42-C2-F responses were replayed into a private SQLite ledger:
- RF-DETR Small: 5 predictions; package `7ee34fce76456d9ff4cfe6e7049aad1e`.
- YOLO11m: 5 predictions; package `9cabe999151428d2e2e9fb145a75c813`.
- 2/2 stored responses validated; 2/2 response hashes rechecked; SQLite `PRAGMA integrity_check=ok`.
- No new model calls, no credits used.
- Prior smoke used an asset URL; exact provider-ingress image bytes were not independently verified. Do not claim byte-identical live ingress from that smoke.

## Software tests
- Native connector adapter tests: 5/5 passed.
- Existing benchmark/preflight/selection regression tests: 44/44 passed.
- Tests were run in separate invocations. A later combined 49-test invocation exceeded the interactive execution time limit; it is not reported as a successful combined run.
- The adapter's fake-callback test passed the same JPEG base64 to both model paths and verified that the StageStore captured two structured responses. This is an offline integration test, not a new live inference.

## Material execution limitation
The current ChatGPT runtime exposes the native Roboflow MCP connector to the orchestration layer but does not expose it as a local Python callable to the on-disk benchmark process. The adapter and callback contract are implemented and tested, and the previous real connector outputs are persisted. However, the full Python benchmark has not yet been driven end-to-end by the native connector. A host-side orchestration bridge is still required. Do not describe this as a completed 2,448-call native run.

## Remaining gates
1. Use the ethics and image-governance disclosure adopted from the prior Y-PPE study. This closes manuscript disclosure only; no formal institutional approval, waiver or exemption is claimed. Reopen institutional routing only if required by the target journal or competent authority.
2. Retain source-specific permission/licence evidence for processing and any redistribution. The author's affirmative attestation of prior external-image licence checks is recorded, but documents were not independently inspected.
3. Verify Roboflow remote-processing, retention, deletion and access terms for the actual account and data scope.
4. Supply/enable the host-side connector-to-runner bridge without re-running the completed smoke calls.
5. Authorize the exact root and budget explicitly. No new V42-C3 inference is authorized by this report.
6. Treat the pilot as retrospective and development-exposed feasibility, not independent confirmation or model-superiority evidence.

## Files
- [Native connector package] is provided privately to the author as a ZIP; it contains code, tests, response ledger, root manifest and replay report, but no source photographs or credentials.
- Package SHA-256: `981c845c38e46ba9f76f1c9d6240dc528d671940c531e5972590852c863b6999`.
- SQLite SHA-256: `0fe8e989817b7391535fd0d08051794d4211dd8ded781cb53763bf1d56df4339`.
