#!/usr/bin/env python3
"""Read-only GPU/runtime discovery and tiny CUDA-kernel smoke test for E2.

Run this in the intended Colab/GPU runtime. It does not load model weights,
instantiate a detector, read dataset images, train, or run inference.
"""
from __future__ import annotations

import argparse
import importlib.metadata
import json
import os
import platform
import shutil
import subprocess
import sys
import time
import traceback
from pathlib import Path
from typing import Any


def package_version(name: str) -> str | None:
    try:
        return importlib.metadata.version(name)
    except importlib.metadata.PackageNotFoundError:
        return None


def nvidia_smi() -> dict[str, Any]:
    try:
        p = subprocess.run(
            [
                "nvidia-smi",
                "--query-gpu=name,driver_version,memory.total,memory.free,compute_cap",
                "--format=csv,noheader,nounits",
            ],
            capture_output=True,
            text=True,
            check=True,
            timeout=15,
        )
        rows = []
        for line in p.stdout.strip().splitlines():
            parts = [x.strip() for x in line.split(",")]
            if len(parts) == 5:
                rows.append({
                    "name": parts[0],
                    "driver_version": parts[1],
                    "memory_total_mib": int(float(parts[2])),
                    "memory_free_mib": int(float(parts[3])),
                    "compute_capability": parts[4],
                })
        return {"available": True, "gpus": rows, "stderr": p.stderr[-1000:]}
    except Exception as exc:
        return {"available": False, "error": f"{type(exc).__name__}: {exc}"}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, default=Path("e2_gpu_runtime_report.json"))
    args = parser.parse_args()

    report: dict[str, Any] = {
        "status": "INCOMPLETE",
        "scope": "Hardware/runtime discovery and tiny synthetic CUDA-kernel smoke only.",
        "training_invoked": False,
        "inference_invoked": False,
        "model_instantiated": False,
        "model_weights_loaded": False,
        "dataset_images_accessed": False,
        "test_split_accessed": False,
        "environment": {
            "python": sys.version,
            "python_executable": sys.executable,
            "platform": platform.platform(),
            "machine": platform.machine(),
            "processor": platform.processor(),
            "disk_root_free_bytes": shutil.disk_usage("/").free,
            "environment": {
                k: os.environ.get(k)
                for k in ("CUDA_VISIBLE_DEVICES", "CUBLAS_WORKSPACE_CONFIG", "CUDA_HOME", "LD_LIBRARY_PATH")
            },
            "packages": {
                "torch": package_version("torch"),
                "torchvision": package_version("torchvision"),
                "ultralytics": package_version("ultralytics"),
                "rfdetr": package_version("rfdetr"),
                "pycocotools": package_version("pycocotools"),
                "numpy": package_version("numpy"),
            },
        },
        "nvidia_smi": nvidia_smi(),
    }

    try:
        import torch
        report["torch"] = {
            "version": torch.__version__,
            "cuda_build": torch.version.cuda,
            "cudnn_version": torch.backends.cudnn.version(),
            "cuda_available": bool(torch.cuda.is_available()),
            "device_count": int(torch.cuda.device_count()),
            "torch_jit_script_available": callable(getattr(torch.jit, "script", None)),
            "cudnn_deterministic": bool(torch.backends.cudnn.deterministic),
            "cudnn_benchmark": bool(torch.backends.cudnn.benchmark),
            "matmul_allow_tf32": bool(torch.backends.cuda.matmul.allow_tf32),
            "cudnn_allow_tf32": bool(torch.backends.cudnn.allow_tf32),
        }

        try:
            import torchvision
            report["torchvision"] = {
                "version": torchvision.__version__,
                "nms_operator_available": hasattr(torchvision.ops, "nms"),
            }
        except Exception as exc:
            report["torchvision"] = {"import_error": f"{type(exc).__name__}: {exc}"}

        try:
            from rfdetr.models.postprocess import PostProcess
            report["native_imports"] = {"rfdetr_postprocess": "PASS"}
        except Exception as exc:
            report["native_imports"] = {"rfdetr_postprocess": f"FAIL: {type(exc).__name__}: {exc}"}
        try:
            from ultralytics.utils.nms import non_max_suppression
            report.setdefault("native_imports", {})["ultralytics_nms"] = "PASS"
        except Exception as exc:
            report.setdefault("native_imports", {})["ultralytics_nms"] = f"FAIL: {type(exc).__name__}: {exc}"

        package_versions = report["environment"]["packages"]
        framework_compatibility = {
            "ultralytics_pin_match": package_versions["ultralytics"] == "8.4.156",
            "rfdetr_pin_match": package_versions["rfdetr"] == "1.10.1",
            "torch_jit_script_available": report["torch"]["torch_jit_script_available"],
            "torchvision_import_success": "import_error" not in report.get("torchvision", {}),
            "rfdetr_postprocess_import_success": report.get("native_imports", {}).get("rfdetr_postprocess") == "PASS",
            "ultralytics_nms_import_success": report.get("native_imports", {}).get("ultralytics_nms") == "PASS",
        }
        framework_compatibility["all_required_checks_pass"] = all(framework_compatibility.values())
        report["framework_compatibility"] = framework_compatibility

        if not torch.cuda.is_available():
            report["status"] = "GPU_NOT_AVAILABLE_IN_THIS_RUNTIME"
            report["limitations"] = [
                "No CUDA device is visible; no GPU feasibility, VRAM, or CUDA kernel result is established.",
                "This report does not authorize training or inference.",
            ]
        else:
            device_reports = []
            for index in range(torch.cuda.device_count()):
                props = torch.cuda.get_device_properties(index)
                free_bytes, total_bytes = torch.cuda.mem_get_info(index)
                device_reports.append({
                    "index": index,
                    "name": props.name,
                    "total_memory_bytes": int(props.total_memory),
                    "free_memory_bytes": int(free_bytes),
                    "allocated_memory_bytes_before_smoke": int(torch.cuda.memory_allocated(index)),
                    "reserved_memory_bytes_before_smoke": int(torch.cuda.memory_reserved(index)),
                    "compute_capability": [int(props.major), int(props.minor)],
                    "multi_processor_count": int(props.multi_processor_count),
                })
            report["devices"] = device_reports

            torch.cuda.reset_peak_memory_stats()
            torch.manual_seed(20261230)
            x = torch.randn((512, 512), device="cuda", dtype=torch.float32)
            y = torch.randn((512, 512), device="cuda", dtype=torch.float32)
            start = time.perf_counter()
            z = x @ y
            torch.cuda.synchronize()
            elapsed_ms = (time.perf_counter() - start) * 1000.0
            if not torch.isfinite(z).all().item():
                raise RuntimeError("CUDA matrix multiplication produced non-finite values")
            report["cuda_smoke"] = {
                "matrix_shape": [512, 512],
                "dtype": "float32",
                "operation": "synthetic matrix multiplication only",
                "elapsed_ms": elapsed_ms,
                "peak_memory_allocated_bytes": int(torch.cuda.max_memory_allocated()),
                "finite_output": True,
            }

            try:
                import torchvision
                boxes = torch.tensor(
                    [[0.0, 0.0, 20.0, 20.0], [1.0, 1.0, 21.0, 21.0], [100.0, 100.0, 120.0, 120.0]],
                    device="cuda",
                    dtype=torch.float32,
                )
                scores = torch.tensor([0.95, 0.80, 0.90], device="cuda", dtype=torch.float32)
                keep = torchvision.ops.nms(boxes, scores, 0.5)
                torch.cuda.synchronize()
                report["cuda_nms_smoke"] = {
                    "operator": "torchvision.ops.nms",
                    "kept_indices": [int(i) for i in keep.detach().cpu().tolist()],
                    "expected_count": 2,
                    "passed": int(keep.numel()) == 2,
                }
                if int(keep.numel()) != 2:
                    raise RuntimeError("CUDA torchvision NMS returned an unexpected result")
            except Exception as exc:
                report["cuda_nms_smoke"] = {"passed": False, "error": f"{type(exc).__name__}: {exc}"}
                raise

            if not framework_compatibility["all_required_checks_pass"]:
                report["status"] = "GPU_RUNTIME_FRAMEWORK_INCOMPATIBLE"
            else:
                report["status"] = "GPU_RUNTIME_SMOKE_PASS_NOT_E2_PASS"
            report["limitations"] = [
                "A small CUDA kernel smoke is not a detector feasibility run and does not establish full-model VRAM or throughput.",
                "No detector model, checkpoint, dataset image, training, or inference was used.",
                "A separate authorized feasibility pilot and finite resource ceiling are still required after E1/E2 release.",
            ]

        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(json.dumps(report, indent=2, allow_nan=False) + "\n", encoding="utf-8")
        print(json.dumps({"status": report["status"], "cuda_available": report["torch"]["cuda_available"], "framework_compatibility": report.get("framework_compatibility")}))
        return 0 if report["status"] in ("GPU_NOT_AVAILABLE_IN_THIS_RUNTIME", "GPU_RUNTIME_SMOKE_PASS_NOT_E2_PASS") else 2

    except Exception as exc:
        report["status"] = "GPU_RUNTIME_PREFLIGHT_FAILED"
        report["error_type"] = type(exc).__name__
        report["error"] = str(exc)[:2000]
        report["traceback"] = traceback.format_exc()[-8000:]
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(json.dumps(report, indent=2, allow_nan=False, default=str) + "\n", encoding="utf-8")
        print(json.dumps({"status": report["status"], "error": report["error"]}))
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
