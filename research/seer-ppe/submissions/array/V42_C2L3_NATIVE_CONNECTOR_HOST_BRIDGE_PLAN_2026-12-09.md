# V42-C2-L3 — Native connector host-bridge and offline verification plan
**Status:** Adapter and offline tests pass; full host-to-runner execution remains unavailable in the current runtime. No live inference performed in this phase.

## Verified implementation
- `native_connector.py` accepts a callback matching the authenticated Roboflow `models_infer` connector and normalizes the structured return into the benchmark capture envelope.
- It validates resolved model identity/package, ONNX FP32 metadata, image dimensions, class/confidence/box geometry and unique detection IDs.
- It stores canonicalized structured tool-return JSON with SHA-256 in the append-only SQLite evidence store.
- The existing two V42-C2-F connector responses were replayed and validated: RF-DETR Small and YOLO11m, 5 detections each, 2/2 response hashes rechecked, SQLite integrity `ok`.
- Structured MCP tool returns are not HTTP wire bytes. The adapter's internal success sentinel is not a measured HTTP status.
- The original smoke used a source asset URL; byte identity at provider ingress was not independently demonstrated.

## Independent offline tests run in the current environment (2026-12-09)
| Suite | Tests | Result |
|---|---:|---|
| Native connector adapter | 5 | 5 passed |
| Preflight and mask generation | 10 | 10 passed |
| Selection and ranking | 10 | 10 passed |
| Earlier engine regression run recorded in package log | 44 | 44 passed in its separate historical invocation |
A later combined invocation exceeded the interactive timeout after the native connector suite had passed; it is not counted as a successful combined run. No inference call or network request was part of these tests.

## Actual bridge boundary
The adapter requires a callable host callback. The current ChatGPT orchestration runtime exposes the native Roboflow connector at the tool layer but does not expose it as an importable local Python callable to the benchmark process. Conversely, the Python runner can access local original image files but cannot invoke the ChatGPT MCP connector itself. The current integration therefore supports offline replay and mock callback tests, not a full end-to-end live run.

## Safe bridge design for the authorized phase
1. Keep the selected transport as the authenticated native Roboflow connector. Do not silently fall back to direct HTTP or YOLO26s.
2. Use a host orchestrator with access to both the authorized source image bytes and the native connector. The orchestrator must compute and record the input SHA-256 before each request, encode the exact frozen bytes, call `models_infer` with the frozen model ID and thresholds, and preserve the complete structured tool return plus request/response timestamps.
3. Pass each response envelope to the existing StageStore validator; reject missing model/package metadata, unexpected classes, malformed geometry, ambiguous identity, or duplicate request keys. Persist request and response hashes, source ID, model package, protocol version, and terminal status.
4. Use one request at a time or a strictly bounded queue; no automatic retries. A failed/unknown call consumes an attempt and is recorded. Stop immediately at the authorized cap or on schema drift.
5. Keep images and credentials out of GitHub. Only approved derived evidence and pseudonymized records may be committed.
6. Run a zero-inference dry run against the frozen manifest and stored V42-C2-F fixtures before authorizing the pilot.

## Unresolved prerequisite
The current host does not yet provide a secure, tested bridge that joins local source bytes, native connector calls and the Python StageStore in one execution. A host environment or supported orchestration adapter must be supplied. Do not describe the bridge as completed until a real end-to-end test has passed without invoking the models again; use a dry-run fixture or recorded response fixture for that test.

## Pilot hold
The root `c232c3d2280bc99b2a207227f17ba5299bb7ec2209aac5959acf2cb8624c3174` is prepared, not authorized. The manuscript-level ethics disclosure has been closed by adoption of the prior Y-PPE approach; no formal institutional approval, waiver or exemption is claimed. Reopen institutional routing only if required by the journal or competent authority. No new inference is permitted until source-specific rights and remote-processing scope are documented and the exact root, cap and call schedule are separately approved.
