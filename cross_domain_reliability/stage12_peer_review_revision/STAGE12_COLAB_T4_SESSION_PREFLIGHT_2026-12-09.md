# Colab T4 session preflight — 9 December 2026

Status: GPU DEVICE VISIBLE; PyTorch CUDA and RF-DETR compatibility NOT YET VERIFIED. No training or test inference executed.

## Observed current session evidence
User executed notebook Cell 1 successfully (51 s): Google Drive mounted at /content/drive; three frozen bundle parts were reassembled (90.0, 90.0, 70.6 MiB); SHA256 = dd8ce20f2650848133ce4323b00139684b0d4ac8b7db618e8df469244221cee9; manifest.jsonl for Y-PPE-h9-v2 and Construction-PPE-h9-v2 and materialization summary existence assertions passed; output: FROZEN DATA BUNDLE REASSEMBLY: PASS. Cell explicitly states no model training and no held-out test evaluation.

User executed nvidia-smi diagnostic: return code 0; Tesla T4 visible; driver 580.82.07; nvidia-smi reports CUDA version 13.0; total GPU memory 15,360 MiB; 0 MiB used; 0% utilization; temperature 40C. This establishes NVIDIA device visibility only. nvidia-smi CUDA version is not the PyTorch CUDA runtime version. torch.cuda.is_available(), torch.version.cuda, cudnn, FP16 operation and package imports remain untested.

## Historical frozen resources recovered from Drive
Existing Stage5 resource freeze JSON: status FROZEN_BEFORE_TRAINING, frozen 2026-09-21, git SHA 2d4c1c0ac1289a9074dbd08c87ff4862ff48b805; frozen software torch 2.11.0+cu128, torchvision 0.26.0+cu128, ultralytics 8.4.156, rfdetr 1.10.1, roboflow 1.5.0, PyYAML 6.0.3. Historical hardware selection: one Tesla T4, 14.563 GiB, compute capability 7.5, CUDA runtime 12.8, cuDNN 91900. Frozen RF-DETR policy: physical batch 1, grad accumulation 16, workers 2, FP16, 640, 100 epochs, EMA, last_ema.pth. This is a historical freeze, not evidence current runtime has those software versions.
Existing Drive orchestrator_status.json (last modified 2026-10-06): Stage 5 RUNNING; six YOLO runs completed; five RF-DETR runs pending; current_run Y_RFDETR_s17; held_out_test_evaluation_performed=false. Treat as historical state until reconciled with run folders and manifests.

## Notebook safety review
Reviewed exact source of Stage5_CrossDomain_PPE_Colab_FIXED_v2.ipynb.
- Cell 2 checks both historical freeze and status files, then checks out the exact frozen SHA above (detached); no training.
- Cell 3 installs pinned requirements before importing torch; then verifies package pins and import smoke.
- Cell 4 verifies torch CUDA, exactly one GPU, >=14 GiB, and writes structured GPU report.
- Cell 5 checks frozen fingerprints and creates RF-DETR train/valid/test layout views (script states no test evaluation; inspect adapter policy before running if needed).
- Cell 6 writes final pretraining report; no training.
- Cell 8 reuses historical freeze and requires matching SHA.
- Cell 9 is the training orchestrator for all 12 Stage5 runs. It skips runs with valid completion manifests and has YOLO-only resume logic. An incomplete RF-DETR canonical folder is renamed as interrupted and the RF-DETR run is started again; it does NOT resume RF-DETR checkpoint. Therefore DO NOT execute Cell 9 / Run all until interrupted RF-DETR artifacts are inspected and the source-independence release gate is resolved.

## Current action gate
Allowed next steps: execute Cell 2 only; verify HEAD equals 2d4c1c0ac1289a9074dbd08c87ff4862ff48b805 and clean working tree; then Cell 3 and Cell 4 only, review actual torch CUDA runtime and FP16 operation; then Cell 5/6 after confirming adapter does not copy test imagery into training view. No training orchestrator.
Research training remains HOLD pending independent source/scene decision and explicit protocol release. Existing historical run status and the Stage12 R2.2 proposed protocol are distinct; do not silently treat Stage5 matrix as completed R2.2 evidence or create a new resource freeze.


## Stage 5 RF-DETR S17 recovery audit — 9 December 2026
Recovered three distinct Y_RFDETR_s17 attempts from Drive; histories must not be merged. Latest canonical attempt started 2026-10-06T12:49:30Z, torch 2.11.0+cu130/CUDA13.0, T4; metrics.csv max logged epoch index 49 and last validation epoch index 48; last.ckpt (513,487,121 bytes) and periodic .ckpt files exist, but no last_ema.pth or run_manifest_post.json. Older attempts: Sep21 cu128 reached logged epoch index17; Oct5 cu130 reached index33. All six YOLO run manifests use torch2.11.0+cu128/CUDA12.8. Therefore later RF-DETR attempts deviate from original resource freeze and YOLO runtime. Exact pinned RF-DETR 1.10.1 upstream source (release commit e3fc287) supports model.train(..., resume=last.ckpt) and trainer.fit(ckpt_path=...), with full optimizer/scheduler state and metrics.csv history preservation; use same original output_dir. Current Stage5 notebook orchestrator resumes YOLO only and restarts incomplete RF-DETR from scratch. DO NOT run orchestrator for Y_RFDETR_s17. Adapter copies test split into RF-DETR view, but training script sets run_test=False; no held-out evaluation is evidenced. Full audit: STAGE5_RFDETR_S17_CHECKPOINT_RECOVERY_AUDIT_2026-12-09.md. No training, checkpoint modification, test inference, or manuscript edit. Next: execute notebook Cell 2 only, then Cell 3/4 runtime checks, then read-only checkpoint inspection; author decision required on cu130 deviation and research gate before resuming.
