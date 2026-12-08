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

## Next planned analysis — not yet executed

A paired image-cluster bootstrap was proposed for the Y-trained / Y-PPE comparison at 640 versus 960. It is **pending**, not a completed result. It requires the original per-image predictions or a verified evaluator workflow that produces paired per-image TP/FP/FN for both resolutions. The Colab screenshots currently available show aggregate results only. Do not report bootstrap confidence intervals until the analysis is actually run and its input/output artifacts are inspected.

The previously proposed Colab cell has not been run or validated against the live notebook namespace; its references to runtime variables and evaluator functions must be checked before execution. Do not treat the draft cell as a reproducible committed analysis script.

## Evidence limitations

The Colab screenshots were inspected, but the run's CSV/JSON outputs were not independently downloaded and re-read when this checkpoint was written. The checkpoint therefore records screenshot-supported results and explicitly preserves that verification limitation.

No manuscript source file was edited by this checkpoint. The revised manuscript and point-by-point response still require final page/line anchors and final integration after remaining empirical decisions are resolved.
