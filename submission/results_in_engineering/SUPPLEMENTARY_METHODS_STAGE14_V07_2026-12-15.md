# Supplementary Methods

**Manuscript:** RINENG-D-26-23702
**Target journal:** Results in Engineering

## S1. Semantic harmonization
The source datasets used non-identical label spaces. Shared classes were retained only where object/state meaning and localization target were sufficiently aligned. The source-to-canonical mapping is summarized in Supplementary Table S1.

**Supplementary Table S1. Mapping from the two source ontologies to the nine-class canonical benchmark.**

| Canonical class | Y-PPE source label | Construction-PPE source label |
|---|---|---|
| person | Persons | Person |
| helmet | Hard Hat | helmet |
| gloves | Gloves | gloves |
| vest | Safety Vests | vest |
| boots | Safety Boots | boots |
| goggles | Goggles | goggles |
| no_helmet | No Hard Hat | no_helmet |
| no_gloves | No Gloves | no_gloves |
| no_boots | No Safety Boots | no_boots |

Excluded from the shared ontology:
- Y-PPE: No Safety Vest (no direct Construction-PPE counterpart)
- Construction-PPE: no_goggle (no explicit Y-PPE negative-state counterpart)
- Construction-PPE: none (no direct semantic equivalent)

The negative-state labels represent dataset-defined visual states. Their presence does not independently establish that a particular PPE item was normatively required in every scene.

## S2. Conservative structural filtering

### S2.1 Initial ontology-mapping transformation
The initial ontology-mapping step preserved all cleaned source images in their original splits, retained only annotations belonging to the nine-class shared ontology, and wrote an empty label file when an image had no retained shared annotation. Y-PPE retained polygons were converted deterministically to enclosing axis-aligned bounding boxes.

Pre-filter image counts were:
- Y-PPE: 1,595 train / 459 validation / 234 test.
- Construction-PPE: 1,077 train / 134 validation / 141 test.

### S2.2 Critical source relationships
The conservative filtering audit treated the following excluded-to-retained relationships as critical:

- Y-PPE `Child` → `Persons`
- Y-PPE `No Safety Attire` → `Persons`
- Y-PPE `Soft Hat` → `Hard Hat` or `No Hard Hat`
- Construction-PPE `none` → `Person`

Y-PPE `No Safety Vest`→`Safety Vests` and Construction-PPE `no_goggle`→`goggles` were informational only and did not independently trigger image exclusion.

### S2.3 Exact box-matching criterion
For every excluded box E and corresponding retained candidate box R, the excluded object was considered structurally matched if:

`IoU(E,R) >= 0.50`

or

`area(E ∩ R) / area(E) >= 0.80`.

An excluded critical annotation was flagged as `critical_unmatched:<class>` only when no candidate retained box satisfied either threshold.

### S2.4 Deterministic membership pseudocode

```text
for each source image:
    map retained shared annotations to the 9-class ontology
    harmonized_empty = (number of retained shared annotations == 0)

    critical_unmatched = false
    for each excluded annotation belonging to a prespecified critical class:
        candidates = retained annotations from the corresponding allowed class(es)
        matched = any(
            IoU(excluded_box, candidate_box) >= 0.50
            OR containment(excluded_box in candidate_box) >= 0.80
            for candidate_box in candidates
        )
        if not matched:
            critical_unmatched = true

    exclude_image = harmonized_empty OR critical_unmatched
```

The rule is based only on source annotation labels and box geometry. No model prediction, confidence, loss, or held-out performance is consulted.

### S2.5 Executed exclusions

Image exclusions by dataset and split are summarized in Supplementary Table S2.

**Supplementary Table S2. Pre-filter, excluded, and final image counts by dataset and split.**

| Dataset | Split | Pre-filter images | Excluded | Final images |
|---|---|---:|---:|---:|
| Y-PPE | train | 1,595 | 359 | 1,236 |
| Y-PPE | validation | 459 | 103 | 356 |
| Y-PPE | test | 234 | 48 | 186 |
| Construction-PPE | train | 1,077 | 31 | 1,046 |
| Construction-PPE | validation | 134 | 2 | 132 |
| Construction-PPE | test | 141 | 3 | 138 |

