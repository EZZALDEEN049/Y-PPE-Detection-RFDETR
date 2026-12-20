# Phase 1.3 — V42-C1 non-additivity integration decision
Date: 2026-12-21
Branch: `research/v30-progressive-xai-2026-11-22`
Decision: **INCLUDE as a post hoc exploratory secondary diagnostic; do not alter primary endpoint.**

## Rationale
The V42-C1 residual analysis is methodologically relevant to interpreting cross-resolution perturbation maps, is already computed from the immutable archived V38-B outputs, and has explicit limitations and denominators. It is suitable for transparent reporting as an exploratory secondary analysis, provided it is not represented as a preregistered endpoint, causal interaction decomposition, evidence of additive feature contributions, or a reason to prefer one fill operator.

## Definition
For each coarse 4×4 region c:
`E_c = Δ_coarse(c) − Σ[j=1..4] Δ_fine(child_j)`.
The target-level MAE is the mean absolute residual over 16 aligned coarse regions. The comparison is between one coarse-region perturbation and four separate fine-cell singleton perturbations, conditional on model outputs and target matching. It is on the raw detector-score scale, not the area-normalized density scale.

## Values integrated
- Gray fill: 45 estimable targets, 720 regions, mean target MAE 0.02378694; |E|≥0.05 in 62 regions; opposite nonzero signs in 169/720; opposite signs with both magnitudes >0.01 in 20/176; all-five-MATCHED subset 672 regions, MAE 0.01422895.
- Blur fill: 15 estimable targets, 240 regions, mean target MAE 0.01635151; |E|≥0.05 in 12 regions; opposite nonzero signs in 69/240; opposite signs with both magnitudes >0.01 in 7/53; all-five-MATCHED subset 228 regions, MAE 0.01207106.
- Paired sample: 14 targets across eight images; gray MAE 0.01833447, blur MAE 0.01550684; blur-minus-gray mean paired difference −0.00282763; equal-image difference −0.00504081; descriptive 5,000-resample image-block bootstrap interval [−0.01774268, 0.00618643], seed 426301, includes zero.
- Paired cross-grid rank means remain gray 0.69425880 and blur 0.48109244. Rank agreement and raw-scale residual magnitude are distinct diagnostics.

## Manuscript integration
Updated `ARRAY_MANUSCRIPT_V43_06A_NUMERIC_STYLE_WORKING_2026-12-15.md`:
- Added Results subsection 3.8 with definition, denominators, paired estimates, uncertainty, and caveats.
- Added a short Discussion paragraph in 4.2 to prevent causal/additivity overinterpretation.
- Did not add the post hoc result to the abstract or redefine the primary endpoint.
- Preserved all existing primary values, target selection, missingness and AUC statements.

New main manuscript blob: `d5ecdf27df6aed2222715d2596c4dd799bcd64b1`
Commit: `503d51785adaaab136af6bd4f9f6d727a3978fbd`

Updated `ARRAY_SUPPLEMENT_V43_02_S2_WORKING_2026-12-10.md`:
- Added S2.13 with the full exploratory residual table, sign diagnostics, matching-only sensitivity, paired image-block bootstrap and interpretation limits.
- Preserved T05, T30 and T47 as undefined in the primary 48-target table.
- No image, raw box, original source ID, annotation, or new model output added.

New S2 blob: `f58155e66b51d31e97626397eb8352120bf23b28`
Commit: `2485143194df32526c48806920ff1d906e534310`

## Verification performed after edits
- Confirmed both files contain the new section(s).
- Confirmed main abstract and primary 45/48, Spearman, Kendall and top-four statements remain unchanged.
- Confirmed the existing 48-target missingness table still retains T05, T30 and T47 as ambiguous/NA.
- Confirmed the main manuscript and S2 include the paired bootstrap interval and the residual definition.
- No model calls, retraining, Test access, source-data edits, label edits, or original result modifications.

## Remaining quality gates
1. Full numeric row-by-row verification of the inserted S2.13 table against the archived V42-C1 result JSON/script should be recorded from the immutable artifact; the present integration used the exact aggregate values and denominators in the executed V42-C1 audit record.
2. Rebuild the editable DOCX/PDF and supplementary files: the prior V43-06A build manifest is stale after the main manuscript and S2 changed.
3. Conduct full-page visual proof of the rebuilt files, including equations, table width, line wrapping and supplementary section numbering.
4. Confirm Array-specific formatting and supplementary upload inventory.
5. Do not treat this edit as closure of ethics, image rights, minors/privacy, author review, or Zenodo gates.

## Disposition
**Integration decision: PASS. Phase 1.3 overall: PARTIAL pending refreshed build and QA.**
