# SRAC-PPE | Provenance audit, 29 December 2026

**Stage 01 remains PARTIAL.** The historical RF-DETR v2 export fails exact train–test separation. All historical records, later derivatives, earlier exploratory probes and connected scenes stay outside F, C and T under the [one-site registration](../../stage03/v1.0/PROTOCOL.md). Overlap with a new site cannot be assessed until a permissioned inventory exists. No detector ran in this audit.

## 1. Detector and dataset identity

On 29 December the Roboflow project, health, version, training and model records were read for the public [ALTAYYAR project](https://universe.roboflow.com/softyyemen/altayyar-0oflt-lafos-qqauz). The [metadata snapshot](provenance.json) contains the original class names, source counts, version settings and report identifiers.

| Record | Training | Validation | Test | Total | Meaning |
|---|---:|---:|---:|---:|---|
| Project inventory | 1,625 | 468 | 234 | 2,327 | Source image records, 16,520 annotations |
| Generated version 2 | 4,875 | 468 | 234 | 5,577 | Exported image records |
| RF v2 COCO annotations | 62,353 | 3,492 | 1,131 | 66,976 | Object annotations after generation |

Version 2 records auto-orientation, stretching to 640 × 640, three training variants and Mosaic. Only training expands. Group independence cannot be inferred from the generated record count. The training record was created on 11 September 2025 and identifies a finished RF-DETR Small fine-tuning job. The hosted ID is `altayyar-0oflt-lafos-qqauz/2`. The 17 used category names agree across the project and all three RF export splits. The COCO declaration also contains the unused name `objects`. None of the annotations use it.

The design consumes **Persons**, **Hard Hat** and **No Hard Hat** by exact name. The name list is sorted for auditing. Its positions must never be used as class IDs. The harmonized nine-class archive, including its 14 historical no-helmet tags, has a different ontology. The historical RF v2 test split contains 22 No Hard Hat tags. Neither count measures adjudicated violations. The hosted numeric map, exact training-time bytes, model weights digest and new-run prediction evidence remain unverified. The registration fixes confidence 0.25 and overlap 0.50. Archive the actual request, normalization, orientation, output and class-map digest on the authorized inference route before its use.

### Why two historical metric summaries differ

The training summary and hosted model card expose different mAP50, precision and recall triplets. All three values in each record, rounded to one decimal percentage point, match the archived validation and test panels respectively. The validation panel shows the Industry Standard switch off. The test panel shows it on. This is corroborating context. Neither field set establishes identical scoring protocols or thresholds. No historical performance value enters the SRAC-PPE findings or threshold selection.

## 2. Evidence and limits

The ZIP sizes, SHA-256 digests, CRC checks and report digests were rechecked for three archived GitHub Actions runs. Each report identifies the same 329,523,979-byte RF v2 COCO export by SHA-256. The three records describe one historical export. This audit reconciles reports and candidate lists. It does not rehash raw images or establish that the export exactly reproduces the original training inputs.

| Run | Evidence | Check |
|---|---|---|
| [47711266087](https://github.com/EZZALDEEN049/Y-PPE-Detection-RFDETR/actions/runs/47711266087) | Artifact 16013471046 | COCO names, counts, within-export split overlaps |
| [47712237430](https://github.com/EZZALDEEN049/Y-PPE-Detection-RFDETR/actions/runs/47712237430) | Artifact 16013902127 | Byte and RGB match on the same pair, dHash candidate counts |
| [47712713544](https://github.com/EZZALDEEN049/Y-PPE-Detection-RFDETR/actions/runs/47712713544) | Artifact 16014385562 | Comparison against later RF v3 reference data |

| Split pair | Shared byte-hash groups | Shared RGB-hash groups | Near-match candidates |
|---|---:|---:|---:|
| Train and validation | 0 | 0 | 45 |
| Train and test | 1 | 1 | 24 |
| Validation and test | 0 | 0 | 6 |

The two exact columns identify the **same single record pair**. The 75 dHash candidates at distance at most eight require scene review. They do not establish 75 additional duplicates. The absence of an exact match cannot establish independence of workers, sessions or scenes. The records support exclusion of the historical split from independent validation. They do not quantify performance inflation or establish contamination of a future study.

The later RF v3 reference matches historical v2 multiplicities of 1,625 training, 468 validation and 234 test records by both byte and RGB hashes. Training has 1,623 distinct common hashes. Four training rows have multiple candidate reference rows. Another 3,250 generated training records lack exact reference matches. Matching multiplicity cannot assign Mosaic parents. The [earlier source review](../../../y-ppe-q1/E1_V2_1_SOURCE_BRIDGE_REVIEW_2026-12-07.json) and [later derivative review](../../../y-ppe-q1/E1_L1_INDEPENDENT_REVIEW_PACKET_AND_E2_GATE_2026-12-07.md) concern separate reconstruction work. No derivative is admitted to this study.

## 3. Executable checks

From this folder, use Python 3.12 and the [registered dependencies](../../stage03/v1.0/requirements.txt). The first two commands require no restricted data. For the last two, set REPORTS to the private folder containing the three original ZIPs named by artifact ID, such as 16013471046.zip. Retain them under authorized access because hosted artifacts can expire.

```sh
sha256sum -c SHA256SUMS
python3 -m unittest -v
python3 verify_provenance.py "$REPORTS" > reproduced.json
cmp result.json reproduced.json
```

[Report verifier](verify_provenance.py) binds the input ZIPs and reports to their digests and rejects inconsistencies. A successful reproduction of [the aggregate output](result.json) means the audit reproduced a **failed** historical disjointness check. No raw report files, candidate names, image IDs, private links or credentials belong in this public folder.

[Decision module](policy_bridge.py) implements the registered B0–B6 actions on normalized, pre-audited person proposals. The two interfaces are intentionally separate.

- `runtime(frame, method, t)` accepts only the fields shown by the synthetic fixture in [test_bridge.py](test_bridge.py). It checks the expected configuration, 17-name set and response status. It rejects extra fields. A successful empty response has zero proposals. The policy adapter expects authenticated policy intervals in UTC, inclusive start and exclusive end. A documented open end is OPEN. Missing, expired, conflicting or unknown policy evidence triggers REVIEW. A missing cutoff disables CLEAR for B4–B6. B3 needs a matched cutoff.
- `diagnostic(outputs, references)` joins a single rule's frozen outputs to one preselected index worker per group with a precomputed full-inventory match. A missing match always yields UNDETECTED. It preserves known required, exempt and indeterminate strata, checks FC and UC accounting, counts reviews on **all** proposals and can only return diagnostic summaries. Policy disagreement here is limited to known final states. A full analyst must preserve the separate mandate for unresolved wearing cases. Use the registered quota and utility samples for formal analysis.

The [18 automated tests](test_bridge.py) include tampering, wrong classes, GT leakage, incorrect exemptions, missed people, budget denominators, unknown states, fixed-size synthetic C and T and the infeasible case. All passed on Python 3.12.16, NumPy 2.3.5 and SciPy 1.17.0. All 23 tests in the unchanged registered directory also passed. These checks exercise software only. The original ZIP remains unchanged. This integration does not authenticate policies, run RF-DETR, verify scene links, implement pixel geometry, fit scores, establish independent truth, enforce blinding or release a test. Full migration, provenance and field validation remain open.

## 4. Prior work

See [title and DOI checks](titles_and_dois.csv) and the [source review](sources.md). Preserve the dated [publication register](../../AUTHOR_PUBLICATION_REGISTER_2026-12-28.csv) and [overlap matrix](../../AUTHOR_OVERLAP_MATRIX_2026-12-28.md). Any paper claiming the detector, historical dataset, cross-domain design or selective verification as a new SRAC-PPE contribution requires correction.
