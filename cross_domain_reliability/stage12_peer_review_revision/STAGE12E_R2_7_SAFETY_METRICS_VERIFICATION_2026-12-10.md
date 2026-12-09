# Stage 12E — R2.7 independent safety-metrics verification and handoff

Date: 2026-12-10. Internal administrative stage tracking only; no stage identifiers are required in the publication text. This record consolidates a recovered conversation with existing branch evidence. It does not introduce a new experiment. Preserve prior Stage 11/12 records and original result files. No new training, retraining, checkpoint continuation, inference or test-based threshold selection is authorized under the current author decision. Unfulfilled experimental requests must be transparently identified and addressed by evidence-bounded rebuttal where appropriate, not counted as fulfilled.

## Source verification
- Retrieved original stage6_all_metrics.json from restricted author storage and independently parsed all 12 evaluation cells (6 YOLO11m last.pt checkpoints, three seeds per source: 17/42/2026). SHA-256: f0ef34b61a7652ea3f28238b22d978c3dc695c9a28a26504973d77d35fdedc89.
- Confirmed operating confidence 0.25, matching IoU 0.50, NMS IoU 0.70, and three seed records per direction. Y test 186 images, C test 138 images.
- Retrieved threshold_diagnostics_per_seed.csv (252 unique evaluation/class/threshold records; TP+FN=GT in all rows) and threshold_diagnostics_summary.csv (84 class-direction-threshold rows); independently aggregated 28 direction-threshold groups. All 84 summaries matched per-seed TP/FP totals and mean recall/FPPI within 1e-12.
- Independently compared all 128 unique records in [reconciled evidence](evidence/stage12e_safety_metrics_reconciled.csv), blob 7d1d4990ee1976fc491ecbe74fd2f838181116fe: 16 fixed-operating-point rows and 112 archived AP-match diagnostic rows. Counts, support, recall, FNR, precision (undefined when no predictions), F1, FPPI, macro recall/FNR and worst-class recall checked against source aggregates to tolerance 1e-12; zero discrepancies. No raw private source files or private access URLs published.

## Verified primary aggregate values (three negative-state classes)
| Direction | TP | FP | FN | Seed-image opportunities | Micro recall | Micro FNR | Macro recall | Macro FNR | Precision | FPPI | F1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Y→Y | 126 | 41 | 270 | 558 | .318182 | .681818 | .326407 | .673593 | .754491 | .073477 | .447602 |
| C→C | 6 | 15 | 303 | 414 | .019417 | .980583 | .015545 | .984455 | .285714 | .036232 | .036364 |
| Y→C | 19 | 156 | 290 | 414 | .061489 | .938511 | .052111 | .947889 | .108571 | .376812 | .078512 |
| C→Y | 5 | 0 | 391 | 558 | .012626 | .987374 | .012987 | .987013 | 1.000000 | .000000 | .024938 |

Micro recall=TP/(TP+FN); micro FNR=FN/(TP+FN); macro recall/FNR=unweighted class means; precision=TP/(TP+FP) if defined; F1=2TP/(2TP+FP+FN); FPPI=sum FP/(3*N_test), including all held-out images. Per-class values are in the verified CSV. Repeated seed-object/image opportunities are not independent workers, images or acquisition clusters. C→Y precision 1.0 rests on just five correct predictions and 391 misses; both transfer directions have zero no_boots recall. FPPI is an annotation-relative false-positive detection burden, not operational false alarms or worker-safety outcomes.

## Separate archived AP-match threshold diagnostic
| Direction | Confidence | TP | FP | FN | Micro recall | FPPI |
|---|---:|---:|---:|---:|---:|---:|
| Y→C | .25 | 21 | 151 | 288 | .067961 | .364734 |
| Y→C | .001 | 37 | 528 | 272 | .119741 | 1.275362 |
| C→Y | .25 | 6 | 0 | 390 | .015152 | .000000 |
| C→Y | .001 | 15 | 48 | 381 | .037879 | .086022 |

The Y→C FPPI ratio is 528/151=3.4967. This is a diagnostic with a different matching procedure, not the Stage 6 operating-point estimate; never combine the two protocols or select a test-informed threshold. No field alert counts, worker compliance, injury or latency measurement claimed.

## Acceptance gate and current status
The following seven equal-weight checklist items define administrative progress for this intake record, not journal acceptance or scientific certainty. Items are counted only if verified in this session.
- [x] Original source records and operating point recovered.
- [x] Micro/macro recall and FNR recomputed.
- [x] Precision and F1 recomputed, undefined precision handled.
- [x] Class-specific and pooled whole-test FPPI verified.
- [x] Separate threshold trade-off verified against both source CSVs and existing GitHub aggregate.
- [ ] Read back the final revised manuscript and verify exact text/tables, limitations and final anchors.
- [ ] Read back final point-by-point response and verify the corresponding claims and final anchors.

Technical count-level analysis: 5/5 = 100% within this defined scope. Entire R2.7 closure checklist: 5/7 = 71.43% independently verified (two document-level checks pending). The existing evidence register records prior working manuscript integration at sections 2.5, 3.3, Tables 6–8 and Discussion; the actual current DOCX was not opened in this session. Do not infer that these edits are absent. Status: ANALYSIS_VERIFIED / FINAL_DOCUMENT_CLOSURE_PENDING. No operational field study required by this checklist; distinguish unmeasured outcomes from object detection. No manuscript or response file altered in this intake.

## Sequential recovery rule
Use existing revision/stage12 records rather than renumbering completed historical stages. Subsequent conversation intake must first reconcile source, scope and existing evidence, document what is verified and pending, and preserve immutable historical results. Administrative stage gates are completed only after their acceptance checks pass, not by dropping blocked reviewer requests from the denominator. Final handoff culminates in verified journal resubmission, not simply draft preparation. Current intake is not a claim that earlier stages are complete; the master sequence must be reconciled against the remaining supplied conversations. 
