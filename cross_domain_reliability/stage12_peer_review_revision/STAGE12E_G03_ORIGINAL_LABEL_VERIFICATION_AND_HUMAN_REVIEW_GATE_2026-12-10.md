# G03 — original label verification and qualified human review gate
Date: 2026-12-10. Executed source-label verification of previously screened images; no new image screening, training, inference, label/split changes or manuscript editing.

## Recovery and provenance
Revision branch identical to previous Batch13 checkpoint 0d4045e79e59f37250c91c7a48b9e07621963e60. Retrieved candidate text files from historical test directories: 20 materialized files were path references, not YOLO rows, and failed frozen-label SHA256 checks; four further requested files did not materialize before the connector limit. Excluded these references completely. Located all three original Stage5_Frozen_h9_v2_Data_Bundle.zip parts in the university Drive root. Initial raw request exceeded message size limits; subsequently recovered ordered 94371840 / 94371840 / 74033378 byte parts and concatenated exactly. Archive: 262777058 bytes; SHA256 dd8ce20f2650848133ce4323b00139684b0d4ac8b7db618e8df469244221cee9 matches prior verified frozen bundle; ZIP CRC passed; 6193 archive members. Both YAMLs specify nine identical class IDs: person, helmet, gloves, vest, boots, goggles, no_helmet, no_gloves, no_boots. The original bytes were not modified.

## Executed verification
Read all six Batch8–13 individual observation CSVs and original 486-member key; 72 distinct IDs with matching dataset/split/filename. For each exact frozen image and label pair, read source bytes and compare SHA256 to the recorded full-manifest inventory. Parse every YOLO row, verify finite values, integer class IDs 0–8, normalized coordinates and positive widths/heights with 1e-6 boundary tolerance. Calculate same-class box IoU for all unordered pairs. This is a new targeted text-level check for the previously deferred label verification, not a repetition of the earlier visual screens or full frozen structural audit.

| Metric | Result |
|---|---:|
| Distinct previously screened images with exact original image and label SHA256 matches | 72/72 |
| Original label rows | 393 |
| Invalid rows | 0 |
| Exact duplicate numeric rows | 0 |
| Images with >=1 same-class IoU >=0.50 pair | 4 |
| Same-class IoU >=0.50 pairs | 9 |
| Images with >=1 same-class IoU >=0.75 pair | 3 |
| Same-class IoU >=0.75 pairs | 5 |
| Previously flagged possible negative-state omission images in these six batches | 9 |
| Image-class candidate omission records | 11 |
| Candidate class absent throughout original label file | 11/11 |
| Candidate class present anywhere in original label file | 0/11 |

The 11/11 result verifies textual absence of the indicated classes; it is not 11 adjudicated missing object instances, nor an estimate of annotation error prevalence. Whether labels were warranted depends on visibility, target region, context and original annotation policy. Candidate head-state mismatch in Batch8 corresponds to an actual class-6 no_helmet row; state correctness remains unresolved. The visually flagged Batch9 two-person-box case has two actual non-identical person rows with IoU 0.869821. The Batch12 overlapping-box case contains 13 rows and six same-class overlapping pairs (vest 0.807880, gloves 0.805884 and 0.734548, boots 0.605769 and 0.627133, helmet 0.822504), not exact duplicate rows. These pairs can be described as high-overlap annotations; no automatic duplicate deletion or semantic judgment. The full 72-image verification includes 21 flagged image-class records of omission/state mismatch/ambiguity. No re-rating or change to existing exploratory counts.

## Qualified human review
Reconciled all 13 exploratory archives: 180 target observations and 138 unconditioned screens, 313 unique screened IDs. Prepared a new purposive priority subset of 99 unique already-screened images from earlier uncertain/possible-localization targets, candidate omissions, other visibility/state ambiguity and newly verified high-overlap flags. This subset is a focused handoff, not an independent human review already performed, not the original full 486-image audit, and not a statistically representative sample. Deterministically relabeled as neutral review IDs; raw/overlay galleries supplied with blank A/B forms, 297 image-category rows per reviewer. The source key and AI-flag rationale are in the separate restricted audit archive, not the reviewer packet. Instructions require raw first then overlay, qualified reviewer identity/date, independent ratings, no model outcomes, no inferred safety certification or occupational rules, explicit unknowns. Domain cues can still be visible in images. No actual returned human ratings: zero. A single qualified reviewer is a disclosed protocol deviation, not independent inter-rater agreement. Two independent qualified reviewers needed to claim two-rater validation. Source/video/site authentication is separate and remains unresolved; the targeted semantic packet does not resolve it.

## Preservation and current decision
Two archives uploaded to restricted university Drive Stage12_Annotation_Audit. Remote metadata returned expected parent, size, matching SHA256 and shared=false/owner-only permissions.
- G03_PRIVATE_original_label_verification_2026-12-10.zip, 33234 bytes, 79 members, SHA256 02531d6d062ed3f4f28fc0eec810fb484bf4b7f9b11c831e1c884d25bd10444d; contains source-label bytes, verification/flag/overlap records, separate priority key, script, summary, README.
- G03_PRIVATE_priority_human_review_packet_2026-12-10.zip, 40069627 bytes, 203 members, SHA256 7f8e6dfda3bfa5e3b6e71136476ee374f80a53072a04cca594a15bd5fdfd0770; contains raw and overlay galleries, blank forms and instructions. Both locally CRC-checked. No private filenames/individual IDs/pixels/labels committed publicly.

Original-label verification for Batch8–13: PASS within scope; qualified human review: PREPARED, NOT PERFORMED. G03 remains OPEN, R1.2/R2.3 partial, R1.4/R2.6 diagnostic support only. Existing 313/486 distinct image coverage (64.40%) and 173 unused IDs unchanged; 28 unused unconditioned members and 145 positive-only. Next Batch14, read actual original label rows as part of each future screen if accessible, retain hash-verified original archive and prior results. Qualified human judgments and source provenance remain active tasks; no training, no primary cohort modifications or manuscript edit.