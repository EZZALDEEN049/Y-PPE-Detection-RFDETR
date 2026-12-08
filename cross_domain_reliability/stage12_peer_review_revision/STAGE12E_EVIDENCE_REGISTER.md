# Stage 12E — revision evidence register

Roboflow training route closed at Stage12D-R2. No new training performed. This branch contains draft manuscript patches and a proposed point-by-point response, plus a manual audit protocol and reproducible descriptive safety metrics. The manuscript PDF and old response DOCX have not been overwritten. The manuscript's editable source is needed to integrate patches. The author must confirm historical checkpoint rationale and supply human review ratings before any claims of completed review.

| Evidence | Run / artifact |
|---|---|
| Y-PPE structural audit | 47718426431 / 16016750394 |
| Filtering composition | 47718685477 / 16016661612 |
| Exact image endpoint intervals | 47719725711 / 16016738242 |
| Historical duplicate-label discrepancy and export outliers | 47949391928 / 16118038110 |
| Additional safety metrics | evidence/stage12e_safety_class_metrics.csv and evidence/stage12e_safety_direction_metrics.csv, calculated from archived Stage11E full-precision estimates with integer and denominator checks |
| Manual review | deterministic sampling and empty private forms; actual human review pending |

All new numeric evidence is diagnostic/descriptive, not a new detector trial. R2.2, R2.8 standard training, R2.5 intervention, R1.2/R2.3 cross-domain semantic validation and R2.7 operational false-alarm analysis remain incomplete.

## 8 December 2026 — recovered evidence update
See [verified update](STAGE12E_RECOVERED_EVIDENCE_UPDATE.md) and [reconciled safety metrics](evidence/stage12e_safety_metrics_reconciled.csv). This update supersedes earlier unavailability statements: both frozen datasets and six YOLO checkpoints are available; Stage 11E2 AP bootstrap completed, cross-domain structural audit completed, archived confidence diagnostics and focused CPU no_boots geometry diagnostics completed. R2.7 object-level FPPI and recall/precision/F1 evidence is available; operational alert rates remain unmeasured. No human visual review or inter-rater agreement was performed. No new training. R2.2, R2.5 causal interventions and R2.8 standard training remain open. The working patches and response are not the final manuscript or submitted letter.
