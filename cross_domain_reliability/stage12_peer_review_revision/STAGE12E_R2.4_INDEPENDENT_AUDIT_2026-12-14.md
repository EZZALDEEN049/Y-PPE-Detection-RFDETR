# Independent audit of Reviewer 2, Comment 4 (R2.4)

Date: 14 December 2026  
Repository: EZZALDEEN049/Y-PPE-Detection-RFDETR  
Branch: revision/stage12  
Disposition: **PARTIALLY ADDRESSED ANALYTICALLY; SPARSE SUPPORT REMAINS**

## 1. Original reviewer request

> Both datasets have a small number of samples, and some key categories don't have enough test samples, which might affect the stability of the conclusions.

## 2. Evidence inspected

- G06 §§2.1, 3.4, 3.8, and 4.1; Tables 6 and 10.
- Supplementary Methods §§S8.1 and S8.3.
- G07 response R2.4.
- `stage11e_image_cluster_bootstrap_safety_ci.csv` (archived image-cluster bootstrap summaries).
- `stage11c_final_class_counts_by_split.csv` (frozen train/validation/test object counts).
- `STAGE12C_UNCERTAINTY_PROTOCOL.md` and `boundary_uncertainty.py` (estimand, exact-interval and partial-identification procedure).

No bootstrap, inference, model training, or prediction analysis was rerun. Existing tables, code, and archived outputs were read and cross-checked.

## 3. Denominator audit

The held-out cohorts contain 186 Y-PPE and 138 Construction-PPE images. However, the class-positive support for the three PPE-negative-state classes is substantially smaller:

| Transfer direction | Class | Class-positive images | GT objects |
|---|---|---:|---:|
| Y-PPE → Construction-PPE | no_helmet | 23 | 37 |
| Y-PPE → Construction-PPE | no_gloves | 22 | 51 |
| Y-PPE → Construction-PPE | no_boots | 5 | 15 |
| Construction-PPE → Y-PPE | no_helmet | 12 | 14 |
| Construction-PPE → Y-PPE | no_gloves | 45 | 88 |
| Construction-PPE → Y-PPE | no_boots | 15 | 30 |

The image-positive denominators agree between the Stage 11E bootstrap CSV and the final class-count CSV; object denominators agree with the frozen test-split class counts. The 10,000 Stage 11E bootstrap replicates are resampling draws conditional on these image cohorts, not 10,000 independent test images.

## 4. Uncertainty evidence and interpretation

### A. Image-cluster bootstrap (G06 Table 6)

The archived Stage 11E bootstrap used the image as the resampling unit and 10,000 replicates (seed 20261009), conditional on the six fixed YOLO11m checkpoints. The reported non-boundary intervals are traceable to the archived CSV. For example, Y-PPE → Construction-PPE no_helmet mean recall is 0.117 (95% CI 0.036–0.226), while no_gloves mean recall is 0.039 (0.007–0.085). Construction-PPE → Y-PPE no_helmet mean recall is 0.024 (0.000–0.083), and no_gloves is 0.015 (0.000–0.034).

For no_boots, all observed objects were missed in both directions, so the bootstrap distributions are degenerate (mean recall 0.000 and consensus FN rate 1.000). G06 correctly marks these intervals as non-informative rather than presenting them as certainty about unseen images.

### B. Separate complete-image endpoint (G06 Table 10; Supplementary §S8.3)

The Stage 12C procedure defines a different binary endpoint: a class-positive image is a complete-failure image if every annotated object of that class is missed by all three fixed models. Where per-image allocations were unavailable, q, the number of complete-failure images, is partially identified using `max(0, m-d) ≤ q ≤ m-I(d>0)`. The manuscript reports feasible q/m ranges and envelopes of pointwise two-sided 95% Clopper–Pearson intervals.

For no_boots, the complete-failure samples are 5/5 images with interval 0.478–1.000 and 15/15 images with interval 0.782–1.000. The intervals extend below 1 and appropriately avoid treating the observed all-miss boundary as certainty. For no_helmet and no_gloves, the exact complete-failure image count is not identified from the aggregate outputs, so the interval envelope is appropriate to the stated partial-identification bounds.

This image-level endpoint is not an object-level recall/FNR interval. Its exact interval interpretation assumes independent exchangeable class-positive images conditional on fixed models. The source/site/session identities needed to establish site/scene independence are unavailable; therefore the intervals do not quantify site-level or source-population uncertainty. No simultaneous coverage across classes is claimed.

## 5. Assessment of the manuscript and response

G06 Tables 6 and 10 and Supplementary §§S8.1/S8.3 already provide the relevant uncertainty analysis. The R2.4 response has been strengthened to list all six class-positive image/object denominators, distinguish the bootstrap from the exact image-level endpoint, state that replicate count does not increase sample size, and identify the unverified independence assumption. G06 §4.1 has been strengthened to state the sparse denominators and their implications explicitly.

The total test cohorts are not uniformly tiny (186 and 138 images), but the class-positive support for the critical categories is sparse, particularly no_boots. The data support descriptive conclusions about the observed filtered cohorts and fixed models; they do not support precise or broadly generalizable class-specific population rates.

## 6. Audit decision

- R2.4: **Partially addressed analytically.**
- Additional images or independent sites: not added.
- Existing image-cluster bootstrap: not rerun.
- New model inference/training or threshold selection: not performed.
- Remaining limitation: sparse class-positive images and unmeasured site/scene dependence.
- G07 page/line anchors changed to section-based anchors pending final PDF regeneration.
- No further analysis is required to substantiate the current wording; a stronger empirical resolution would require additional independent, class-positive test images and site/scene provenance.