Y-PPE reason-token counts overlap because one image can carry more than one risk flag:
- harmonized_empty: 282;
- critical_unmatched:Soft Hat: 171;
- critical_unmatched:Child: 113;
- critical_unmatched:No Safety Attire: 73.

Construction-PPE excluded 36 images: 35 with `critical_unmatched:none` only and one with both `critical_unmatched:none` and `harmonized_empty`.

### S2.6 Final class support by split

The retained object counts for each canonical class and split are reported in Supplementary Table S3.

**Supplementary Table S3. Class support by dataset and split after harmonization and filtering.**

| Dataset | Split | person | helmet | gloves | vest | boots | goggles | no_helmet | no_gloves | no_boots |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Y-PPE-h9-v2 | train | 1298 | 1227 | 821 | 822 | 941 | 531 | 113 | 677 | 226 |
| Y-PPE-h9-v2 | validation | 383 | 362 | 265 | 271 | 310 | 186 | 40 | 251 | 54 |
| Y-PPE-h9-v2 | test | 121 | 109 | 84 | 80 | 78 | 89 | 14 | 88 | 30 |
| Construction-PPE-h9-v2 | train | 1610 | 1234 | 1050 | 1179 | 1142 | 393 | 352 | 403 | 74 |
| Construction-PPE-h9-v2 | validation | 228 | 191 | 118 | 159 | 137 | 40 | 43 | 51 | 4 |
| Construction-PPE-h9-v2 | test | 224 | 188 | 163 | 175 | 201 | 52 | 37 | 51 | 15 |

### S2.7 Effect of filtering on class support
Whole-image exclusion changed the retained class distribution. Relative reductions from the initial ontology-mapping step to final v2 were largest for Y-PPE `no_boots` (-43.0%), `no_helmet` (-34.8%), and `no_gloves` (-26.0%). For Construction-PPE, the largest reductions were `no_boots` (-19.1%), `no_helmet` (-10.9%), and `no_gloves` (-9.2%). Full before/after counts are archived in `stage11c_class_counts_before_after.csv`.

### S2.8 Test-population interpretation
The same predeclared annotation-only membership rule was applied to train, validation, and test before model training. No model prediction, loss, confidence, or test metric contributed to membership decisions. However, the author-performed single-curator review and later revision-stage supplementary semantic/source-integrity audits did include selected held-out image pixels. These post-training checks did not change the frozen labels, split membership, model selection, or primary evaluation metrics. The test sets therefore should not be described as blind or untouched. Because source annotations influence membership, the resulting test sets represent the **structurally harmonizable subset** of each source dataset rather than the complete cleaned source population.

### S2.9 Reproducibility evidence

The final conservative filtering workflow was recorded as:
- workflow run: 35536050231
- artifact ID: 10612876023
- head SHA: eb87aa14dab07d7546e713c2d5eb68ef583f2d5a
- artifact digest: sha256:24b5851f8eef044e17d6804272db2965fed9737098718ed229d0e5a57028786f

The historical workflow artifact contained the two row-level exclusion manifests, structural summaries, filtering summaries, and final dataset summaries. The artifact has expired and is no longer retrievable. A recovery attempt on 13 December 2026 stopped before the filtering stage because the current upstream Construction-PPE release asset no longer matches the byte-identical source archive pinned by the frozen pipeline. No replacement artifact or row-level exclusion manifests were produced, and no substitute source dataset was used. Accordingly, the original row-level exclusion manifests are not currently available and are not claimed as recovered.

The repository retains the final workflow and policy records, aggregate exclusion counts by split, filtering summaries, before/after class-support table, final dataset summaries, and frozen dataset fingerprints. Exact row-level reconstruction requires recovery and checksum verification of the original Construction-PPE source archive (SHA-256 bef8dcb599aa4e9d9f5e602cb6fa7143d3c84d7f6a0ff40463d7f2a4c2632ccc) before rerunning the frozen pipeline.

## S3. Training protocol and exact Ultralytics configuration

The experiment was designed to estimate domain-transfer reliability under a controlled recipe rather than maximize within-domain accuracy. The same YOLO11m architecture and training policy were used for both source domains. Three seed realizations were completed for each source dataset: 17, 42, and 2026.

