# Y-PPE | Historical results reconciliation

1 January 2027 · Internal evidence review · Historical runs confirmed · No change to [release decisions](EXECUTION_REGISTER.md)

Roboflow version metadata identifies one finished YOLO11m run on version 1 and one finished RF-DETR Small run on version 2 in the two [linked projects](ROBOFLOW_SEER_EVIDENCE_AUDIT_2026-11-22.md). Each generated dataset has 4,875 Train, 468 Validation and 234 Test images. These records do not establish six runs on V4.4.

| Detector and split | mAP50 | Precision | Recall | Evidence |
|---|---:|---:|---:|---|
| RF-DETR Small v2 Validation | 94.0% | 94.4% | 88.0% | Archived Valid dashboard. Training summary values 93.97%, 94.36%, 88% agree after rounding |
| RF-DETR Small v2 Test | 96.2% | 95.2% | 93.4% | Archived Test dashboard and class-aggregate explorer |
| YOLO11m v1 Test | 92.9% | 96.9% | 92.1% | Historical comparison as transcribed in [proposal S4](source_documents/MASTER_PROPOSAL_v3.5.0.md). Original table and raw predictions not independently recovered |

The Test explorer labels 0.46 as the F1 optimum across classes and displays F1 94.2%. Retain this as a historical dashboard point. It does not establish prior Validation selection for the six missing-PPE categories. Do not infer the AP integration policy from this threshold. Do not recompute macro F1 from rounded aggregate precision and recall.

The [export audit](E1_HISTORICAL_COCO_AUDIT_RUN_47711266087.json) found equal RGB-plus-annotation multisets across detector exports for Validation and Test, but only 1,625 matching training items and 3,250 unmatched per export. Each export contains one exact Train/Test RGB hash overlap. These are later exports. They cannot prove the exact training-time contents or quantify performance bias.

A separate seed-17 RF-DETR metrics file contains 53 validation records ending at zero-based epoch 52. Its adjacent hyperparameter file contains an empty object. No verified binding to the V4.4 manifest, 17-class mapping or specified final seeds was established. Keep this record separate.

## Reuse decision

Use historical results for prior-work context and a retrospective audit. For paired error analysis first require both detectors' per-image detections including scores, boxes and labels, complete image rosters, class mapping, split and checkpoint identifiers and evaluation settings. Retrieve saved predictions before considering any new computation. Aggregate screenshots alone cannot support paired resampling. No training, model inference, data release or independent sign-off occurred during this review.
