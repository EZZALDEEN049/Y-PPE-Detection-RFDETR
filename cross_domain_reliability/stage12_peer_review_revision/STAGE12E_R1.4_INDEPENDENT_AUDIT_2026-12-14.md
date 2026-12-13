# Independent audit of Reviewer 1, Comment 4 (R1.4)

Date: 14 December 2026  
Repository: EZZALDEEN049/Y-PPE-Detection-RFDETR  
Branch: revision/stage12  
Disposition: **PARTIALLY ADDRESSED — evidence strengthened; primary causal mechanism not identified**

## 1. Original reviewer request

The original 30 November 2026 decision email was retrieved and compared with the G07 original-comment block. The wording matches:

> The interpretation of safety-critical false-negative results should be strengthened. The manuscript reports extremely low recall for certain PPE-negative classes, even within the training domain. For example, Construction-PPE-trained models exhibit zero in-domain recall for no_boots. The authors should investigate whether these failures are primarily associated with class imbalance, annotation inconsistencies, insufficient visual information, or model limitations. Additional class-specific error analysis would strengthen the interpretation.

## 2. Evidence inspected

### Manuscript and response
- G06 integrated manuscript: §§2.5, 2.7, 3.3, 3.5, 3.6, 3.8, 4.1, Tables 3–4 and 8–11.
- G07 point-by-point response: R1.4.
- Supplementary Methods: §§S7 and S13, including S13.1–S13.3 and Supplementary Table S7.

### Repository records and code
- `STAGE7_DATASET_DIAGNOSTIC_FINDINGS.md`
- `STAGE7B_QUALITATIVE_FINDINGS.md`
- `diagnostic_dataset_audit.py`
- `qualitative_failure_audit.py`
- `STAGE12E_R2_7_SAFETY_METRICS_VERIFICATION_2026-12-10.md`
- `STAGE12E_ARCHIVED_PREDICTION_SENSITIVITY_2026-12-09.md`
- `STAGE12E_NO_BOOTS_RESOLUTION_INTERVENTION.md`
- `STAGE12E_PAIRED_BOOTSTRAP_INDEPENDENT_AUDIT.md`
- `STAGE12E_SOURCE_CANDIDATE_FNR_BOUNDS_2026-12-09.md`
- `evidence/G04_stage6_fixed_safety_metrics.csv`
- `evidence/stage12e_safety_metrics_reconciled.csv`

### Private Drive raw evidence re-opened
- Stage7 dataset diagnostics: `stage7_class_imbalance_summary.csv`, `stage7_safety_class_support.csv`, `stage7_bbox_size_bins.csv`, `stage7_bbox_area_summary.csv`, and `stage7_class_instance_counts.csv`.
- Stage7B consensus audit: `stage7_consensus_fn_records.csv` (235 image–class records) and its summary JSON.
- Focused geometry diagnostic: `no_boots_geometry_per_object.csv` (540 rows) and `no_boots_geometry_summary.csv`.
- Archived AP-match threshold diagnostic: `threshold_diagnostics_per_seed.csv` (252 records) and `threshold_diagnostics_summary.csv` (84 aggregate rows).
- Resolution sensitivity: `no_boots_resolution_per_seed.csv` (24 rows), `no_boots_resolution_summary.csv`, `no_boots_Y_to_Y_image_level.csv` (90 rows), and the original 10,000-draw JSON summary.

No new detector inference, training, checkpoint selection, threshold tuning, label change, split change, or primary-metric recomputation was performed in this audit. Existing raw diagnostic tables were read and their reported counts reconciled.

## 3. Independently checked findings

### A. Primary fixed-operating-point results

The reconciled Stage6 evidence and G06 Table 8 agree:

| Train → Test | Class | TP | FP | FN | Recall |
|---|---|---:|---:|---:|---:|
| Y → Y | no_boots | 33 | 7 | 57 | 0.36667 |
| Y → C | no_boots | 0 | 18 | 45 | 0.00000 |
| C → C | no_boots | 0 | 1 | 45 | 0.00000 |
| C → Y | no_boots | 0 | 0 | 90 | 0.00000 |