### S3.1 Runtime
- GPU: NVIDIA Tesla T4
- Python: 3.13.15
- PyTorch: 2.11.0+cu128
- CUDA runtime: 12.8
- Ultralytics: 8.4.156
- pretrained model: `yolo11m.pt`

### S3.2 Recorded Ultralytics train configuration

The stored `args.yaml` for the completed runs records:

```yaml
task: detect
mode: train
model: yolo11m.pt
epochs: 100
patience: 0
batch: 8
imgsz: 640
save: true
save_period: 10
cache: false
device: "0"
workers: 2
pretrained: true
optimizer: auto
seed: 17|42|2026
deterministic: true
rect: false
cos_lr: false
resume: false
amp: true
fraction: 1.0
multi_scale: 0.0
dropout: 0.0
val: true
split: val
iou: 0.7
max_det: 300
augment: false
lr0: 0.01
lrf: 0.01
momentum: 0.937
weight_decay: 0.0005
warmup_epochs: 3.0
warmup_momentum: 0.8
warmup_bias_lr: 0.1
box: 7.5
cls: 0.5
dfl: 1.5
nbs: 64
hsv_h: 0.0
hsv_s: 0.0
hsv_v: 0.0
degrees: 0.0
translate: 0.0
scale: 0.0
shear: 0.0
perspective: 0.0
flipud: 0.0
fliplr: 0.0
bgr: 0.0
mosaic: 0.0
mixup: 0.0
cutmix: 0.0
copy_paste: 0.0
augmentations: []
```

The same configuration was used for Y-PPE-h9-v2 and Construction-PPE-h9-v2 except for the dataset path, run output path, and seed. Because `optimizer=auto`, Ultralytics resolved the optimizer internally. Representative completed-run logs from both domains resolved to AdamW with learning rate 0.000769, momentum 0.9, and weight decay 0.0005 for decayed groups. These resolved values are reported as observed framework output rather than as manually imposed hyperparameters.

