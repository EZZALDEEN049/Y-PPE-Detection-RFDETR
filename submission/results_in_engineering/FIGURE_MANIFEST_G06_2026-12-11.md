# Figure manifest — G06 integrated manuscript
Date: 11 December 2026
Target: Results in Engineering
Status: **FIGURE ASSETS NOT YET CREATED OR EMBEDDED**

## Required figures
| Figure | Proposed filename | Content | Source |
|---|---|---|---|
| 1 | `Fig1_experimental_workflow` | Frozen harmonization/filtering → six YOLO11m runs → bidirectional held-out evaluation → post-evaluation diagnostics and sensitivity | Study design in §2.1–2.10 |
| 2 | `Fig2_semantic_harmonization` | Mapping from the two source ontologies to the nine-class benchmark, with excluded source categories | §2.2 and Supplementary Methods |
| 3 | `Fig3_cross_domain_map5095` | In-domain versus cross-domain mAP50:95, mean ± SD across three seeds | Table 2 |
| 4 | `Fig4_seed_level_domain_gaps` | Paired seed-level mAP50:95 gaps for each source domain | §3.1 and archived seed results |
| 5 | `Fig5_ppe_negative_state_recall` | Recall for no_helmet, no_gloves, no_boots across four train/test conditions | Table 3 |
| 6 | `Fig6_consensus_false_negative_rate` | Three-seed object-level consensus FNR for the three negative-state classes in both transfer directions | Table 5 |

## Captions
**Figure 1.** Experimental workflow for the bidirectional cross-dataset reliability study. The two datasets were harmonized and filtered using annotation-only rules before the six YOLO11m runs. Each final-epoch checkpoint was evaluated in-domain and on the alternate dataset. Post-training diagnostic and sensitivity analyses did not alter the primary checkpoints, labels, or split membership.

**Figure 2.** Semantic mapping from the Y-PPE and Construction-PPE source ontologies to the nine-class benchmark. Shared classes were retained only where object/state meaning and localization targets were sufficiently aligned. Nonshared categories were excluded rather than force-mapped. The negative-state classes represent dataset-defined visual categories, not independently validated occupational violations.

**Figure 3.** In-domain and cross-domain mAP50:95 for Y-PPE-trained and Construction-PPE-trained YOLO11m models. Bars show the mean across seeds 17, 42, and 2026; error bars show sample standard deviation.

**Figure 4.** Seed-level mAP50:95 domain-generalization gaps, defined as in-domain minus cross-domain performance for the same source-domain seed. Each point represents one of the three fixed seed realizations.

**Figure 5.** Mean recall for the dataset-defined PPE-negative-state classes no_helmet, no_gloves, and no_boots at the frozen confidence threshold. The in-domain Construction-PPE row is included to distinguish low baseline operating-point recall from additional transfer loss.

**Figure 6.** Cross-domain object-level consensus false-negative fractions for no_helmet, no_gloves, and no_boots. Consensus denotes a ground-truth object missed by all three seed models trained on the same source domain; it indicates persistence across these fixed training realizations, not independent replication across architectures or sites.

## Asset and placement rules
- Generate editable/vector PDF or SVG sources for diagrams and charts, plus high-resolution raster versions where needed by Editorial Manager.
- Use only verified counts and summary statistics from the frozen manuscript/G04 evidence. Do not reconstruct figure values from screenshots.
- Embed Figures 1–6 near their first citation in the Word manuscript and retain separate source files.
- The current GitHub and Drive search found the historical figure manifest but no discrete figure image files. These figures must therefore be reconstructed from verified source values and the captions above.
- Do not claim figure completion until each file is generated, visually inspected, and readback-verified.
