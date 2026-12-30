# E2 GPU runtime preflight — Colab instructions

**Purpose:** record the actual target GPU/runtime before authorizing any feasibility pilot. This is a hardware discovery and small CUDA-kernel smoke test only.

**Important:** this check does not train, run detector inference, instantiate a model, load weights, or access any dataset image or Test data. It does not install or upgrade packages. Do not use this script to change the environment.

## 1. Open the intended Colab runtime

1. Open the exact Colab notebook/runtime intended for the eventual experiment.
2. Select the GPU runtime type you intend to use.
3. Connect to the runtime.
4. Do not run training, inference, or dataset loading.

## 2. Clone the project and run the report

In a Colab cell:

\`\`\`bash
!git clone --depth 1 https://github.com/EZZALDEEN049/Y-PPE-Detection-RFDETR.git
%cd Y-PPE-Detection-RFDETR
!python research/y-ppe-q1/tools/e2_gpu_runtime_preflight.py --out /content/e2_gpu_runtime_report.json
\`\`\`

If the repository is already present, run only the Python command from its root.

The script records:
- Python, PyTorch, TorchVision, Ultralytics, RF-DETR, NumPy and pycocotools versions.
- CUDA build, cuDNN, driver, GPU model, compute capability, total/free VRAM and visible device count.
- \`torch.jit.script\` availability required by RF-DETR 1.10.1.
- Native RF-DETR postprocessor and Ultralytics NMS imports.
- CUDA matrix-multiplication and TorchVision CUDA NMS smoke tests.
- Current deterministic/cuDNN/TF32 flags and selected environment variables.

The script intentionally does not set the final deterministic flags or choose a GPU-hour budget.

## 3. Return the report

Upload \`/content/e2_gpu_runtime_report.json\` to the private project evidence folder:

\`Y-PPE_Q1_E1_E2_Evidence_Archive_2026-12-30\`

or attach the JSON report to the project conversation. Preserve the raw report; do not manually edit its fields.

## 4. Interpretation

- \`GPU_RUNTIME_SMOKE_PASS_NOT_E2_PASS\`: a CUDA device and the tested kernels are available, and the required pinned detector packages/imports match. This does not establish full-model memory feasibility or authorize training.
- \`GPU_NOT_AVAILABLE_IN_THIS_RUNTIME\`: no CUDA device is visible in the selected runtime.
- \`GPU_RUNTIME_FRAMEWORK_INCOMPATIBLE\`: one or more pinned package/API checks failed. Do not install a newer PyTorch without a versioned compatibility review; RF-DETR 1.10.1 requires \`torch.jit.script\`.
- \`GPU_RUNTIME_PREFLIGHT_FAILED\`: inspect the recorded error/traceback.

After receiving the report, separately estimate full-model memory using architecture metadata, approve a finite GPU-hour ceiling and accounting rules, freeze the complete environment, and obtain E1/E2 release before any pilot. This preflight is not a training authorization.
