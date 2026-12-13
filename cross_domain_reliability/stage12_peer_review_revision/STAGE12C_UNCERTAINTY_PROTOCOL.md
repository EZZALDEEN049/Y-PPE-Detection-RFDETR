# Stage 12C: image-level boundary uncertainty (post-review supplementary analysis)

The original Stage 11E image bootstrap is preserved and not independently reproduced here. Its archived aggregate results identify complete consensus misses for no_boots in both directions. The supplementary endpoint is the probability that every annotated object of a specified class in a class-positive image is missed by all three fixed source-trained models. Under independent exchangeable class-positive images, a pointwise two-sided 95% Clopper-Pearson interval is exact/conservative for this binary endpoint. It is NOT an object-level recall/FN interval or site-level interval; scene dependence and training-run population uncertainty are unresolved. No simultaneous coverage across classes is claimed.

For other classes, let m be class-positive images, n objects, k objects missed by all three models, d=n-k objects detected by at least one model. The number q of complete-failure images satisfies max(0,m-d) <= q <= m-I(d>0), because each non-complete-failure image contains at least one detected object. The bounds need not be sharp given unobserved image sizes. Report the feasible observed rate range and the envelope of exact binomial intervals across these possible q values. This envelope contains the interval using the actual unobserved q under the stated model; it does not recover the actual image-level estimate unless the bounds coincide. Pointwise only, not simultaneous.

## Status correction — Stage 11E2 mAP50:95 image-cluster bootstrap

The earlier statement that the Stage 11E2 AP-gap bootstrap remained blocked is superseded by the completed output artifacts recovered from the Google Drive folder [Stage11E2_MAP_Bootstrap](https://drive.google.com/drive/folders/1wMcNirD8QFgEx3S7J2i0EerD6VjNuLdF).

The archived status record reports STAGE11E2_MAP_BOOTSTRAP_COMPLETE, 2,000 bootstrap replicates, deterministic seed 20261009, primary last.pt checkpoints, no training, no test-informed tuning, and 12 archived evaluation cells. The folder contains all 12 per-image prediction archives, a 12-row archive-validation table, the six-row summary CSV, and the 2,000-row replicate CSV.

The archive-validation table records 12/12 exact reconstructions of the Ultralytics validator mAP50:95 values (delta = 0.0), covering 186 Y-PPE and 138 Construction-PPE test images for each evaluation cell. The archived replicate CSV contains exactly 2,000 rows. Percentile 95% intervals recalculated from those archived replicate values match all six reported summary intervals exactly to the stored precision. This is a readback/integrity check of existing outputs; it is not a rerun of inference or the bootstrap.

Accordingly, the Stage 11E2 image-cluster bootstrap for mAP50:95 domain gaps was completed and is supported by the archived outputs. The former blocked-status sentence is obsolete. No new model training, inference, checkpoint selection, threshold tuning, or primary point-estimate changes were performed during this status correction.

## Interpretation and limits

Stage 11E safety bootstrap results remain conditional on the six fixed models and the observed image samples. The Stage 12C exact interval/envelope is a distinct image-level complete-failure endpoint, not an object-level FNR interval or a site-level interval. The Stage 11E2 mAP bootstrap intervals quantify image-sampling uncertainty conditional on the six fitted YOLO11m realizations; they do not resolve site/scene dependence or architecture uncertainty.

Results of Stage 12C are retrospective conditional diagnostics, not evidence of new model experiments. Sources: stage11e_image_cluster_bootstrap_safety_ci.csv, stage11c_final_class_counts_by_split.csv, and the archived Stage 11E2 outputs linked above.