These are seed-object opportunities pooled over three fixed checkpoints. For C → C, 45 opportunities correspond to 15 unique Construction-PPE positive test objects evaluated by three seeds; for C → Y, 90 correspond to 30 unique Y-PPE objects evaluated by three seeds. They are not 45 or 90 independent physical objects.

The reverse-domain failure is not exclusively a transfer penalty: Construction-PPE-trained models already have zero no_boots recall in-domain at the primary operating point. Y-PPE-trained models have nonzero in-domain recall but zero recall on Construction-PPE.

### B. Training support and object scale

The private Drive class-support and size-bin CSVs reproduce the manuscript values:

| Training statistic | Y-PPE | Construction-PPE |
|---|---:|---:|
| no_boots training instances | 226 | 74 |
| Small no_boots instances | 69 (30.5%) | 57 (77.0%) |
| Medium no_boots instances | 48 (21.2%) | 17 (23.0%) |
| Large no_boots instances | 109 (48.2%) | 0 (0%) |
| Max/min nonzero class-frequency ratio | 11.49 | 21.76 |

The Construction-PPE no_boots support is lower and its training instances are all small or medium. These are observed dataset differences and plausible correlates, not causal estimates.

The raw Stage7B consensus records also confirm that all 30 no_boots objects in Construction-PPE → Y-PPE were missed by all three seeds, including 14 large objects. In Y-PPE → Construction-PPE, all 15 were missed (11 small and four medium). Thus, object scale alone cannot account for the C → Y failure; the result does not prove that scale has no contribution.

The Construction-PPE no_helmet class provides a further caution against a frequency-only explanation: it had 352 training instances but only 0.027 mean in-domain recall at the primary operating point.

### C. Three-seed consensus false negatives

The 235-row Stage7B image–class CSV reproduces the report:

| Direction | Class | GT objects | Missed by all 3 seeds | Consensus FN rate |
|---|---|---:|---:|---:|
| Y → C | no_helmet | 37 | 31 | 83.8% |
| Y → C | no_gloves | 51 | 47 | 92.2% |
| Y → C | no_boots | 15 | 15 | 100.0% |
| C → Y | no_helmet | 14 | 13 | 92.9% |
| C → Y | no_gloves | 88 | 85 | 96.6% |
| C → Y | no_boots | 30 | 30 | 100.0% |

The object-size strata in the same CSV reproduce the counts reported in G06 and Stage7B. These are deterministic consensus observations for the frozen models and test cohorts, not estimates of future site-level failure probability. G06 Table 10 appropriately adds an image-level complete-failure endpoint with intervals extending below one.

### D. Archived AP-match confidence diagnostic

The 252-row per-seed file and 84-row summary were checked against the independent R2.7 verification record. At the aggregate level:

| Direction | Confidence | TP | FP | FN | Micro recall | FPPI |
|---|---:|---:|---:|---:|---:|---:|
| Y → C | 0.25 | 21 | 151 | 288 | 0.06796 | 0.36473 |
| Y → C | 0.001 | 37 | 528 | 272 | 0.11974 | 1.27536 |
| C → Y | 0.25 | 6 | 0 | 390 | 0.01515 | 0.00000 |
| C → Y | 0.001 | 15 | 48 | 381 | 0.03788 | 0.08602 |

Lowering confidence increases aggregate negative-state micro recall, but FPPI also increases substantially. Importantly, the no_boots class itself retains zero true positives in both cross-domain directions at every archived confidence threshold from 0.001 through 0.75. The aggregate recall increase therefore does not represent recovery of cross-domain no_boots detections.

This diagnostic filters archived post-NMS AP-match flags; it does not rematch raw boxes at each confidence threshold. It must remain separate from the primary Stage6 fixed-point matching protocol. The independent archived-prediction audit verifies that 90/108 all-class seed–class TP/FP/FN triples and 23/36 negative-class triples differ in at least one count between the two protocols.

**Traceability issue:** G06 §3.8 and Supplementary Methods §S13.1 previously contained a recall-only seed–class disagreement count that could not be reconstructed from the currently accessible per-seed Stage6 comparison table. That unsupported count has been removed from both documents. The separately verified 23/36 figure refers to negative-class TP/FP/FN triples and is not interchangeable with a recall-only comparison count.

### E. Focused CPU geometry diagnostic

