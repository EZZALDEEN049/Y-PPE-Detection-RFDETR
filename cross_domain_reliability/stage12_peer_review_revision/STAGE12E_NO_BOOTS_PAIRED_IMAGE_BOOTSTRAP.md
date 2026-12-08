# Stage 12E — paired image-cluster bootstrap for no_boots resolution comparison

**Date:** 9 December 2026  
**Comparison:** Y-trained YOLO11m checkpoints evaluated on Y-PPE positive test images  
**Resampling unit:** image cluster  
**Reported unique images:** 15  
**Fixed seeds:** 17, 42, 2026  
**Bootstrap replicates:** 10,000  
**Paired comparison:** true  
**Training performed:** no  
**Threshold tuning performed:** no  
**Notebook status:** `PAIRED_IMAGE_BOOTSTRAP: PASS`

## Results reported by the Colab output

Metrics are pooled across the three fixed seed checkpoints.

| Metric | 640 | 960 |
|---|---:|---:|
| TP | 33 | 24 |
| FP | 3 | 10 |
| FN | 57 | 66 |
| Precision | 0.9166667 | 0.7058824 |
| Recall | 0.3666667 | 0.2666667 |
| F1 | 0.5238095 | 0.3870968 |

Differences are defined as 960 minus 640.

| Metric | Difference | Reported 95% bootstrap interval |
|---|---:|---:|
| Precision | -0.2107843 | [-0.3756025, -0.0454506] |
| Recall | -0.1000000 | [-0.2962963, 0.0888889] |
| F1 | -0.1367127 | [-0.3351119, 0.0838575] |

## Interpretation

1. The point estimates decreased at 960 for precision, recall, and F1.
2. The reported 95% bootstrap interval for the precision difference excludes zero.
3. The reported intervals for recall and F1 include zero. Their point-estimate decreases therefore should not be described as statistically established differences on the basis of these intervals.
4. Increasing inference resolution from 640 to 960 did not improve the observed `no_boots` results in this evaluated subset. The result does not establish why the detections fail.
5. These are conditional precision results from the 15 `no_boots`-positive Y-PPE images. They are not whole-test-set precision, FPPI, or operational false-alarm rates.

## Scope and limitations

- The bootstrap resamples 15 image clusters, not 45 independent images. The three fixed seed predictions associated with an image remain grouped for the paired resolution comparison.
- The interval estimates are conditional on the three already-trained checkpoints. They do not quantify variation from retraining or from a broader seed population.
- Fifteen image clusters provide limited support; 10,000 bootstrap replicates improve Monte Carlo resolution but do not increase the number of independent test images.
- The screenshots show the reported JSON summary and `PAIRED_IMAGE_BOOTSTRAP: PASS`. The executed cell source, per-image input table, and saved CSV/JSON files have not yet been independently retrieved and audited. Accordingly, this record is screenshot-supported, not a complete independent reproducibility audit.
- The screenshot does not establish whether the resolution contrast was prespecified before examining these held-out test results. If it was not, describe the analysis as exploratory and disclose test-set reuse.
- No multiplicity adjustment is reported for the three metrics; interpret the intervals as metric-wise, nominal 95% intervals.

## Reviewer mapping

- **R1.4:** adds paired uncertainty to the inference-resolution sensitivity analysis, but does not isolate object-scale, visibility, or annotation-quality mechanisms.
- **R2.5:** adds evidence for one inference-time intervention only; controlled training/data/imbalance interventions remain open.
- **R2.6:** strengthens the description of persistent `no_boots` failure at the tested resolutions, but does not identify its mechanism.
- **R2.7:** does not provide whole-test-set operational false-alarm evidence because the evaluated subset contains only positive images.

## Provenance

Transcribed from the author-provided Colab screenshots showing the JSON report fields `unique_images=15`, `fixed_seeds=[17,42,2026]`, `bootstrap_replicates=10000`, `resampling_unit="image cluster"`, `paired_comparison=true`, the metric values above, and `PAIRED_IMAGE_BOOTSTRAP: PASS`. Raw per-image records and the executed source cell remain to be checked before claiming full reproducibility.

## Superseding verification update
The original image-level CSV (90 rows) and reported JSON were recovered. The independent count-level audit reproduced all point estimates and closely reproduced the nominal intervals with 100,000 paired resamples. All 15 leave-one-image-out point differences remained negative for each metric. See [independent audit](STAGE12E_PAIRED_BOOTSTRAP_INDEPENDENT_AUDIT.md). Original notebook source and inference matching remain unaudited. Historical limitations above describe the earlier checkpoint.
