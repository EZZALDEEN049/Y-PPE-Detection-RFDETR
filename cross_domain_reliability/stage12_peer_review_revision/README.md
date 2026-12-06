# Stage 12 CPU execution gate — RINENG-D-26-23702

Original reference commit: `83b20fd28e567a0022934821718f78e55d37a6c3`. This branch is independent of main. No changes to original primary results.

The workflow starts on a push affecting the Stage 12 CPU script/workflow on this branch, or a manual dispatch when registered. Two separate jobs: (1) recompute archived aggregate filtering and image-level boundary intervals; (2) reconstruct frozen datasets using the original Stage 5 materializer and existing Roboflow secret, verify actual image/label digests and class support, export only an aggregate JSON. No image/label files, raw source logs, API keys or model weights may be uploaded. The GitHub repository is public.

`PASS_RECORDED_AGGREGATES_ONLY` is not a new inference result. The image-level exact interval is conditional on independent exchangeable class-positive images and fixed models, not an interval for object-weighted failure. Scene dependence remains unresolved. Composition analysis is descriptive, not filtering-performance sensitivity.

`PASS_DATASET_INTEGRITY_ONLY` does not verify checkpoints, historical hashes, 100-epoch training logs, or GPU. The preflight gate remains open until those checks succeed. The original reconstruction process may fail if credentials, dependency versions or source data have changed. Do not bypass fingerprints or alter test membership. No training or held-out inference is launched here. Human annotation validation, RF-DETR feasibility, standard training, and additional performance analyses require separate protocols and evidence. Do not merge into main automatically.
