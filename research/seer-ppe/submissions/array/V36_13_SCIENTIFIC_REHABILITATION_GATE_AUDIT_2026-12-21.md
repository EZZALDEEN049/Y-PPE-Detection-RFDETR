# Phase 1.3 — Scientific rehabilitation gate audit
Date: 2026-12-21
Working source: `submissions/array/ARRAY_MANUSCRIPT_V43_06A_NUMERIC_STYLE_WORKING_2026-12-15.md`
Branch: `research/v30-progressive-xai-2026-11-22`
Disposition: **PARTIAL — archived numerical reproduction accepted as previously completed; manuscript integration/author-proof gates remain open.**
Constraint: no new model inference, retraining, Test access, source-data edits, annotation edits, or changes to frozen experimental results.

## 1. Phase interpretation
No repository record explicitly defines a numbered "Phase 1.3". For this audit, Phase 1.3 is operationally interpreted as scientific rehabilitation of the current Array manuscript using completed, archived analyses only: (i) align research question and novelty with actual evidence, (ii) reconcile primary and secondary endpoints, (iii) audit statistical units, missingness and limitations, and (iv) ensure no claims exceed the saved results. If the project owner uses a different formal definition of Phase 1.3, the task mapping must be updated before declaring the phase closed.

## 2. Sources inspected
- V42-A scientific reorientation: blob `a557fd84c062815df4174939c4123cd74baf6cd0`.
- V42-B novelty gate: blob `2791bb86391a73711f445257b508e1a55d8086fa`.
- V42-C1 non-additivity/benchmark feasibility: blob `2006aa0a65814c7235e2a86167c4a63de9e8e211`.
- V42-B exploratory covariate results: blob `abd3633e2b757f4674a5624a293264fb84e1db9d`.
- V42-C response residual results: blob `c3190fa6d4f729115fc043b108e6ada8e22a16b8`.
- Current V43-06A manuscript after reference-format correction: blob `ede14ea8697f40d8ae9ca36606b428e12593ec4a`.
No new inference or experiment was executed.

## 3. Scientific positioning — PASS with controlled scope
The current manuscript's central question is defensible as a conditional diagnostic: how target-matched signed spatial sensitivity rankings agree across fixed 8×8 and 4×4 grids, and how the result changes under the tested fill operator.
The manuscript correctly avoids claiming:
- a new detector or universally novel explainer;
- causal explanation validity or attribution ground truth;
- independent construction-site generalization;
- worker-level PPE compliance accuracy or safety benefit;
- superiority to D-RISE, D-MFPP or another published method;
- architecture-independent or optimal-resolution behaviour.

The manuscript's stated target population remains selected, eligible, development-exposed Validation detections from one unchanged RF-DETR Small hosted checkpoint. It excludes missed detections, unmatched false positives, subthreshold candidates and unresolved target matches. The 459-image object-level F1 is not worker-level compliance performance. This boundary must remain in the abstract, methods, discussion and conclusion.

## 4. Archived primary evidence — reconciled, no repeat required
- 459-image current-reference object-level diagnostic evaluation: archived.
- Historical V30/V33/V34 cohort: 10 target instances in 8 images; mean Spearman 0.5416, mean Kendall tau-b 0.4239, top-four overlap 65%.
- Separate V38-B extension: 48 frozen targets across 24 development-exposed Validation images; 45 estimable and 3 ambiguous; target-weighted mean rho 0.6489789, image-balanced mean rho 0.6507584, mean tau-b 0.5197414, top-four overlap 66.6667%.
- Paired gray/blur operator comparison: 14 paired targets across 8 images; mean rho 0.6942588 (gray) versus 0.4810924 (blur), paired blur-minus-gray difference -0.2131664.
- Progressive curves: 11 evaluable targets, 264 valid AUC values; deletion-floor saturation in 10/11 targets is already disclosed in the manuscript.
- V42-B archived covariate associations and V42-C1 residual analysis: completed post-hoc archived analyses; zero new model calls.

The historical ten-target cohort and the 48-target extension must remain separate; they are not pooled as a single sample or treated as a prospective improvement.