The 540-row per-object geometry CSV reproduces the eight direction/threshold aggregates in the summary file. At confidence 0.001:
- same-class no_boots overlap at IoU ≥ 0.50: 0/45 Y → C and 0/90 C → Y;
- boots overlap at IoU ≥ 0.50: 0/45 Y → C and 6/90 C → Y;
- no non-person prediction overlap at IoU ≥ 0.10: 27/45 Y → C and 72/90 C → Y.

These are nonexclusive geometric indicators. They are not a one-to-one error taxonomy, do not prove that the target was visually unobservable, and do not distinguish low visibility from domain-specific appearance, semantic confusion, confidence failure, or other model behavior.

### F. Inference-resolution sensitivity

The 24-row per-seed CSV and summary reproduce the resolution intervention:
- Y-trained, Y-tested: pooled TP/FP/FN changed from 33/3/57 at 640 px to 24/10/66 at 960 px; mean recall decreased from 0.3667 to 0.2667.
- All cross-domain no_boots cells retained zero TP at both 640 and 960 px.
- Construction-trained in-domain no_boots also retained zero TP at both resolutions.

The original paired-bootstrap JSON contains 10,000 draws. The separate independent count-level audit documents a 100,000-draw paired image-cluster bootstrap over 15 Y-PPE positive images. Its intervals are: precision difference −0.2108 [−0.3744, −0.0447], recall −0.1000 [−0.2949, 0.0889], and F1 −0.1367 [−0.3338, 0.0822]. Only the precision interval excludes zero. All 15 leave-one-image-out point differences remained negative. This is an inference-only sensitivity analysis on 15 images and three fixed checkpoints, not a training-resolution or class-imbalance intervention. The executed original Colab source and detector matching were not independently replayed.

### G. Source-mask finite-cohort bounds

The source-candidate report uses the fixed Stage6 TP/FN counts and the number of ground-truth objects in the post hoc union mask. Its allocation formula is internally consistent. The resulting pooled negative-state FNR bounds are 0.936667–0.966667 for Y → C and 0.986877–0.997375 for C → Y. The no_boots retained seed-object opportunities remain 45/45 missed in Y → C and 84/84 in C → Y; C → C remains 45/45.

These are deterministic finite-cohort allocation bounds, not confidence intervals, measured subset scores, or a retrained source-disjoint evaluation. They show that the flagged candidate images alone cannot eliminate the recorded miss burden under the fixed counts; they do not establish why the model failed.

## 4. Assessment of the four proposed mechanisms

| Proposed mechanism | Evidence available | Independent assessment |
|---|---|---|
| Class imbalance | Lower Construction-PPE no_boots training support (74 vs 226); greater max/min nonzero class-frequency ratio (21.76 vs 11.49) | Plausible contributor; not isolated experimentally. The higher-support no_helmet class also has near-floor in-domain recall, so frequency alone is insufficient. |
| Annotation inconsistencies | Structural audit: no exact duplicate rows or opposite-state overlaps at IoU ≥ 0.50; one byte-identical Y-PPE training pair with differing boots-box geometry. AI-assisted flags remain exploratory; no independent second-rater agreement. | No evidence that annotation inconsistency is the primary cause. The single structural discrepancy is not a demonstrated explanation for no_boots failure. |
| Insufficient visual information | Size-stratified failures, geometry indicators, and 640-vs-960 inference sensitivity | Not directly tested. No systematic occlusion, visibility, lighting, blur, pixel-size, or target-observability scoring was performed. The higher-resolution test did not improve no_boots detection but does not establish visual insufficiency or rule out visibility effects. |
| Model limitations | One completed architecture (YOLO11m); no comparable second-architecture experiment | Unresolved. Architecture-specific limitations cannot be separated from data and domain effects in this design. |

## 5. Critical and major limitations

