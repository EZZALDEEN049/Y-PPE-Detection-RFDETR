# Supplementary File S1 — Target-matched PPE detector perturbation and spatial-map results

**Associated manuscript:** Cross-Resolution Consistency of Target-Matched Perturbation Sensitivity Maps for Personal Protective Equipment Detection  
**Target journal:** Array (Elsevier).  
**Status:** V40 working supplement — author and publication-rights sign-off pending

## S1.1. Reproducibility and interpretation

The experiment uses an unchanged 17-class RF-DETR Small detector, with confidence threshold 0.20, provider overlap setting 0.50, and same-class IoU≥0.50 target matching. Its 459-image current-source validation cohort measures object detections; it is not an independent external site test. Ten frozen PPE detector target instances were selected from eight development-exposed images (four Train and four Valid). At both grid resolutions, a target's score after each perturbed inference was the confidence of its uniquely matched same-class detection, or zero when no match remained; ambiguous matches were left unresolved.

One-cell gray occlusion used RGB(127,127,127). The 8×8 test comprised 64 cells per image and the 4×4 test 16 cells. After normalizing each signed target score drop by its exact cell-area fraction, four 8×8 child cells were aligned to each corresponding 4×4 cell using exact source pixel boundaries; the area-weighted average fine-grid signed sensitivity was compared with the direct coarse-grid signed sensitivity. Ties used average ranks (Spearman) and tie corrections (Kendall τ-b), while top-four ranking ties used row-major order. Negative values were preserved for spatial statistics. All coefficients are descriptive, because image cells and multiple targets from some images are not independent.

The source numerical assets, algorithms, runtime ledgers and independent checks are retained in the project's V30, V33-B, V34-A and V34-B source archives at the research commit. The 8×8 and 4×4 inference totals were 1,068 and 496 calls respectively. There was no new inference for figure generation. Raw identifiable worker images are not included in this supplement and their public use or sharing is **not** claimed authorized.

## S1.2. Complete ten-target map-level agreement table

| Figure | Frozen source and target class | Spearman ρ | Kendall τ-b | Top-four overlap |
|:--|:--|--:|--:|:--:|
| S1 / H01 | Train A — No Face Mask | 0.5471 | 0.4167 | 3/4 (75%) |
| S2 / H02 | Train B — Gloves | 0.6019 | 0.5272 | 3/4 (75%) |
| S3 / H03 | Train C — No Safety Boots | 0.5548 | 0.4268 | 3/4 (75%) |
| S4 / H04 | Train C — Face Masks | **0.2295** | **0.1514** | **0/4 (0%)** |
| S5 / H05 | Train D — Hard Hat | 0.5765 | 0.4667 | 2/4 (50%) |
| S6 / H06 | Validation image V01 — No Gloves | 0.5382 | 0.4000 | 3/4 (75%) |
| S7 / H07 | Validation image V02 — Safety Boots | 0.6265 | 0.5500 | 3/4 (75%) |
| S8 / H08 | Validation image V03 — No Face Mask | 0.6324 | 0.4500 | 3/4 (75%) |
| S9 / H09 | Validation image V03 — Safety Vests | 0.6794 | 0.5333 | 3/4 (75%) |
| S10 / H10 | Validation image V04 — No Safety Boots | 0.4294 | 0.3167 | 3/4 (75%) |

These values were copied from the machine-validated V34-B figure report. Per-target numbers are rounded for presentation; the primary archived computations used unrounded values. Mean signed area-normalized ρ=0.5416 and τ-b=0.4239; mean top-four overlap 2.6/4 (65%). The H04 (Train C, Face Masks) target has no top-four overlap. The common figure color scale is symmetric at ±15.470900859749108, with 17/800 displayed cell values saturated *only for color visualization*; ranking/correlation operations never use the saturated display values.

## S1.3. Original-source validation reference class distribution

The following 17-class box counts are the current single-curator reference for the full M0 original-source validation cohort and its predeclared M2 metadata-sensitivity subset. They are *not* a prospective second-annotator assessment.

| Original detector class | M0 GT | M0 TP | M0 FP | M0 FN | M2 GT |
|:--|--:|--:|--:|--:|--:|
| Animal | 66 | 66 | 9 | 0 | 60 |
| Child | 31 | 29 | 8 | 2 | 28 |
| Face Masks | 80 | 74 | 27 | 6 | 69 |
| No Hard Hat | 56 | 55 | 9 | 1 | 50 |
| No Safety Boots | 93 | 85 | 41 | 8 | 82 |
| Soft Hat | 60 | 57 | 12 | 3 | 54 |
| Hard Hat | 388 | 377 | 39 | 11 | 330 |
| No Safety Vest | 160 | 156 | 42 | 4 | 146 |
| Pants | 207 | 201 | 62 | 6 | 185 |
| No Face Mask | 280 | 269 | 51 | 11 | 253 |
| No Safety Attire | 87 | 80 | 25 | 7 | 75 |
| No Gloves | 328 | 308 | 115 | 20 | 298 |
| Gloves | 278 | 250 | 80 | 28 | 240 |
| Safety Boots | 365 | 337 | 105 | 28 | 315 |
| Safety Vests | 315 | 297 | 45 | 18 | 273 |
| Goggles | 189 | 183 | 33 | 6 | 154 |
| Persons | 488 | 473 | 103 | 15 | 437 |