## 5. Critical integration finding — V42-C1 residual analysis is not yet in the current manuscript
V42-C1 calculated a distinct raw-score-scale non-additivity residual:
`E_c = delta_coarse(c) - sum(delta_fine(children of c))`.
For the 45 gray-fill estimable targets, target MAE averaged 0.02378694 across 720 coarse regions; for 15 blur-fill estimable targets, 0.01635151 across 240 regions. In the same 14 paired targets, gray MAE was 0.01833447 and blur MAE 0.01550684; the mean target delta (blur minus gray) was -0.00282763, with image-block bootstrap interval [-0.01774268, 0.00618643] including zero. Rank agreement and raw-scale residual magnitude tell different stories. Smaller absolute responses can mechanically reduce raw residuals; this must not be interpreted as blur being superior or as a causal interaction.

The current V43-06A manuscript discusses the sum of fine-grid area-normalized densities as an area-weighted aggregation and explicitly warns it is not a physically equivalent joint four-cell perturbation. It does **not** report the V42-C1 raw-score residual endpoint or its limitations. This is a genuine evidence-to-manuscript integration gap. The residual analysis is post-hoc and should be labelled exploratory/secondary if included; it must not replace the prespecified cross-resolution rank-agreement primary endpoint.

Recommended action: add a clearly labelled exploratory subsection and a compact S2 table only after independently rerunning the saved offline audit script against the immutable JSON (no model calls), confirming the paired denominators and bootstrap seed, and checking that the exact statistic definition is unambiguous. If the author elects not to expand scope, explicitly document it as an archived exploratory analysis not used in the submitted claims.

## 6. V42-B covariate analyses — do not overinterpret
The archived associations are modest/descriptive: confidence rho 0.3557, reference IoU 0.2141, relative box area 0.2096, annotation count -0.2361 and detector-box count -0.1917. Their image-block descriptive bootstrap intervals include zero for IoU, area, annotation count and detector count; confidence's interval is positive but is post-hoc and based on 24 development-exposed image clusters. Counts proxy scene density and are not verified occlusion. The manuscript need not add all five as confirmatory claims. If used, they belong in exploratory supplement with image-cluster sensitivity and explicit no-causal/no-population-inference language.

## 7. Other scientific integrity checks
| Check | Status | Note |
|---|---|---|
| Primary endpoint is clear | PASS | Signed target-matched cross-grid rank agreement |
| Historical and extension cohorts separated | PASS | No pooling |
| Unit of analysis and clustering | PASS | Image clusters distinguished from repeated perturbation records |
| Ambiguous/missing targets retained | PASS | 3/48 remain undefined; no imputation |
| LOST interpretation | PASS | Not equated to internal zero model response |
| Gray/blur comparison denominator | PASS | Paired 14-target result distinguished from unpaired counts |
| AUC interpretation | PASS with limitation | Within-protocol only; deletion floor disclosed |
| Causal/faithfulness claims | PASS | Explicitly disclaimed |
| A5/A6 superiority | PASS | No superiority claim |
| V42-C1 residual integration | OPEN | Not currently in manuscript/S2 |
| V42-B covariate integration decision | OPEN / OPTIONAL | Should remain exploratory or be omitted |
| Full second-detector comparison | NOT REQUIRED for this diagnostic framing | Feasibility only; do not run without new approved protocol |
| Independent-site validation | NOT AVAILABLE | Must remain a limitation, not a phase task that triggers new experiments |

## 8. Decision and closeout requirements
Phase 1.3 is **not yet closed** because V42-C1 contains a completed, potentially relevant secondary analysis that is not reconciled in the current manuscript, and the numbered phase definition is not present in the repository. The previously executed offline reproduction is accepted; it is not a pending task. The core primary evidence and bounded scientific framing are already in place.

To close Phase 1.3 without repeating experiments:
1. **ACCEPTED AS ALREADY COMPLETED — do not rerun.** V42-C1 records recovery of the complete raw JSON, audit of 5,120 region records, matching of 48 targets across 24 images, independent recalculation of rank correlations and magnitude differences, and validation of geometry/status handling. The saved result artifact and audit script are identified in V42-C1. No additional reproduction is required absent a concrete discrepancy.
2. Decide whether to integrate that result as a clearly post-hoc exploratory secondary endpoint or to keep it out of the paper and record a reasoned exclusion.
3. Decide whether V42-B covariates remain excluded or are included only as exploratory supplement; do not promote them to confirmatory hypotheses.
4. Make a controlled manuscript/S2 edit only for the selected disposition; preserve the primary endpoint and all frozen numerical outputs.
5. Run consistency QA across abstract, methods, results, discussion, conclusion, tables and supplements; then record a Phase 1.3 GO/NO-GO.

No new experiment is justified or requested by this audit.
