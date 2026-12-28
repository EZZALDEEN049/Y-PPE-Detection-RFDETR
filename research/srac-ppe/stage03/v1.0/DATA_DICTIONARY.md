# SRAC-PPE v1.0 data dictionary and split contract

The [analysis plan](PROTOCOL.md) defines the estimands. This dictionary specifies the restricted study records. Keep all populated rows, identity keys, images, credential material, employment details and policy documents out of the public repository. All IDs are opaque immutable tokens. Use ISO 8601 UTC timestamps, decimal probabilities on [0,1], booleans true/false and integer counts. No sentinel such as 0 may substitute for missing evidence.

## 1. Site and frame records

| Fields | Type or permitted values | Purpose |
|---|---|---|
| site_id, permission_id, ethics_record_id, authority_id | Required codes | One site, independent ethics determination and authority for permitted uses |
| frame_lock_utc, start_utc, end_utc, capture_plan_id, retention_plan_id | UTC times and codes | Lock the full period, authorized zones, cameras, cadence, shifts, permitted inference route and retention terms before sampling |
| camera_id, source_id, session_id, episode_id, scene_family_id | Required codes | Camera, source video, session and cross-camera event relationships |
| linkage_ref, acquisition_group_id | Restricted linkage record and final component code | Link repeated workers, related events and sources transitively. The linkage table is inaccessible to the runtime pipeline. |
| image_id, sha256, capture_utc, width_px, height_px | Distinct image code, 64 hex characters, UTC, positive integer pixels | Exact identity and coordinate frame. Preserve originals. |
| shift_id, zone_id, task_id | Coded assignment or UNKNOWN | Prospective context only. UNKNOWN cannot silently resolve the policy. |
| lineage_ref, overlap_status, review_ref | Record, PASS / QUARANTINE / EXCLUDE, audit code | Cover detector training, old probes, all development material and within-study overlap. A unique hash is insufficient. |
| eligible, exclusion_reason | Boolean and coded reason if false | Permission, source, quality or inventory gate. No filtering by algorithm success. |
| split, split_rank, partition_rank | F / C / T / reserve, positive integers | Sorted component order and within-partition order from selection.partition. No overrides. |
| frame_rank, index_frame, inventory_lock_utc | Positive integer, Boolean, UTC | Only frames with confirmed workers enter the draw. Preserve the candidate list and all rejection reasons. |

## 2. Independent readers and reference data

Primary keys are image_id, worker_gt_id, reader_id and label_version for readings. Keep separate files for the two readers and the adjudicated inventory. Derive a persistent adjudicated person ID via the blinded box match and disagreement log. Do not derive it from the detector.

| Fields | Type or permitted values | Purpose |
|---|---|---|
| worker_gt_id, reader_id, adjudicator_id, label_version, recorded_utc | Coded IDs, version, UTC | Pseudonymous reference and audit trail. Adjudicator is mandatory on disagreements. |
| worker_bbox_xyxy | Four ordered pixel coordinates | Visible extent, origin at top left. Use continuous half-open boxes, positive dimensions and no pixel offset in IoU. |
| person_status, worker_rank, index_worker | WORKER / NOT_WORKER / UNRESOLVED, optional integer, Boolean | Rank only confirmed workers in the selected frame. One index worker per group. |
| head_visibility | VISIBLE / PARTIAL / NOT_VISIBLE / UNRESOLVED | Offline only. Never used to gate a prediction. |
| gt_helmet_requirement, gt_rule_ref | REQUIRED / NOT_REQUIRED / UNKNOWN, evidence code | Independent adjudication. A definite value requires applicable documentary evidence. |
| gt_helmet_wearing, gt_association | WORN / NOT_WORN / UNCERTAIN and MATCHED / CONFLICT / MULTIPLE / UNMATCHED / NOT_ASSESSABLE | A nearby or carried helmet cannot establish compliance. |
| gt_state | violation / compliant / not_required / indeterminate | Derive from section 4 for confirmed workers only. Retain missing role cases separately. |
| adjudication_state, reason_code, final_utc | FINAL / PENDING / EXCLUDED_WITH_REASON, code, UTC | Unresolved final states remain explicit. A pending annotation cannot enter evaluation. |
| utility_member, risk_member, risk_rank | Booleans, nullable positive integer | First 400 C or 300 T components for utility. First 400 C or 300 T positive index workers for risk. Membership can overlap within a partition. |

