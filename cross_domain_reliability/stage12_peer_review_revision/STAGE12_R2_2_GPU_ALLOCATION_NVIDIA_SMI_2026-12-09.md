# Stage 12 R2.2 — Colab GPU allocation observed, 9 December 2026

Evidence source: user-provided screenshot from the active notebook `Stage5_CrossDomain_PPE_Colab_FIXED_v2.ipynb`, Cell 2 output. This is a record of the displayed runtime output, not an independent remote execution by the assistant.

## Observed NVIDIA-SMI output
- Command path: `/opt/bin/nvidia-smi`
- Return code: 0
- GPU 0: NVIDIA Tesla T4
- VRAM: 0 MiB used / 15,360 MiB total
- GPU utilization: 0%
- Temperature: 40 C
- Power: 12 W / 70 W
- Driver: 580.82.07
- NVIDIA-SMI reported CUDA compatibility: 13.0
- No running GPU processes.

Conclusion: a physical T4 is allocated to the user's active Colab session. This closes only the GPU-device-visibility gate. It does not yet prove PyTorch CUDA availability, FP16 operation, package compatibility, free VRAM under workload, or training feasibility. The CUDA 13.0 shown by nvidia-smi is the driver-supported CUDA level, not the PyTorch runtime version; obtain the latter from notebook Cell 4.

## Historical Stage 5 Drive state inspected before proceeding
Existing `Stage5_Resource_Freeze/stage5_resource_freeze.json` records T4, 14.563 GiB, compute capability 7.5, PyTorch 2.11.0+cu128 and CUDA runtime 12.8, repository SHA `2d4c1c0ac1289a9074dbd08c87ff4862ff48b805`. Existing `Stage5_Baselines/orchestrator_status.json` remains `RUNNING`: all six YOLO runs marked completed; current run `Y_RFDETR_s17`; five RF-DETR runs pending. Its `Y_RFDETR_s17/train/metrics.csv` reaches epoch 49 and contains `last.ckpt` plus checkpoint_39. Another interrupted `C_RFDETR_s17` attempt is present.

Critical notebook safeguard: Cell 8 is the Stage 5 twelve-run orchestrator, not the new Stage 12 R2.2 run orchestrator. Its explicit resume logic handles interrupted YOLO only. For an existing RF-DETR run directory, it renames the directory as interrupted and starts a new run; it does not resume the RF-DETR checkpoint. Therefore do NOT run Cell 8 or Run all. Preserve existing RF-DETR checkpoints.

## Safe next steps
Run Cells 2, 3, 4 individually and inspect outputs. Cell 2 must pin the repository to the historical resource-freeze SHA. Cell 3 installs pinned Stage5 application packages (does not pin torch/torchvision); Cell 4 records actual torch/CUDA/cuDNN and asserts one GPU with >=14 GiB. Compare actual software/runtime to the historical freeze before any training. Cell 5 creates a layout view including train, validation and test file entries (it does not evaluate test); this is the old Stage5 layout, not the separate train/validation-only R2.2 view. Do not run Cells 7–8 until the old Stage5 continuation decision is explicit. No training or held-out evaluation was performed in the screenshot.

## Current status
GPU visibility: PASS (user screenshot).
PyTorch CUDA/FP16: PENDING.
Software/runtime vs historical freeze: PENDING.
Data loader and synthetic smoke: PENDING.
Source/scene independence: NOT ESTABLISHED; independent sign-off pending.
R2.2 research training: HOLD.
