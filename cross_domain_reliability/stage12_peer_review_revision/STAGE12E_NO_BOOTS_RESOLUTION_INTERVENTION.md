# Stage 12E — no_boots input-resolution intervention

**Date:** 9 December 2026  
**Status:** execution PASS; scientific result is no improvement at higher inference resolution  
**Training:** none  
**Evaluator:** original Stage 6 fixed-operating-point evaluator, Git blob SHA `6aca23dbd6a16e60ddce03f682e37c37c50636b9`  
**Runtime:** Ultralytics 8.4.156; CPU inference  
**Checkpoints:** six original Stage 5 YOLO11m final-epoch `last.pt` checkpoints; no checkpoint selection

## Frozen settings

- Target class: `no_boots` (class ID 8)
- Input sizes: 640 × 640 and 960 × 960
- Confidence threshold: 0.25
- NMS IoU: 0.70
- Ground-truth matching IoU: 0.50
- Augmentation: disabled
- Six source checkpoints: Y and C training domains, seeds 17, 42, 2026
- Y-PPE held-out test: 15 positive images, 30 `no_boots` instances
- Construction-PPE held-out test: 5 positive images, 15 `no_boots` instances

The script verified the two frozen manifest fingerprints and the exact positive-image/object counts before inference. Each row below pools TP/FP/FN over the three seeds. Recall mean and SD are calculated across the three seed-specific recalls.

## Results

| Train domain | Test domain | Input | Seeds | TP | FP | FN | Mean recall | SD recall |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| C | C | 640 | 3 | 0 | 0 | 45 | 0.00000 | 0.00000 |
| C | C | 960 | 3 | 0 | 1 | 45 | 0.00000 | 0.00000 |
| C | Y | 640 | 3 | 0 | 0 | 90 | 0.00000 | 0.00000 |
| C | Y | 960 | 3 | 0 | 0 | 90 | 0.00000 | 0.00000 |
| Y | C | 640 | 3 | 0 | 1 | 45 | 0.00000 | 0.00000 |
| Y | C | 960 | 3 | 0 | 1 | 45 | 0.00000 | 0.00000 |
| Y | Y | 640 | 3 | 33 | 3 | 57 | 0.36667 | 0.03333 |
| Y | Y | 960 | 3 | 24 | 10 | 66 | 0.26667 | 0.05774 |

For Y-trained models evaluated on Y-PPE, pooled precision is 33/(33+3) = 0.9167 at 640 and 24/(24+10) = 0.7059 at 960. Pooled F1 is 0.5238 at 640 and 0.3871 at 960.

## Interpretation and limits

1. Increasing inference input size from 640 to 960 did not improve `no_boots` detection in this experiment. Within Y-PPE, pooled TP decreased from 33 to 24, FP increased from 3 to 10, FN increased from 57 to 66, and mean seed recall decreased from 0.3667 to 0.2667.
2. All six cross-domain/domain-C cells had zero TP at both input sizes. This is evidence of persistent `no_boots` failure in the evaluated positive-image subsets, not evidence about all nine classes.
3. The evaluation was restricted to images containing at least one ground-truth `no_boots` object. Therefore FP counts and precision are conditional on this positive-image subset. They are **not** whole-test-set false-positive rates, FPPI, or operational alarm rates.
4. A subsequent paired image-cluster bootstrap was completed for the Y-trained/Y-PPE comparison using 15 image clusters; see [the paired bootstrap report](STAGE12E_NO_BOOTS_PAIRED_IMAGE_BOOTSTRAP.md). It does not add paired uncertainty estimates to the other domain/training cells. The small positive support (15 Y-PPE images and 5 Construction-PPE images) limits precision and generalization.
5. This is a fixed-checkpoint inference-resolution intervention, not a training-resolution, object-scale, data-augmentation, or class-imbalance intervention. It cannot establish the causal contribution of annotation quality or training imbalance.
6. Do not select a new operating resolution based on these held-out test results. Treat this as a prespecified sensitivity analysis if the resolution contrast was fixed before inspection; otherwise label it exploratory and disclose the test-set reuse.

## Reviewer mapping

- **R1.4:** partial additional evidence on inference-resolution sensitivity; annotation/visibility causes and object-scale effects remain unresolved.
- **R2.5:** one targeted intervention completed at inference time; training/data/imbalance interventions remain open.
- **R2.6:** confirms persistent `no_boots` failures across the tested input sizes and domains; does not identify the mechanism or justify claims about absent learned representations.
- **R1.2 / R2.3:** no semantic annotation-consistency evidence added.
- **R2.2 / R2.8:** no additional architecture or standard-training control completed.

## Artifacts reported by the Colab run

- `Stage12_Failure_Diagnostics/no_boots_resolution_per_seed.csv`
- `Stage12_Failure_Diagnostics/no_boots_resolution_summary.csv`
- `Stage12_Failure_Diagnostics/no_boots_resolution_status.json`

The screenshots supplied by the author show the run completed with 24 rows and `NO_BOOTS_RESOLUTION_INTERVENTION: PASS`. The CSV/JSON artifacts themselves were not independently downloaded or re-read during this register update.


## Subsequent paired image-cluster bootstrap

The subsequent Y-trained/Y-PPE paired comparison is documented in [STAGE12E_NO_BOOTS_PAIRED_IMAGE_BOOTSTRAP.md](STAGE12E_NO_BOOTS_PAIRED_IMAGE_BOOTSTRAP.md). The Colab screenshot reports 15 image clusters, three fixed seeds (17, 42, 2026), and 10,000 bootstrap replicates. For 960 minus 640, the reported differences were -0.2108 in precision (95% interval [-0.3756, -0.0455]), -0.1000 in recall ([-0.2963, 0.0889]), and -0.1367 in F1 ([-0.3351, 0.0839]). The precision interval excludes zero; the recall and F1 intervals include zero.

These intervals are conditional on the three fixed checkpoints and the 15 positive Y-PPE image clusters. The raw per-image table and executed source cell have not yet been independently retrieved and audited; do not describe this as a completed independent reproducibility audit.

## Independent count-level audit (9 December 2026)
The original per-seed and summary CSVs were recovered. The Y→C 640 FP count was corrected from 0 to 1; all other aggregate cells agree. The 90-row Y→Y image table independently reproduced the paired bootstrap conclusions. See [independent audit](STAGE12E_PAIRED_BOOTSTRAP_INDEPENDENT_AUDIT.md). The executed Colab source and detector matching were not independently replayed.