**Augmentation interpretation and source-level verification.** The saved `augment: false` field in `args.yaml` is the test-time augmentation flag for prediction, not the switch that disables training transforms. In the pinned Ultralytics 8.4.156 source, the detection training dataset is created with `augment=True` when `mode='train'`, and the detection transform pipeline is therefore constructed; the active stochastic transforms are controlled by their individual probabilities. In all six logged detection runs, HSV, geometric transforms, flips, mosaic, mixup, cutmix, and copy-paste probabilities were zero, and `augmentations: []` supplied an empty custom Albumentations list. The `auto_augment` and `erasing` fields in the saved configuration are classification-only options and do not apply to this detection task. Source references for the exact pinned version: [build.py](https://github.com/ultralytics/ultralytics/blob/1c3fc3d453dac1ce73bbbf817e080d9acbad43b8/ultralytics/data/build.py), [dataset.py](https://github.com/ultralytics/ultralytics/blob/78bc14891e719b22cdccd81a798891a6a0d5fdee/ultralytics/data/dataset.py), [augment.py](https://github.com/ultralytics/ultralytics/blob/8075e67e270b51ed3df4ec5d4adc8dfa2ec18673/ultralytics/data/augment.py), and [default.yaml](https://github.com/ultralytics/ultralytics/blob/24da137ac4df1fc6045273f24df95ee1b8f765f1/ultralytics/cfg/default.yaml).

**Run-continuation provenance.** The `Y_YOLO_s2026` run resumed from its own `last.pt` checkpoint at epoch 73 and continued from epoch 74 through epoch 100. Its final `results.csv` contains 100 epoch rows and the run manifest records the same dataset fingerprint, seed 2026, and 100-epoch schedule. It is one completed run, not a separate additional seed.

The primary checkpoint policy was the final epoch `last.pt`. Validation-selected `best.pt` checkpoints were retained but excluded from the primary analysis and were subsequently evaluated in the prespecified checkpoint-sensitivity analysis.

## S4. Held-out evaluation and matching algorithm

The primary held-out evaluator was frozen before held-out evaluation and used:
- image size: 640;
- AP confidence floor: 0.001;
- fixed operating confidence: 0.25;
- prediction NMS IoU: 0.70;
- class-matched TP IoU: 0.50;
- no test-time augmentation;
- batch size: 8.

The primary evaluator code SHA recorded with the held-out evaluation outputs was:
`f02f7f44772ac67ff820610721ec828a38de1b1a`.

### S4.1 AP evaluation
For each checkpoint/test-domain pair, Ultralytics `model.val(..., split="test")` was executed at `imgsz=640`, `conf=0.001`, `iou=0.70`, and `augment=False`. The reported AP outcomes were mAP50:95, mAP50, mAP75, and class-level AP values.

### S4.2 Fixed operating-point TP/FP/FN assignment

Ground-truth YOLO boxes were converted to pixel-space `xyxy`. Predictions were grouped by class and sorted in descending confidence. For each class:

```text
for prediction in descending confidence:
    compute IoU with every unmatched ground-truth box of the same class
    select the unmatched ground-truth box with maximum IoU
    if best IoU >= 0.50:
        count one TP and mark that ground truth as used
    else:
        count one FP

FN = number of class ground-truth boxes not matched to any prediction
```

Each ground-truth object can therefore be matched at most once. Precision, recall, and F1 were calculated from the resulting TP/FP/FN counts. No confidence or IoU threshold was altered after test inspection.

## S5. Consensus false-negative algorithm

The qualitative PPE-negative-state audit reused the exact frozen operating point:
- confidence = 0.25;
- NMS IoU = 0.70;
- class-match IoU = 0.50;
- imgsz = 640;
- `last.pt`;
- no TTA.

For each target-domain ground-truth object in `no_helmet`, `no_gloves`, or `no_boots`, each of the three same-source seed models was checked independently. A seed detected the object when at least one prediction of the same class had IoU >= 0.50 with that ground-truth box.

A consensus false negative was defined as:

```text
consensus_FN = NOT (
    detected_by_seed_17
    OR detected_by_seed_42
    OR detected_by_seed_2026
)
```

The three seeds are repeated training realizations of the same architecture, source data, and protocol. Consensus therefore indicates persistence under training stochasticity, not independent replication across architectures or construction sites.

Qualitative examples were selected deterministically by SHA-256 ordering of `image path | class | ground-truth index`, preventing manual cherry-picking of illustrative failures.

## S6. Full primary per-seed held-out results

The complete per-seed held-out results for all 12 train/test cells are provided in Supplementary Table S4.

**Supplementary Table S4. Full primary per-seed held-out results under the fixed last.pt protocol.**

| Run | Test | Type | mAP50:95 | mAP50 | mAP75 | Precision | Recall | F1 | no_helmet recall | no_gloves recall | no_boots recall |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Y s17 | Y | in-domain | 0.2916 | 0.5436 | 0.2857 | 0.8797 | 0.5065 | 0.6429 | 0.2857 | 0.3295 | 0.3333 |
| Y s17 | C | cross-domain | 0.1190 | 0.2820 | 0.0791 | 0.7037 | 0.3779 | 0.4918 | 0.1351 | 0.0196 | 0.0000 |
| Y s42 | Y | in-domain | 0.2972 | 0.5712 | 0.2714 | 0.8843 | 0.5296 | 0.6625 | 0.4286 | 0.3068 | 0.3667 |
| Y s42 | C | cross-domain | 0.1194 | 0.2854 | 0.0799 | 0.7108 | 0.3689 | 0.4857 | 0.1351 | 0.0196 | 0.0000 |
| Y s2026 | Y | in-domain | 0.2839 | 0.5386 | 0.2683 | 0.8787 | 0.5123 | 0.6472 | 0.2143 | 0.2727 | 0.4000 |
| Y s2026 | C | cross-domain | 0.1244 | 0.3127 | 0.0777 | 0.7180 | 0.4005 | 0.5142 | 0.0811 | 0.0784 | 0.0000 |
| C s17 | C | in-domain | 0.2551 | 0.4674 | 0.2528 | 0.9154 | 0.5868 | 0.7152 | 0.0270 | 0.0196 | 0.0000 |
| C s17 | Y | cross-domain | 0.0828 | 0.1871 | 0.0591 | 0.7548 | 0.2266 | 0.3485 | 0.0714 | 0.0114 | 0.0000 |
| C s42 | C | in-domain | 0.2522 | 0.4698 | 0.2326 | 0.9267 | 0.5832 | 0.7159 | 0.0270 | 0.0196 | 0.0000 |
| C s42 | Y | cross-domain | 0.0864 | 0.1978 | 0.0594 | 0.7577 | 0.2121 | 0.3315 | 0.0000 | 0.0227 | 0.0000 |
| C s2026 | C | in-domain | 0.2478 | 0.4652 | 0.2390 | 0.9213 | 0.5714 | 0.7054 | 0.0270 | 0.0196 | 0.0000 |
| C s2026 | Y | cross-domain | 0.0767 | 0.1752 | 0.0522 | 0.7844 | 0.1890 | 0.3047 | 0.0000 | 0.0114 | 0.0000 |

## S7. Dataset diagnostics, semantic audit, and train–test/source dependence

### S7.1 Dataset-side diagnostics

The post-evaluation dataset diagnostic audit quantified class frequencies and imbalance, PPE-negative-state support, normalized bounding-box area, study-specific size strata, and stored image resolution/aspect ratio. The two frozen derivatives were stored as 640×640 square images. Construction-PPE had lower training support for `no_boots` (74 objects versus 226 in Y-PPE) and no large `no_boots` instances under the study-specific size bins. However, cross-domain misses also occurred for small, medium, and large target objects.

### S7.2 Structural annotation checks

The structural audit covered 1,778 Y-PPE images (9,471 retained objects) and 1,316 Construction-PPE images (9,514 retained objects). It found no exact duplicate annotation rows or opposite-state box pairs meeting IoU ≥ 0.50. One byte-identical pair of Y-PPE training images contained differing boots-box geometry, with matched box IoUs of 0.857 and 0.711. The pair was retained unchanged. Structural integrity checks do not establish semantic completeness, contextual equivalence, or source independence.

### S7.3 Earlier conservative split-dependence review

The earlier conservative review identified:
- four Y-PPE test images as transformed near-duplicate derivatives of training images;
- two additional Y-PPE test images as related-scene cases; and
- 23 Construction-PPE test images as high-confidence train-related scenes.

The strict sensitivity subset removed only the four confirmed Y-PPE near-duplicate test derivatives. The conservative train-scene exclusion removed all high-confidence direct train-related test images, leaving 180 Y-PPE and 115 Construction-PPE test images. No model was retrained, no threshold was changed, and no checkpoint was reselected.

### S7.4 Broader full-dataset similarity screen

A subsequent full-dataset screen covered 3,094 images. At the conservative DCT pHash threshold, it identified 27 within-domain multi-split candidate components containing 83 images and nine cross-domain candidate components containing 32 images. The broader contact-sheet materials were selected, sorted, and grouped with ChatGPT (OpenAI) assistance; the author personally performed the visual inspection and all judgments. The exact historical ChatGPT model/version was not retained. No independent second human reviewer adjudicated this broader screen; this is distinct from the earlier conservative human review of selected train–test candidates.

Original source-video, subject, site, and session identifiers were unavailable. Candidate perceptual similarity is not proof of shared source identity or leakage. The earlier exact-hash/source-prefix PASS remains valid within its narrower scope; it does not certify broader scene/source independence. No exact byte-level cross-split duplicate was found; the single byte-identical pair in the broader audit was confined to Y-PPE training.

### S7.5 Six-mask archived AP sensitivity and finite-cohort bounds

A six-mask archived AP sensitivity analysis used saved per-image prediction-match records from the six fixed checkpoints. Raw box coordinates were not available in those archives, so this was a re-scoring of saved AP-match records rather than a fresh detection rematching analysis. All six masks retained a positive mean in-domain–cross-domain mAP50:95 gap. The full-cohort gaps were 0.169971 for Y-PPE training and 0.169680 for Construction-PPE training; under the union mask they were 0.188396 and 0.119477, respectively. The direction persisted, but the magnitude was mask-sensitive.

The union mask comprised 60 unique candidate test images. Deterministic finite-cohort allocation bounds based on the frozen primary counts gave pooled negative-state FNR ranges of 0.936667–0.966667 for Y-PPE → Construction-PPE and 0.986877–0.997375 for Construction-PPE → Y-PPE. These are not confidence intervals or measured subset scores; they bound the possible retained false-negative allocation conditional on the archived counts. No image was removed from the primary cohort, no split was changed, and no retraining was performed.

## S8. Uncertainty estimation and complete-image consensus failure

### S8.1 PPE-negative-state image-cluster bootstrap

To avoid treating multiple objects from one image as independent observations, test images were the resampling unit. Within each transfer direction and PPE-negative-state class, images were sampled with replacement for 10,000 percentile-bootstrap replicates using deterministic seed 20261009. All objects belonging to a sampled image inherited the same sampling multiplicity. Intervals were calculated for class recall averaged over the three fixed seed models and for object-level consensus false-negative rate.

These intervals quantify sampling uncertainty over the evaluated test images conditional on the already trained models. They are not site-level population intervals and do not incorporate architecture uncertainty. When all observed objects were missed, the bootstrap distribution was degenerate; its boundary interval is not informative about unseen outcomes and should not be interpreted as certainty.

### S8.2 Image-level mAP50:95 bootstrap

A separate image-level bootstrap used 2,000 replicates (seed 20261009). Within each test domain, image draws were conditioned on retaining all nine classes and paired across the three fixed seed models; draws were independent between test domains. The mean in-domain minus cross-domain mAP50:95 gaps were:
- Y-PPE training: 0.169971 (95% percentile interval 0.135033–0.212810);
- Construction-PPE training: 0.169680 (95% percentile interval 0.136881–0.205328).

These intervals are conditional on the six fitted checkpoints and observed image sampling, not site-level or training-seed-population uncertainty.

### S8.3 Complete-image three-seed consensus-failure endpoint

A complete-image consensus-failure event is a class-positive image in which every ground-truth object of that class is missed by all three models. Let m be the number of class-positive images and d the number of ground-truth objects detected by at least one of the three models. Where the per-image allocation of detected objects was unavailable, the number q of complete-failure images is partially identified by:

`max(0, m - d) ≤ q ≤ m - I(d > 0)`.

The class-positive image/object support (m/n) was 23/37 for `no_helmet`, 22/51 for `no_gloves`, and 5/15 for `no_boots` in Y-PPE → Construction-PPE; and 12/14, 45/88, and 15/30, respectively, in Construction-PPE → Y-PPE. The feasible q/m range and the envelope of two-sided pointwise 95% Clopper–Pearson intervals over feasible q are reported in manuscript Table 10. For `no_boots`, complete-failure observations were 5/5 images in Y-PPE → Construction-PPE (95% interval 0.478–1.000) and 15/15 images in Construction-PPE → Y-PPE (0.782–1.000). This is a distinct image-level estimand, not an interval for object-level FNR. The 10,000 bootstrap replicates are resampling draws, not additional independent images. The endpoint assumes independent exchangeable class-positive images conditional on fixed models and does not account for site/scene dependence.

## S9. Validation-selected checkpoint sensitivity

A separate sensitivity analysis evaluated the validation-selected `best.pt` checkpoint from each of the six completed training runs under the unchanged primary held-out evaluation settings. No retraining, target-domain adaptation, threshold tuning, or test-informed checkpoint selection was performed. The 12-cell summary is reported in Supplementary Table S5.

**Supplementary Table S5. Validation-selected best.pt sensitivity summary across the 12 train/test cells.**

| Training domain | Test domain | mAP50:95 | Fixed-point recall | Fixed-point F1 | no_helmet recall | no_gloves recall | no_boots recall |
|---|---|---:|---:|---:|---:|---:|---:|
| Y-PPE | Y-PPE | 0.312 ± 0.006 | 0.596 ± 0.030 | 0.682 ± 0.010 | 0.262 ± 0.149 | 0.458 ± 0.046 | 0.433 ± 0.067 |
| Y-PPE | Construction-PPE | 0.122 ± 0.002 | 0.419 ± 0.018 | 0.507 ± 0.010 | 0.117 ± 0.041 | 0.046 ± 0.011 | 0.000 ± 0.000 |
| Construction-PPE | Construction-PPE | 0.269 ± 0.002 | 0.694 ± 0.021 | 0.708 ± 0.010 | 0.198 ± 0.113 | 0.092 ± 0.060 | 0.000 ± 0.000 |
| Construction-PPE | Y-PPE | 0.099 ± 0.005 | 0.344 ± 0.013 | 0.384 ± 0.014 | 0.000 ± 0.000 | 0.011 ± 0.000 | 0.000 ± 0.000 |

The resulting mean mAP50:95 domain gaps were 0.191 (approximately 61.0% relative) for Y-PPE-trained models and 0.170 (approximately 63.3% relative) for Construction-PPE-trained models. All six seed-level gaps remained positive. The primary `last.pt` policy defines the common final-epoch endpoint after the fixed 100-epoch schedule; `best.pt` is a separate validation-selected checkpoint policy. Neither policy is assumed universally superior.

## S10. Reproducibility anchors

Final frozen dataset identities:
- Y-PPE-h9-v2: `82c08766d5c5e50e93d41d21c4751fd686a3932ea6a8cb24ffd2838d9e30fba8`
- Construction-PPE-h9-v2: `59469299ba67355dbcb0e725851f73d244a7ad6e93522d44601be3c8323d3c14`

Conservative filtering evidence:
- workflow run: `35536050231`
- artifact ID: `10612876023`
- artifact digest: `sha256:24b5851f8eef044e17d6804272db2965fed9737098718ed229d0e5a57028786f`

Primary held-out evaluator code SHA:
- `f02f7f44772ac67ff820610721ec828a38de1b1a`

Current reviewer-revision working repository:
- `https://github.com/EZZALDEEN049/Y-PPE-Detection-RFDETR`
- branch: `revision/stage14`

The integrated G06 manuscript is a newly produced working artifact. No final immutable journal-submission tag/release has yet been created. The exact commit/release corresponding to the final approved manuscript must be recorded only after Word/PDF layout and response-letter QA are complete.

## S11. Fixed-operating-point safety metric definitions

For the three PPE-negative-state classes, counts were pooled across the three fixed seed models. Micro recall = TP/(TP+FN); micro FNR = FN/(TP+FN); pooled precision = TP/(TP+FP); F1 = 2TP/(2TP+FP+FN); macro recall and macro FNR are unweighted class means; and FPPI = FP/(3N_test), where N_test is the number of test images. FPPI is annotation-relative and must not be interpreted as an operational alarm rate.

The class-specific fixed-point counts and derived measures are reported in the main manuscript Tables 8 and 9. The pooled consensus missed fractions were 93/103 for Y-PPE → Construction-PPE and 128/132 for Construction-PPE → Y-PPE. Repeated seed-object opportunities are not independent object or worker samples.

The pooled seed-object and seed-image denominators and confusion counts are provided in Supplementary Table S6.

**Supplementary Table S6. Pooled seed-object and seed-image denominators and confusion counts at the primary fixed operating point.**

| Train → Test | Seed-object opportunities | Seed-image opportunities | TP | FP | FN |
|---|---:|---:|---:|---:|---:|
| Y → Y | 396 | 558 | 126 | 41 | 270 |
| C → C | 309 | 414 | 6 | 15 | 303 |
| Y → C | 309 | 414 | 19 | 156 | 290 |
| C → Y | 396 | 558 | 5 | 0 | 391 |

FPPI is calculated relative to the three seed-model evaluations and the full test-image count. It is not an operational alert rate.

## S12. Supplementary semantic and structural audit record

The primary researcher attests that every image underwent human visual review before and after training and throughout iterative annotation/bounding-box correction. This was a single-curator quality-control process, not an independent multi-rater validation. No independent second-rater assessment or inter-rater agreement is available.

The historical pre-training review prepared 108 visual panels (six examples per class per dataset, drawn from training and validation images). Recorded judgments supported comparable object/state definitions and localization-region types for `no_helmet`, `no_gloves`, and `no_boots`, while contextual equivalence was partial.

The supplementary revision-stage review packet comprised 486 unique images. The separate image-level completeness screen covered all 180 planned images (180/180); the 14 previously pending screens yielded one possible negative omission, 11 with no clear negative omission, and two uncertain observations. The structured target-membership review assessed 325/416 selected image–class memberships: 213 compatible, 56 uncertain, and 56 possible localization discrepancies; 91 memberships were not assessed in that specific table. These are distinct denominators: the 91 unassessed target memberships do not indicate that the images were never reviewed during original curation. ChatGPT (OpenAI) assisted only with selecting, sorting, and grouping image-review materials; the author personally performed the visual inspection and all judgments. The exact historical ChatGPT model/version was not retained. The audit recorded 31 candidate image–class label-absence cases across 25 images. These are screening observations, not confirmed annotation errors, a dataset-wide prevalence estimate, or independent expert agreement.

The image-review organization used ChatGPT (OpenAI), but the exact model/version was not retained. The author performed all visual inspection and annotation judgments. Accordingly, these are exploratory screening observations, not a validated AI annotation method, independent second-rater adjudication, confirmed annotation errors, or prevalence estimates, and they were not used to change labels, split membership, model selection, or primary metrics.

The negative-state categories remain dataset-defined visual labels. A candidate class absent from the text label file is not necessarily a missing annotation without assessing visibility, context, and the dataset annotation policy.

## S13. Additional no_boots diagnostics

### S13.1 Archived AP-match confidence diagnostic

The archived AP-match diagnostic filtered saved post-NMS AP-match flags; it did not rematch raw boxes at each confidence threshold. Between confidence 0.25 and 0.001:
- Y-PPE → Construction-PPE micro recall increased from 0.06796 to 0.11974, while FPPI increased from 0.36473 to 1.27536.
- Construction-PPE → Y-PPE micro recall increased from 0.01515 to 0.03788, while FPPI increased from 0.00000 to 0.08602.

Because this diagnostic filters saved post-NMS AP-match flags rather than rematching raw boxes at each confidence threshold, it is reported as a separate sensitivity analysis and is not directly interchangeable with the primary fixed-point counts. It was not used to select a test threshold.

### S13.2 Focused CPU geometry diagnostic

The focused diagnostic examined all 20 test images containing `no_boots` (45 annotated objects) using the six fixed models. At confidence 0.001, no same-class predicted box overlapped a `no_boots` annotation at IoU ≥ 0.50 in either cross-domain direction. No non-person prediction overlapped at IoU ≥ 0.10 in 27/45 Y→C and 72/90 C→Y object–model opportunities. Boots predictions overlapped at IoU ≥ 0.50 in 0/45 and 6/90 opportunities, respectively. These nonexclusive geometric indicators are not a one-to-one error taxonomy or causal decomposition.

### S13.3 Inference-resolution sensitivity

The six original checkpoints were evaluated at input sizes 640 and 960 on the `no_boots`-positive subsets (Y-PPE: 15 images, 30 annotations; Construction-PPE: five images, 15 annotations), with confidence 0.25, NMS IoU 0.70, and class-matching IoU 0.50. For Y-PPE-trained models evaluated on the 15 Y-PPE-positive images, the metrics are reported in Supplementary Table S7.

**Supplementary Table S7. Inference-resolution sensitivity for Y-PPE-trained models on Y-PPE no_boots-positive images.**

| Metric | 640 px | 960 px | Difference (960−640) | Nominal paired 95% image-bootstrap interval |
|---|---:|---:|---:|---:|
| Precision | 0.9167 | 0.7059 | −0.2108 | [−0.3744, −0.0447] |
| Recall | 0.3667 | 0.2667 | −0.1000 | [−0.2949, 0.0889] |
| F1 | 0.5238 | 0.3871 | −0.1367 | [−0.3338, 0.0822] |

The paired image-cluster bootstrap used 100,000 draws over the 15 positive images, pooling the three fixed checkpoints and using identical sampled-image multiplicities at both resolutions. All 15 leave-one-image-out point differences were negative for each metric; only the precision interval excluded zero. Other source/test combinations retained zero true positives at both resolutions. This is an exploratory inference-only diagnostic, not a training-resolution or data intervention.
