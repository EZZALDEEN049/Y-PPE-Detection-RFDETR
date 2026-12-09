# Stage 5 RF-DETR S17 checkpoint recovery audit
Date: 2026-12-09. Status: RECOVERY_CANDIDATE_IDENTIFIED; NO RESUME EXECUTED; NO TEST EVALUATION.

## 1. Drive evidence recovered
Stage5_Baselines orchestrator_status.json (last modified 2026-10-06T12:49:27Z) records:
- status RUNNING; six YOLO runs completed;
- pending: Y_RFDETR_s42, Y_RFDETR_s2026, C_RFDETR_s17, C_RFDETR_s42, C_RFDETR_s2026;
- current_run Y_RFDETR_s17;
- held_out_test_evaluation_performed=false.
Current canonical folder Y_RFDETR_s17 (Drive folder ID 1I6XBFVUZDHR7i0Z6sCg1ncLZq3UQyUma) last modified 2026-10-06T12:49:30Z. It contains run_manifest_pre.json (1038 bytes), train/metrics.csv (31,565 bytes), train/last.ckpt (513,487,121 bytes), checkpoint_39.ckpt, checkpoint_29.ckpt, checkpoint_19.ckpt, checkpoint_9.ckpt (each 513,487,121 bytes), checkpoint_best_ema.pth (128,458,623 bytes), hparams.yaml, TensorBoard events. It has no run_manifest_post.json and no last_ema.pth in the full folder listing. Thus this attempt is not complete under its frozen final-EMA checkpoint policy.
Manifest for this canonical attempt: run_id Y_RFDETR_s17, Y-PPE-h9-v2, seed 17, epochs 100, resolution 640, physical batch 1, grad_accum 16, workers 2, fp16, use_ema true, run_test false, SHA 2d4c1c0ac1289a9074dbd08c87ff4862ff48b805, started 2026-10-06T12:49:30.665827Z, torch 2.11.0+cu130, CUDA runtime 13.0, Tesla T4, CUDA available true. rfdetr field is "unknown" in manifest (instrumentation limitation); frozen resource JSON pins RF-DETR 1.10.1.
Metrics.csv parsed locally: max logged epoch index 49; last validation row is epoch index 48, step 3821, EMA mAP50 0.8463924, EMA mAP50:95 0.4648517, F1 0.8318418, precision 0.8687258, recall 0.7999913. These are training-validation logs only, not held-out test results. The exact epoch stored in last.ckpt has not yet been inspected by torch.load.

## 2. Three distinct attempts — do not merge their histories
- Earlier attempt, preserved as Y_RFDETR_s17_interrupted_20261005T232304Z (folder ID 1wlSLCoXk2krcovZh7gC34TFPoj4apfNh): manifest started 2026-09-21T18:13:19Z, torch 2.11.0+cu128, CUDA 12.8; metrics max epoch index 17, last validation epoch index 16. Its train folder has last.ckpt, checkpoint_9.ckpt and checkpoint_best_ema.pth; no final last_ema.pth.
- Second attempt, preserved as Y_RFDETR_s17_interrupted_20261006T124921Z (folder ID 1x4YMnTtvY6qBrBGUML1K6gKwYRn80OuY): manifest started 2026-10-05T23:23:13Z, torch 2.11.0+cu130, CUDA 13.0; metrics max epoch index 33, last validation epoch index 32. It has last.ckpt, checkpoint_29.ckpt, checkpoint_19.ckpt, checkpoint_9.ckpt and checkpoint_best_ema.pth; no final last_ema.pth.
- Latest canonical attempt (above): started 2026-10-06T12:49:30Z, torch 2.11.0+cu130, CUDA 13.0; max logged epoch index 49, last validation epoch index 48.
All three are fresh attempts with epoch logs restarting at 0 and separate run_manifest_pre timestamps, not one continuous resumed history. Keep each attempt separate; use only the latest canonical attempt as the candidate for completion. Older attempts are provenance, not epochs to concatenate.

