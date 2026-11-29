# V42-A — Scientific reorientation for Array
Date: 2026-11-30. Working research record, not a submission-ready manuscript.

## Scope and preservation
Target journal: Array (Elsevier); proposed regular research paper, pending portal verification. Preserve V41, all frozen model outputs, original source data and Zenodo v1 (10.5281/zenodo.24489644). Do not retrain, access protected Test for development, perform paid inference, upload data or complete submission in this phase. The full journal-specific guide returned HTTP 403; article-type and formatting compliance remain open. Elsevier transfer service allows revision before final submission: https://www.elsevier.com/publishing/publish-in-a-journal/submission-and-decision/article-transfer-service

## Scientific reframing
The existing paper is a conditional diagnostic of target-matched perturbation responses, not a new detector or validated explanation algorithm. The primary question is how spatial granularity and fill operator alter matched-instance evidence rankings and how these changes relate to baseline detection characteristics. A proposed additional endpoint is the signed non-additivity residual: e_c = delta_coarse(c) - sum(delta_fine(j)) over the four registered children. It is a score-response contrast, not a causal interaction estimate or evidence of attribution truth. Full region-level residual analysis remains pending because the raw JSON body could not be retrieved in this session.

Working title: Spatial and Operator Sensitivity of Black-Box Explanations for Personal Protective Equipment Detection

Proposed contribution wording:
We provide a reproducible, instance-matched diagnostic of how grid aggregation and occlusion replacement affect the spatial ranking of evidence in a fixed PPE detector. The analysis preserves ambiguous and missing responses, distinguishes matched-output scores from internal model responses, and quantifies variation at the image and target levels. The diagnostic does not establish causal explanation fidelity or independent-site generalization.

## Literature anchors and remaining gaps
- D-RISE: randomized masking and localization/category similarity; https://openaccess.thecvf.com/content/CVPR2021/html/Petsiuk_Black-Box_Explanation_of_Object_Detectors_via_Saliency_Maps_CVPR_2021_paper.html
- D-MFPP: segmentation-derived perturbations and detector-oriented evaluation; https://doi.org/10.1016/j.rineng.2024.103498
- BODEM: hierarchical random masking; https://arxiv.org/abs/2303.17249 (do not claim hierarchical occlusion itself is novel).
- D-CRISP: combined randomized and segment perturbations; https://doi.org/10.3233/FAIA250809
None has been implemented as a comparator in V41. A random ordering of existing cells is not D-RISE. A future reduced-budget comparison must label the implementation and budget explicitly and use an independently defined evaluation perturbation.

## Actual exploratory analysis
Sources (Git blobs):
- outputs/v38b_authorized_2026-11-23/V38_B_FINAL_NUMERICAL_RESULTS_SUMMARY_2026-11-23.json: f65cd9c0d91159fb47c1e73701ab7c97e8ecf006
- V38_B_FROZEN_CANDIDATE_SAMPLE_2026-11-23.json: 2445e0a02ce69b3eb44b07763c0ea51d096fae4a

Joined 48 unique target records to frozen manifest by target ID, checking matching source IDs. Excluded 3 undefined rho values from coefficient analyses without replacement. The remaining 45 targets cover 24 source-image clusters.
- Mean cross-grid rho: 0.6489788814589972.
- Spearman(archived V26 baseline confidence, cross-grid rho): 0.3557239382798519.
- Spearman(archived V26 reference IoU, cross-grid rho): 0.2140668782128614.
- Mean target-level mean absolute density difference: 0.3803944093651114 (existing signed-density metric, not unnormalized residual).
- Fine-grid LOST count >0: 39 valid targets, mean rho 0.6423361151072893; zero fine-grid LOST: 6, mean rho 0.6921568627450979. All 45 valid targets have at least one coarse-grid LOST event in the archived summary, so no coarse-grid zero-loss comparison is possible. These counts are operational nonmatches, not internal zero responses; they share the same underlying measurements as rho.
These are post-hoc descriptive associations of selected, development-exposed detections. No p-values, causal interpretation, independent-observation inference, or prediction model. Confidence and IoU are V26 archived baseline properties, not newly measured independent outcomes. Further analysis needs image-cluster sensitivity and checks of confounding by size/class/scene. Do not replace existing primary endpoint.

Reproduction (from research/seer-ppe, Python with SciPy):
```python
import json
from pathlib import Path
from scipy.stats import spearmanr
base = Path(".")
s = json.loads((base / "outputs/v38b_authorized_2026-11-23/V38_B_FINAL_NUMERICAL_RESULTS_SUMMARY_2026-11-23.json").read_text())
p = json.loads((base / "V38_B_FROZEN_CANDIDATE_SAMPLE_2026-11-23.json").read_text())
m = {t["target_id"]: t for t in p["targets"]}
rows = s["individual_target_numeric_rows"]
assert len(m) == len(rows) == len({t["target_id"] for t in rows}) == 48
assert all(m[t["target_id"]]["source_id"] == t["source_id"] for t in rows)
v = [t for t in rows if t["rho"] is not None]
assert len(v) == 45 and len({t["source_id"] for t in v}) == 24
for key in ("baseline_confidence_from_v26", "baseline_author_reference_iou"):
    print(key, spearmanr([m[t["target_id"]][key] for t in v], [t["rho"] for t in v]).statistic)
```
The actual calculation used JavaScript average ranks and Pearson correlation of ranks; this Python equivalent is provided for later independent reproduction, not claimed executed.

## Next gate
1. Verify archive access and geometry for magnitude/sign non-additivity analysis. Assess confidence, normalized target area and scene density with explicit image clustering and missingness.
2. Verify frozen YOLO11m checkpoint identity/availability and label compatibility; use independent source cohort only if legitimate access/rights and provenance are established.
3. Specify a bounded, comparable D-RISE baseline (official implementation: https://github.com/aklein1995/drise_dmfpp_ddeletion), matched targets and separate evaluation operator; no inference without a defined budget.
4. Align title/abstract/intro/contributions/results/discussion and cover letter to actual evidence; confirm Array author instructions directly. Check the prior AI-assisted schematic against Elsevier image policy; remove or redraw by author as appropriate. Outstanding ethics determination, permissions and final author review must be resolved; do not fabricate exemption or consent.
5. If new results are released, curate and validate a new Zenodo version, preserving v1. No new data release or final submission is authorized by this record.
