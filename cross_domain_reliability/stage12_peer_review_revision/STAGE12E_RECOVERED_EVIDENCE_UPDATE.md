# Stage 12E — recovered evidence and R2.7 safety metrics (8 December 2026)

## Provenance and scope
- Original Stage 6: stage6_all_metrics.json, 12 evaluation cells; original conf=0.25, NMS IoU=0.70, class-matched IoU=0.50, 640 px, six last.pt checkpoints. Counts independently recomputed from fixed_operating_point.per_class for the three PPE-negative classes. Three seed-image evaluations per test image (Y=186, C=138); repeated seeds are not independent observations.
- Stage 11E2: threshold_diagnostics_per_seed.csv (252 rows), seven thresholds, three classes, twelve cells; aggregated without rerunning inference. Uses saved AP match flags, not rematching at each threshold. At conf=0.25, 11/36 seed-class recall values differ from Stage 6; keep protocols separate. No test-based threshold selection. Stage 6 remains the primary fixed operating point.
- New aggregate CSV: evidence/stage12e_safety_metrics_reconciled.csv (16 original fixed rows and 112 archived diagnostic rows, including ALL rows; precision undefined when TP+FP=0, stored blank). Micro recall=TP/(TP+FN); FNR=1-recall; precision=TP/(TP+FP); F1=2TP/(2TP+FP+FN); FPPI=FP/(3N_test). Macro recall/FNR are equal-class averages, worst-class recall is the minimum class recall. No pooled independent-object inference.

## Original fixed operating point (all three negative classes)
| Direction | TP | FP | FN | Micro recall | Micro FNR | Macro recall | Macro FNR | Precision | F1 | FPPI |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Y→Y | 126 | 41 | 270 | .31818 | .68182 | .32641 | .67359 | .75449 | .44760 | .07348 |
| C→C | 6 | 15 | 303 | .01942 | .98058 | .01554 | .98446 | .28571 | .03636 | .03623 |
| Y→C | 19 | 156 | 290 | .06149 | .93851 | .05211 | .94789 | .10857 | .07851 | .37681 |
| C→Y | 5 | 0 | 391 | .01263 | .98737 | .01299 | .98701 | 1.00000 | .02494 | .00000 |

C→Y precision of 1 is based on only five correct predictions, not evidence of safe operation. FPPI is unmatched object predictions per image per fixed model relative to annotations, not an operational alert rate, worker compliance or false-positive probability. Prior consensus-miss summaries (93/103 and 128/132) are retained as separate object persistence estimands.

## Archived AP-match threshold diagnostics
| Direction | Conf | Micro recall | FPPI | TP | FP |
|---|---:|---:|---:|---:|---:|
| Y→C | .25 | .06796 | .36473 | 21 | 151 |
| Y→C | .001 | .11974 | 1.27536 | 37 | 528 |
| C→Y | .25 | .01515 | .00000 | 6 | 0 |
| C→Y | .001 | .03788 | .08602 | 15 | 48 |

At .001, no archived correct no_boots match in either transfer direction; Y→C unmatched no_boots predictions increase from 16 to 107 when filtering saved matches from .25 to .001. The comparison is conditional on saved post-NMS predictions (not threshold-specific rematching). 

## Other verified progress
- Stage 12F: both historical frozen datasets recovered in verified bundle (SHA-256 dd8ce20f2650848133ce4323b00139684b0d4ac8b7db618e8df469244221cee9); six primary last.pt checkpoints available.
- Stage 11E2 completed: 12 archives, exact within-run AP reconstruction, 2,000 image bootstrap replicates, seed 20261009, class-presence-conditioned draws, paired across fixed seed models within each domain; independent draws between domains. mAP50:95 gaps Y source .169971 (95% percentile interval .135033–.212810), C source .169680 (.136881–.205328). Conditional on fixed models and observed image sampling; not site-level or seed-population uncertainty. Maximum absolute difference in validator mAP vs historical Stage 6 across 12 cells was 0.000002145616; retain original point results and identify bootstrap-run estimates.
- Cross-domain structural audit: Y 1778 images/9471 objects, C 1316/9514; zero exact duplicate annotation rows, zero opposite-state pairs meeting IoU≥.50, zero identical-image hash groups spanning splits within each dataset. Historical Y within-train duplicate geometry discrepancy remains. No independent human visual audit; semantic equivalence and missing-label prevalence unverified. Author cannot provide two reviewers; disclose rather than claiming agreement.
- CPU no_boots geometry diagnostic: all 20 class-positive test images (15 Y, 5 C), 45 labeled objects, six fixed last.pt models, 540 object-model-threshold records. Input 640, post-NMS conf .001 filtered at .001 and .25, NMS IoU .70. At .001 no same-class IoU≥.50 overlap in either cross-domain direction; no non-person prediction at IoU≥.10 for 27/45 Y→C and 72/90 C→Y object-model opportunities. Boots overlap≥.50: 0/45 and 6/90, respectively. Nonexclusive geometric indicators without one-to-one matching; not error decomposition or causal intervention. CPU predict protocol differs from AP validator and historical operating-point evaluation.
- R2.2 and standard-training control in R2.8 remain unresolved: no completed new detector comparison or standard-augmentation run; GPU unavailable in current Colab checks. R2.5 intervention not completed. R1.2/R2.3 partial. R2.7 additional object-level safety measures computed, manuscript integration pending, no operational validation.
- No raw images, per-object identifiers, weights or individual annotations are included here. The original manuscript and submitted response have not been overwritten.
