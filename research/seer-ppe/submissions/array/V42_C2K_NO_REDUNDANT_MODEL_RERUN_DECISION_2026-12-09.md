# V42-C2-K — No redundant model rerun decision
Date: 2026-12-09. Decision after reviewing the exact V42-C2-F live compatibility record (blob 7ce9889528b30889148e6e282999c9f0c1018b79).

## Accepted completed evidence
On 2026-12-07, exactly two successful live Roboflow connector inference calls were already executed, with zero retries, on the same existing source image (frozen rank 3, 1200x800): RF-DETR Small package 7ee34fce76456d9ff4cfe6e7049aad1e and YOLO11m package 9cabe999151428d2e2e9fb145a75c813. Both returned five valid detections for the same five observed classes. Each model's five predictions matched the five current reference boxes at IoU >=0.5, with zero FP/FN for this single image. Local validation of the structured connector-returned JSON succeeded.
This is accepted as the already completed two-model live compatibility smoke. Do not repeat these model calls or spend inference credits to re-establish compatibility.

## Explicit limits
This is one retrospective RF-selected, development-exposed image, not the full comparative benchmark and not an independent XAI or accuracy validation. The two model calls used the native Roboflow connector, not the newly written direct HTTP adapter; raw HTTP wire bytes and common SQLite persistence were not demonstrated. The exact identical source bytes at provider ingress were not independently proven in that earlier test. No performance superiority claim follows.

## Decision
- Mark native connector live compatibility V42-C2-F COMPLETE and accepted.
- Do not require a new YOLO11m or RF-DETR inference solely for compatibility.
- Direct HTTP smoke is optional and only justified if the team explicitly chooses the HTTP adapter as the execution channel for the subsequent 2,448-attempt pilot and needs to verify raw-response capture/package metadata in that exact channel. It is not an additional scientific experiment.
- If continuing with the already-proven native Roboflow connector, design an evidence-preserving adapter for its structured responses and test persistence offline; do not assume it yields raw HTTP wire bytes.
- Full V42-C3 comparative perturbation experiment remains distinct and unexecuted. It requires ethics/rights clearance and explicit exact-root/budget authorization.
- No new inference, no new credits, no model/data changes in this decision.
