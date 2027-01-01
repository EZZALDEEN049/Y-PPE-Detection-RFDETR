# Historical evaluation recovery | 1 January 2027

Follow-up to the [historical results reconciliation](HISTORICAL_RESULTS_RECONCILIATION_2027-01-01.md). This is a retrospective evidence update only. [E1/E2 remain on hold](EXECUTION_REGISTER.md). No training or new inference.

## What was recovered

- The RF-DETR Small v2 legacy evaluation returned sparse confusion counts by image at 11 Validation and 12 Test thresholds. All 7,956 image–threshold records reconciled against the historical per-image 17-class label counts. The reconstructed Test matrix at 0.46 matched the separately retrieved platform matrix. The geometry endpoint reported that version-scoped geometry could not be attributed to the selected evaluation. These are assigned counts, not raw scored boxes.
- Fresh RF-DETR v2 and YOLO11m v1 exports matched the [registered hashes](E1_HISTORICAL_COCO_AUDIT_RUN_47711266087.json). The 468 Validation and 234 Test encoded-image and class-box multisets matched across the two historical exports. One exact image hash crossed Train and Test in both. This does not prove the training-time archive composition.
- All 234 historical test images matched V4.4 by decoded RGB. Per-image class counts agreed but 992 of 1,131 boxes had at least one coordinate difference. Maximum absolute coordinate discrepancy was 0.5 pixels after within-image, within-class minimum-cost assignment using the maximum component difference as cost. Never transfer old matches to V4.4 as a fresh evaluation.

## Decision

Historical RF-DETR error rates and image-conditional resampling were reproducible without a GPU. The private analysis used the historical all-class Validation optimum of 0.48 for description, with a separate 0.50 check. The available threshold set does not establish the proposed six-class search. The Test optimum of 0.46 was used for matrix verification only. The manuscript draft and image records remain private.

The YOLO11m project is in master-fylfq. The connected evaluation inventory did not expose its version-1 evaluation. Request the existing evaluation export from that workspace, including the model/version, Validation and Test rosters, class order, matching settings, scored boxes or per-image confusion cells at documented operating points, and empty-image records. A second set of comparable cells would permit paired analysis of archived assignments only. Re-matching and independent AP calculation require scores and geometry.

Neither a completed multi-seed comparison nor new model superiority is supported. Verify the full thesis, the earlier conference article and overlap with SEER-PPE before treating an error audit as a separate contribution.