The old shared ppe_required input is forbidden. Never coerce UNKNOWN to a false Boolean. Preserve per-reader labels, disagreements and reasons for adjudication independently of the derived endpoint.

## 3. Prediction and runtime policy

The inference process receives only authorized image bytes and the prospectively available context. Every recorded source must be traceable to a policy valid at capture. A nonempty source field alone cannot verify authority.

| Fields | Type or permitted values | Purpose |
|---|---|---|
| run_id, image_id, model_id, class_map_hash, config_hash, code_commit, environment_hash | Codes and full digests | One prediction manifest per frozen run. Keep every native class. |
| request_utc, response_hash, inference_status | UTC, digest, OK / FAILED | Empty successful output is different from service failure. A failed run blocks confirmation. |
| proposal_id, class_name, bbox_xyxy, confidence | Proposal code, native class, pixel box, probability | One row per proposal. Keep unmatched people and duplicates. |
| policy_helmet_requirement, policy_source_id, policy_valid_from, policy_valid_to | REQUIRED / NOT_REQUIRED / UNKNOWN, authority code, validity interval | Missing, conflicting or unsupported policy becomes UNKNOWN. Use documented open-ended validity if applicable. |
| equipment_proposal_id, evidence_ok, gate_reason, x, p_violation | Optional link, Boolean, code, nullable signed confidence, nullable probability | Absent or conflicting evidence fails closed. No ground-truth field enters the score. |
| policy_id, clear_threshold, alert_threshold, decision, decision_utc | B0–B6 or declared variant, nullable cutoffs, code, UTC | Runtime decision is CLEAR, ALERT, REVIEW or NOT_REQUIRED. Log every proposal once per policy. |

## 4. Offline joins, analysis and version control

| Fields | Type or permitted values | Purpose |
|---|---|---|
| image_id, worker_gt_id, proposal_id, iou, policy_id | Join IDs, nullable match and IoU | Left join the entire worker inventory to a one-to-one assignment. A missing match overrides any zone exemption. |
| outcome, policy_disagreement | Runtime outcome or UNDETECTED, Boolean or null | Only the offline evaluator can assign UNDETECTED. Disagreement is defined when both requirements are definite and the worker matched. |
| fc_error, uc_error, alert_hit, referral | Booleans on each qualifying violation, null outside that set | Use the event definitions in section 6. Check FC ≤ UC and UC + alert_hit + referral = 1 per violation. |
| lock_utc, manifest_hash, threshold_record_hash, custodian_id, release_utc | UTC, digests and code | Preserve one test release after the complete method lock. Never publish individual identifiers. |
| change_id, prior_version, new_version, change_utc, actor_code, reason, viewed_data, affected_claims, resolution | Versioned text fields | Append-only amendments and deviations. Mark whether a fresh test is required. |

## 5. Required checks before use

1. Verify exactly one site and no shared source component, image digest, scene or recurring worker across partitions. Real linkage requires human and documentary checks.
2. Check all frame and worker IDs against immutable inventories. Recompute ranks using the v1.0 seed. Never redraw an index subject after grading.
3. Match one-to-one before selecting index rows. Represent each positive as an ordered group and matched signal pair, including a missing signal for a missed worker. Utility input contains every proposal in that frame.
4. Apply the quality, score-fit, sampling and provenance checks in the protocol before computing numerical decisions. Merge supervised records only inside the restricted offline evaluator.
5. Reconcile all denominators, paired IDs and unknown outcomes. Withhold AC on incomplete, enriched or otherwise nonrepresentative samples.