## S1.4. Paired signed-sensitivity maps

The ten historical targets use pseudonyms H01–H10; paired figures S1–S10 follow the same order. Train A–D and Validation V01–V04 preserve the eight historical image groups. All ten figures (Figures S1–S10) derive from the frozen and numerically audited V34-A aligned maps. Left panel: native 8×8 fine-cell signed density, with the fine-cell footprints of top four pooled regions marked. Right panel: direct 4×4 signed density, with its top four marked. The same diverging color scale applies to all ten figures. No figure is a true worker–PPE compliance assessment, learned causal explanation or independently annotated ground-truth saliency map.

### Supplementary Figure S1

![](../results-in-engineering/artwork-publication/r5/Figure_S1.pdf)

**Supplementary Figure S1.** Target H01. Paired signed detector-response sensitivity maps for the **No Face Mask** target in Train image A. Spearman ρ=0.5471; Kendall τ-b=0.4167; top-four region overlap=3/4 (75%).

### Supplementary Figure S2

![](../results-in-engineering/artwork-publication/r5/Figure_S2.pdf)

**Supplementary Figure S2.** Target H02. Paired signed detector-response sensitivity maps for the **Gloves** target in Train image B. Spearman ρ=0.6019; Kendall τ-b=0.5272; top-four region overlap=3/4 (75%).

### Supplementary Figure S3

![](../results-in-engineering/artwork-publication/r5/Figure_S3.pdf)

**Supplementary Figure S3.** Target H03. Paired signed detector-response sensitivity maps for the **No Safety Boots** target in Train image C. Spearman ρ=0.5548; Kendall τ-b=0.4268; top-four region overlap=3/4 (75%).

### Supplementary Figure S4

![](../results-in-engineering/artwork-publication/r5/Figure_S4.pdf)

**Supplementary Figure S4.** Target H04. Paired signed detector-response sensitivity maps for the **Face Masks** target in Train image C. Spearman ρ=0.2295; Kendall τ-b=0.1514; top-four region overlap=0/4 (0%). This is the lowest-agreement target in the ten-target sample.

### Supplementary Figure S5

![](../results-in-engineering/artwork-publication/r5/Figure_S5.pdf)

**Supplementary Figure S5.** Target H05. Paired signed detector-response sensitivity maps for the **Hard Hat** target in Train image D. Spearman ρ=0.5765; Kendall τ-b=0.4667; top-four region overlap=2/4 (50%).

### Supplementary Figure S6

![](../results-in-engineering/artwork-publication/r5/Figure_S6.pdf)

**Supplementary Figure S6.** Target H06. Paired signed detector-response sensitivity maps for the **No Gloves** target in Validation image V01. Spearman ρ=0.5382; Kendall τ-b=0.4000; top-four region overlap=3/4 (75%).

### Supplementary Figure S7

![](../results-in-engineering/artwork-publication/r5/Figure_S7.pdf)

**Supplementary Figure S7.** Target H07. Paired signed detector-response sensitivity maps for the **Safety Boots** target in Validation image V02. Spearman ρ=0.6265; Kendall τ-b=0.5500; top-four region overlap=3/4 (75%).

### Supplementary Figure S8

![](../results-in-engineering/artwork-publication/r5/Figure_S8.pdf)

**Supplementary Figure S8.** Target H08. Paired signed detector-response sensitivity maps for the **No Face Mask** target in Validation image V03. Spearman ρ=0.6324; Kendall τ-b=0.4500; top-four region overlap=3/4 (75%).

### Supplementary Figure S9

![](../results-in-engineering/artwork-publication/r5/Figure_S9.pdf)

**Supplementary Figure S9.** Target H09. Paired signed detector-response sensitivity maps for the **Safety Vests** target in Validation image V03. Spearman ρ=0.6794; Kendall τ-b=0.5333; top-four region overlap=3/4 (75%).

### Supplementary Figure S10

![](../results-in-engineering/artwork-publication/r5/Figure_S10.pdf)

**Supplementary Figure S10.** Target H10. Paired signed detector-response sensitivity maps for the **No Safety Boots** target in Validation image V04. Spearman ρ=0.4294; Kendall τ-b=0.3167; top-four region overlap=3/4 (75%).

## S1.5. Data provenance, reproducibility and missing-data handling

The numerical inputs, target-level response records, aligned-map calculations and figure-generation scripts are preserved in the project's version-controlled research records and the associated reproducibility archive cited in the manuscript. This supplement presents pseudonymous target labels, derived numerical summaries and derived sensitivity maps; it does not reproduce original worker photographs or source-identifying records. The ten historical targets remain separate from the 48-target diagnostic extension described in Supplementary File S2. Ambiguous or non-estimable outcomes in the extension are reported there as undefined and are not imputed or replaced.

> **V43-08 consolidation note (2026-12-24):** This file is carried forward from the previously audited S1 working supplement and associated numerical records. No experimental values, target identities, denominators, or interpretations were changed during consolidation. The main manuscript now cites Zenodo v2 (DOI 10.5281/zenodo.25508469) as the current reproducibility archive. Supplementary figure artwork, source-image permissions, and final rendered Word/PDF consistency still require the separate release and author-proof gates; this Markdown source is not itself a final typeset submission file.
