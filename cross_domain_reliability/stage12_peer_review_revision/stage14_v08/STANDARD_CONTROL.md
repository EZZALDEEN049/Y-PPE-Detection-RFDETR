# R2.8 • Prospective detection-augmentation control

**17 December 2026. Planning and data checks complete. No control models trained.**

This is a prospective analysis of the same previously examined cohorts. Only the training transformation policy changes by design. This comparison can estimate the combined effect of the chosen augmentation recipe under fixed cohorts and conditions. It cannot establish an isolated causal contribution of class frequency, box quality, source or occlusion. The historical source-overlap limitations apply. This is additional evidence after review, not a preregistered independent test.

## What is ready

The private Stage 5 archive (three parts) passed the original SHA-256 and CRC checks. Rechecking both manifests and comparing labels with all 235 transfer-negative object keys succeeded. The original held-out image counts are 186 for Y and 138 for C. Stage 6 can read matching run IDs under a **separate root**. The original input and output directories are never overwritten by the proposed runner.

The local environment contained no usable CUDA runtime, pinned training installation or initial checkpoint. The preflight returned exit code 2 after verifying the data. Eight offline tests passed against the Stage 5 source and temporary test fixtures. These check the plan, the omitted augmentation overrides, and rejection of missing prerequisites, incomplete records, disabled augmentation, mismatched seeds, mixed training arms and changed checkpoint files. They do not test GPU execution or checkpoint loadability. No remote runtime or paid training was started.

## Proposed comparison

- Six additional YOLO11m runs use each source with seeds 17, 42 and 2026. Each starts from the same pretrained initialization. Keep 100 epochs, 640 pixels, batch 8, two workers, AMP, deterministic mode, no early stop, native automatic optimizer selection and the common final checkpoint.
- The control inherits Ultralytics 8.4.156 detection augmentation defaults by omitting the 15 zero or empty overrides in the original trainer. Keep test-time augmentation off. The inference flag alone does not define training transforms. Record the resolved arguments, the effective optimizer and all installed augmentation dependencies. Review logs for active transformations, skipped augmentations and AMP fallback.
- Before starting, use a writable private working copy of both frozen datasets and a trusted local copy of the original yolo11m.pt. Compare its provenance against the historical initialization where possible. The historical environment reported Python 3.13.15, PyTorch 2.11.0+cu128, CUDA 12.8 and a Tesla T4. The preflight checks basic availability and the framework pin. Inspect deviations from the recorded environment before interpreting a comparison. It does not verify device equivalence or the original initialization by itself.
- Do not tune this recipe, checkpoints, operating threshold or test selection using held-out performance. Store each run privately and keep console logs. A partially trained model is ineligible. Keep an interrupted folder intact for recovery. The runner skips no checks and refuses to overwrite an existing run directory. It does not implement automatic mid-epoch recovery.

## Reproducible entry points

Run from this directory in a full checkout. DATA denotes the extracted h9_v2 directory, INIT denotes the trusted local initial weights, OUT denotes a persistent private directory outside the dataset and original outputs. Use the project training environment. The following commands are for planning, integrity checks and status only.

```bash
python test_standard_control.py -v
python standard_control.py plan
python standard_control.py preflight --data "$DATA" --weights "$INIT"
python standard_control.py status --out "$OUT"
```

Only the following explicit command starts one GPU training run. Set SOURCE to Y or C and SEED to 17, 42 or 2026. Record completion after each run. Repeat only for outstanding cells under the same training environment after reviewing the experimental decision.

```bash
python standard_control.py train-one --domain "$SOURCE" --seed "$SEED" --data "$DATA" --weights "$INIT" --out "$OUT"
```

After six complete, consistent records, inspect the six training logs and final checkpoints. Set EVAL to a fresh private directory. Run the existing evaluator in preflight mode before any new inference.

```bash
python ../../stage6_heldout_evaluation/evaluate_yolo_cross_domain.py --stage5-root "$OUT/stage14_default_detection_augmentation" --y-data "$DATA/Y-PPE-h9-v2/data.yaml" --c-data "$DATA/Construction-PPE-h9-v2/data.yaml" --out "$EVAL" --preflight-only
```

An actual evaluation requires a separate run with the same arguments and the preflight-only option removed. Use the pinned evaluator settings, twelve held-out cells, and a distinct output directory. Confirm the evaluation code against the original logged revision. Do not reuse the control path for baseline results.

## Report after the experiment

Match original and control cells by training domain, test domain and seed. For each source and seed calculate the in-domain minus cross-domain mAP50:95 gap separately for each arm. Report control minus baseline for the gap, each component score and class-specific recall. Negative gap changes alone can reflect worse in-domain performance, so display both scores. Show all three paired seed differences and their descriptive mean for each direction. Report missed-object and false-positive counts using the same fixed matching definition. Do not treat seed repetitions as additional independent sites.

Before updating the paper, check the actual six completion logs and all 12 evaluation rows, record uncertainty with its sampling unit, and revisit every affected claim. For a new version, regenerate manuscript lines, response locations and hashes. Until actual verified results exist, keep the v08 statement that this control was not performed.