1. **Causal attribution remains unresolved.** No controlled class-balanced sampling, class reweighting, annotation correction, visibility intervention, or comparable second-architecture experiment was completed.
2. **Visual information is not directly measured.** The inference-resolution comparison is exploratory and cannot substitute for a structured visibility/occlusion audit or training intervention.
3. **Annotation inconsistency is not established as the primary mechanism.** The available structural and AI-assisted evidence is bounded and does not provide independent human adjudication.
4. **The previously reported recall-only disagreement count lacked source traceability and has been removed** from G06 and Supplementary Methods; no substitute count has been inserted.
5. **The inference-resolution bootstrap is conditional on 15 images and three fixed checkpoints.** It does not quantify training-seed or site-level uncertainty.
6. **The source-mask bounds are not actual subset rescoring** and must not be described as revised test performance.
7. Exact page/line anchors must be refreshed after the final line-numbered G06 PDF is regenerated.

## 6. Recommended disposition and next action

**R1.4 remains PARTIALLY ADDRESSED.** The current manuscript now contains substantial class-specific error analysis and correctly distinguishes measured outcomes from plausible mechanisms. The evidence supports low training support and scale distribution as possible correlates, but it does not establish that either is the primary cause. Annotation, visual-information, and architecture-specific mechanisms remain unresolved.

No new training or inference is required to provide an evidence-bounded response. If the authors intend to identify a primary cause rather than report plausible correlates, a prespecified controlled intervention is required (for example, a class-support intervention with unchanged data/splits and fixed evaluation), with annotation/visibility adjudication or a second architecture considered as separate questions. These are additional experiments, not completed evidence.

### Approved response strengthening (inserted into G07 on 14 December 2026)

> We agree that class-specific safety failures require interpretation beyond aggregate detection metrics. At the frozen operating point, Construction-PPE-trained models produced no true-positive no_boots detections either in-domain (0 TP, 45 FN opportunities) or on Y-PPE (0 TP, 90 FN opportunities). Y-PPE-trained models achieved 33 TP and 57 FN opportunities in-domain, but no true positives on Construction-PPE (0 TP, 45 FN opportunities). The three-seed consensus audit further showed that all 15 Y-PPE-to-Construction-PPE and all 30 Construction-PPE-to-Y-PPE no_boots objects were missed by all three seeds in the respective transfer directions.
>
> The dataset audit identified lower Construction-PPE no_boots training support (74 versus 226 instances) and a different size distribution (77.0% small, 23.0% medium, and no large training instances, compared with 30.5% small, 21.2% medium, and 48.2% large in Y-PPE). These are plausible correlates, but they are not sufficient explanations: all 30 no_boots objects in the Construction-PPE-to-Y-PPE test set were missed across small, medium, and large bins, including 14 large objects. Construction-PPE no_helmet also had substantially higher training support (352 instances) but near-floor in-domain recall.
>
> The structural annotation audit found no exact duplicate annotation rows or opposite-state overlaps at IoU ≥ 0.50, although one byte-identical Y-PPE training-image pair had differing boots-box geometry. The supplementary AI-assisted screening remains exploratory, and no independent second-rater agreement is available. We therefore cannot identify annotation inconsistency as the primary cause.
>
> The focused geometry diagnostic found no same-class no_boots overlap at IoU ≥ 0.50 in either cross-domain direction at confidence 0.001. Increasing inference resolution from 640 to 960 did not recover cross-domain no_boots true positives; the paired analysis on 15 Y-PPE positive images showed lower point estimates at 960, with only the nominal precision interval excluding zero. These diagnostics do not establish that the targets were visually unobservable, because systematic visibility and occlusion measurements were not performed.
>
> Finally, only YOLO11m was completed in the current comparative experiment. No additional architecture or controlled training/data intervention was completed. Consequently, the study cannot determine whether the failures are primarily attributable to class imbalance, annotation semantics, insufficient visual information, or architecture-specific limitations. We have revised the interpretation to present support and scale differences as plausible correlates, not causal findings, and identify controlled interventions and additional architectures as future work.

## 7. Audit decision

- R1.4: **Partially addressed; do not close as a causal-mechanism question.**
- Existing class-specific and diagnostic evidence: **verified at count/summary level within the scopes stated above.**
- The previously reported recall-only comparison count: **removed from G06 and Supplementary Methods because its source comparison file was not available; no substitute count was inserted.**
- No retraining, new inference, label edits, split changes, checkpoint changes, or primary-metric changes were performed.
- G06 and Supplementary Methods were updated to remove the unsupported recall-only count; G07 now contains the approved expanded R1.4 response. No new training, inference, threshold selection, or primary-metric recomputation was performed.