## 3. Environment drift relative to the original freeze
Original Stage5 resource freeze (2026-09-21) records torch 2.11.0+cu128, torchvision 0.26.0+cu128, CUDA runtime 12.8, T4, repo SHA 2d4c1c0ac1289a9074dbd08c87ff4862ff48b805.
All six YOLO run_manifest_pre files were independently read: torch 2.11.0+cu128, CUDA 12.8, Tesla T4. Three C-YOLO runs used repo SHA 2d4c1c0ac1289a9074dbd08c87ff4862ff48b805; three Y-YOLO runs used parent SHA 18995d1067a5c9aeabf79169cfb6ee9312aee7b2 (the intervening 2d4c1c0 commit added only the orchestrator patch log file).
The first RF-DETR attempt matches the freeze (cu128); the two later fresh RF-DETR attempts use torch 2.11.0+cu130/CUDA 13.0. This is a documented software-runtime deviation from the resource freeze and from the YOLO runs. Do not overwrite or silently edit the original freeze. The current user Colab screenshot shows T4, driver 580.82.07, nvidia-smi CUDA 13.0, 15,360 MiB VRAM; this does not prove PyTorch runtime. Cell 3/4 must verify torch.__version__ and torch.version.cuda before any recovery.
For within-RF-DETR continuation, matching the latest attempt's torch 2.11.0+cu130 runtime is preferable to changing runtime mid-run. The cross-architecture runtime difference must be disclosed/considered; strict same-runtime comparison would require re-running RF-DETR from epoch 0 under the frozen cu128 stack, retaining all current checkpoints as provenance. Author/protocol decision required before choosing.

## 4. Resume feasibility — verified against exact RF-DETR 1.10.1 source
The pinned release is 1.10.1 (release commit e3fc287). Its exact source has TrainConfig.resume; RFDETR.train forwards kwargs into TrainConfig and calls trainer.fit(..., ckpt_path=config.resume or None). It explicitly distinguishes full trainer checkpoints last.ckpt/checkpoint_<epoch>.ckpt (optimizer and scheduler state) from lightweight .pth files. Therefore the full last.ckpt is the correct candidate for continuing training, not checkpoint_best_ema.pth.
The 1.10.1 trainer contains _preserve_csv_history_across_resume to retain existing metrics.csv rows on resume. The resume must use the exact original output_dir: /content/drive/MyDrive/Stage5_Baselines/Y_RFDETR_s17/train, which is also the parent directory of last.ckpt. This allows callback best-score state to restore where present. The original training args must remain unchanged: dataset_dir=<same RF-DETR Y-PPE view>, epochs=100, batch_size=1, grad_accum_steps=16, resolution=640, device=cuda, num_workers=2, seed=17, aug_config={}, scale_jitter=False, early_stopping=False, use_ema=True, amp_dtype=fp16, run_test=False, tensorboard=True, plus resume=<absolute path to last.ckpt>. No test inference.
Official references: RF-DETR v1.10.1 release notes (https://github.com/roboflow/rf-detr/releases); exact source commit e3fc287 in roboflow/rf-detr, src/rfdetr/detr.py and src/rfdetr/training/trainer.py.

## 5. Notebook hazard and data-view note
Exact notebook source reviewed. Its Stage5 orchestrator (notebook Cell 9) implements checkpoint resume only for YOLO. For an incomplete RF-DETR run directory, it renames that directory to an interrupted folder and launches a fresh RF-DETR training run; it does not pass resume=last.ckpt. Do NOT execute that orchestrator for Y_RFDETR_s17. Use a separate guarded recovery path after environment verification.
The pinned RF-DETR adapter creates train, valid, AND test folders in rfdetr_views, copying/linking all three split memberships and bytes. The trainer call has run_test=False, and all manifests report test_evaluation_performed=false; nevertheless test images are physically present in the adapter view. This is not evidence that they were trained on or evaluated, but it is weaker physical isolation than the separate Stage12 train/valid-only view. For resuming the existing run, keep its exact dataset view and explicitly preserve run_test=False; do not change dataset membership mid-run. Any stricter isolation redesign requires a separately versioned experiment, not a silent change to this run.

## 6. Next safe actions
1. User runs notebook Cell 2 only; verify HEAD equals frozen SHA and clean working tree.
2. Run Cell 3 and Cell 4 only; verify exact PyTorch runtime, torchvision and RF-DETR pins, one T4, >=14 GiB, torch.cuda.is_available and FP16 CUDA op. Compare with latest run manifest (2.11.0+cu130).
3. Run Cell 5/6 only if dataset fingerprints and train/valid view checks pass. Cell 7 should reuse the original resource freeze; never overwrite it.
4. Run a read-only checkpoint inspection in Colab (checkpoint epoch/global_step/optimizer/scheduler/callback state and SHA256). Do not train yet.
5. After author decision on the runtime deviation and research gate, use guarded RF-DETR 1.10.1 resume with same output_dir and full last.ckpt; then verify final epoch 99, last_ema.pth, hash and run_manifest_post. No test evaluation.
6. Only then proceed to the remaining five RF-DETR seeds; each new run needs environment and output manifests. The old orchestrator should be amended or bypassed because its RF-DETR resume behavior is unsafe for interrupted attempts.

No training, checkpoint modification, test inference, or manuscript edit performed during this audit.
