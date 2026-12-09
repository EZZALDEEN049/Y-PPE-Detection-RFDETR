# Stage 12E — archived per-image prediction sensitivity, 9 December 2026

Status: EXECUTED archive rescoring; full-cohort AP validation PASS. Stage 6 fixed-point geometric rematching NOT performed. No new inference or training; primary frozen test membership and results unchanged.

## Inputs and methods
Recovered all 12 original Stage11E2 NPZ files from university Drive prediction_archives (folder 1BB5IicP7qUepvcQABp391ZkOLCq4VylG), the Stage11E2 validation/status files and Stage6 metrics. NPZ archives contain per-image im_name, TP flags at 10 IoU thresholds, confidence, predicted class and target class; they do not contain raw box coordinates. All 12 ZIP CRC checks passed; exactly 186 Y and 138 C image names, identical within-target order and membership, with per-image class counts matching frozen labels. Total 1,944 model-image records. Verified frozen and similarity archive SHA-256 against recorded values. Six masks are exactly the previous outcome-independent candidate sets (full, Stage11 conservative, Stage12E direct cross-domain train/test, direct within-domain train/test, broad retrieval, union). The union retains 166 Y and 98 C images; no physical removal. All nine classes retain support for all masks.

AP recalculation uses confidence ordering and 101-point precision-envelope integration matching the Ultralytics v8.4.156 compute_ap endpoint convention (duplicate final recall coordinate with zero precision before recall=1). The initial generic AP implementation failed validation; corrected against the actual tagged source, not fitted to expected numbers. Corrected mAP50:95 reproduces all 12 Stage11E2 validation and Stage6 full-cohort values exactly (maximum absolute difference 0); AP50 also exact, AP75 maximum difference versus Stage6 0.00000595149531321115. Preserve that discrepancy; no claim of complete exact AP75 reproduction. Report mean and sample SD of three seed APs. Threshold-filtered archived AP match flags at confidence >=0.25, IoU 0.50 yield TP/FP/FN, pooled P/R/F1/FNR/FPPI, with undefined precision left blank. These are not the Stage6 rematching protocol: 90/108 seed-class TP/FP/FN triples differ in at least one count (23/36 negative-class triples). Do not compare against Stage6 count-allocation bounds as if the estimands were identical. No raw boxes or fresh matching; no threshold tuning.

## All-nine-class mean mAP50:95 and domain gaps
| Mask | Y->Y | Y->C | C->C | C->Y | Y-source gap | C-source gap |
|---|---:|---:|---:|---:|---:|---:|
| Full | .290890 | .120919 | .251668 | .081988 | .169971 | .169680 |
| Stage11 conservative | .288653 | .108051 | .223763 | .083799 | .180603 | .139964 |
| Direct cross-domain train/test | .285824 | .113040 | .232610 | .082703 | .172784 | .149907 |
| Direct within-domain train/test | .291312 | .101259 | .212393 | .083288 | .190053 | .129105 |
| Stage12E broad retrieval | .284425 | .096244 | .209713 | .084075 | .188181 | .125637 |
| Union | .281711 | .093315 | .204279 | .084802 | .188396 | .119477 |

All six masks retain a positive mean AP gap in both directions. Union changes in AP (percentage points): YY -0.918; YC -2.760; CC -4.739; CY +0.281. Gap changes +1.842 and -5.020 pp. These are descriptive post hoc fixed-cohort sensitivity scores, not causal estimates of leakage, certified independent test sets, or inference on retrained checkpoints.

## Union negative-state metrics (archived AP matching, conf >=.25)
| Direction | TP | FP | FN | Precision | Recall | F1 | FNR | FPPI |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| YY |117|35|264|.769737|.307087|.439024|.692913|.070281|
| YC |21|103|279|.169355|.070000|.099057|.930000|.350340|
| CC |3|18|297|.142857|.010000|.018692|.990000|.061224|
| CY |6|0|375|1|.015748|.031008|.984252|0|

Full-cohort negative FNR under this same archive protocol: YY .671717, YC .932039, CC .987055, CY .984848. no_boots union remains zero TP in YC (45 FN), CY (84 FN), CC (45 FN) across three seeds. CY precision=1 represents only six correct predictions and 375 misses across three seeds. FPPI is object-level unmatched predictions/image, not operational alerts.

## Preservation
Restricted Drive archive Stage12E_PRIVATE_archived_prediction_sensitivity_2026-12-09.zip, 27 members, CRC pass, 218445 bytes, SHA256 85d9fc3147206e3dbd51126d3bd66aa2a88934b135ae5a40b5ecf3eb2071c148. Drive file ID 1vmMXraAG0ckTejZoo_0_W-O2uTjCrMea; remote size/hash/parent/shared=false verified. Includes 12 source NPZs, source metadata, original masks, corrected script, initial formula diagnostic, all 144 seed/scope rows and 648 seed/class rows, aggregate/gap CSV, cross-protocol count check, verification JSON. Frozen and similarity ZIP inputs referenced by checksum, not duplicated. Public aggregates contain no sample IDs. Source NPZ hashes recorded now; independent historical per-file digest not established. The current analysis is additional evidence for R1.4/R2.5/R2.6/R2.7, not fulfillment of controlled training or architecture requests. Independent human/source review, raw-box rematching if needed, matched experiments and actual manuscript edits pending. Prior Stage6 bounds remain valid under their own count protocol.
