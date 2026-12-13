# Independent audit of Reviewer 2, Comment 8 (R2.8)

Date: 14 December 2026  
Repository: EZZALDEEN049/Y-PPE-Detection-RFDETR  
Branch: revision/stage12  
Disposition: **PARTIALLY ADDRESSED; STANDARD-AUGMENTATION CONTROL UNFULFILLED**

## 1. Original reviewer request

The reviewer requested a control experiment using a standard training strategy and a clearer explanation for selecting final-epoch `last.pt` rather than validation-selected `best.pt` as the primary evaluation checkpoint.

## 2. Evidence inspected

- G06 §2.3, §3.7, §4.1, and Table 7.
- Supplementary Methods §§S3 and S9.
- G07 response R2.8.
- Six Stage 5 run folders: `Y_YOLO_s17`, `Y_YOLO_s42`, `Y_YOLO_s2026`, `C_YOLO_s17`, `C_YOLO_s42`, and `C_YOLO_s2026`.
- All six `args.yaml` files, pre/post run manifests, console logs, and final `results.csv` files.
- Stage 11D checkpoint-sensitivity protocol, runner, preflight/status JSON, 12-cell CSV, group summary, best-vs-last comparison, and seed-gap CSV.
- Pinned Ultralytics 8.4.156 source: `data/build.py`, `data/dataset.py`, `data/augment.py`, and `cfg/default.yaml`.

No new model training, held-out inference, threshold tuning, or checkpoint selection was performed for this audit. Existing run records and sensitivity outputs were reopened and checked.

## 3. Training configuration audit

All six run manifests identify YOLO11m, the expected dataset fingerprint for their source domain, seeds 17/42/2026, 100 epochs, 640 input, batch 8, workers 2, pretrained initialization, AMP, no early stopping, and the same Ultralytics/PyTorch/CUDA runtime. All six console logs resolve `optimizer=auto` to AdamW with learning rate 0.000769, momentum 0.9, and weight decay 0.0005 for decayed parameter groups. All six final `results.csv` files contain 100 epoch rows.

`Y_YOLO_s2026` is the one resumed run: its post-run manifest records `resumed_from_checkpoint=true` and `resume_source_epoch=73`; its console log states continuation from epoch 74 through 100; its final CSV contains 100 epoch rows. The dataset fingerprint, seed, and 100-epoch schedule are unchanged. This is one continued run, not a seventh run or a new seed.

### Augmentation semantics

The saved `args.yaml` files contain `augment: false`, zero-valued detection augmentation parameters, and `augmentations: []`. The `augment: false` field is the test-time augmentation setting in Ultralytics 8.4.156; it is not the switch that disables the training transform pipeline. The pinned `build_yolo_dataset` source sets `augment=(mode == 'train')`; the training transforms are constructed, but the relevant detection transform probabilities are zero. The `v8_transforms` source passes the explicit empty `augmentations` list to `Albumentations`; because it is an empty list rather than `None`, no default custom Albumentations transforms are inserted. `auto_augment` and `erasing` are classification-only settings and do not apply to detection. Thus the primary recipe is accurately described as a no-stochastic-detection-augmentation recipe, but the saved `augment: false` flag must not be used as the justification.

## 4. Checkpoint-policy sensitivity audit

The Stage 11D status JSON reports `STAGE11D_BEST_CHECKPOINT_SENSITIVITY_COMPLETE`, `training_performed=false`, `test_informed_tuning=false`, and 12 evaluation cells. The preflight JSON lists all six `best.pt` checkpoint paths and confirms the frozen test-image counts (186 Y-PPE and 138 Construction-PPE) and unchanged evaluation settings.

The 12-cell summary CSV contains exactly six checkpoints × two test domains. The four group-summary rows each contain three seeds. All six seed-level mAP50:95 gaps are positive:

| Training domain | Seed 17 | Seed 42 | Seed 2026 |
|---|---:|---:|---:|
| Y-PPE | 0.1865 | 0.1971 | 0.1882 |
| Construction-PPE | 0.1671 | 0.1668 | 0.1774 |

The mean `best.pt` mAP50:95 gaps are approximately 0.191 for Y-PPE training and 0.170 for Construction-PPE training. The corresponding `last.pt` gaps are also positive. Therefore the aggregate transfer-gap conclusion is not eliminated by validation-selected checkpoint policy. Class-specific recall remains checkpoint-sensitive, as already shown in G06 Table 7.

`last.pt` is a common final-epoch endpoint after the fixed 100-epoch schedule; `best.pt` is selected by validation. The run records do not preserve a contemporaneous author statement explaining the original preference for `last.pt`. The current manuscript appropriately presents the final-epoch endpoint as a methodological distinction and does not claim it is universally superior.

## 5. Remaining unfulfilled component

No separate standard-augmentation control run was found in the six-run experiment or the accessible Stage 11D outputs. The `best.pt` analysis changes checkpoint policy only and is not an augmentation control. Consequently, robustness to a conventional stochastic-augmentation training recipe remains untested.

## 6. Audit decision

- R2.8: **Partially addressed.**
- Training configuration and six-run optimizer consistency: verified from all six logs/manifests.
- Final-epoch completion: 100 rows in each of six final training CSVs; Y seed 2026 resumed from epoch 73 and completed to 100.
- Augmentation statement: clarified against pinned Ultralytics 8.4.156 source; active detection augmentation probabilities are zero and custom augmentation list is empty.
- `best.pt` sensitivity: all 12 cells complete; all six seed-level aggregate gaps positive; no training or test-informed tuning.
- Standard-augmentation control: **not completed**.
- Historical original rationale for choosing `last.pt`: not preserved; do not invent it.
- No training or held-out inference was repeated for this audit.
- R2.8 is the final numbered Reviewer 2 comment present in the current G07 response. No R2.9 comment is present in the response file; after the author decision on the standard-augmentation control, proceed to the revision-wide consistency and submission-gate audit.