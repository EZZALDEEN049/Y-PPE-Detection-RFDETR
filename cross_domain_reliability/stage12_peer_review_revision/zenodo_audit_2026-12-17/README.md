# Numerical and software archive audit • 17 December 2026

Study: Cross-Domain Reliability of YOLO11m for Safety-Critical PPE Monitoring: A Multi-Seed Bidirectional Evaluation

Status — two privately staged payloads. No deposition, draft, DOI assignment, release, change to existing metadata or public file replacement was performed.

## Archive identity

The two version pages on Zenodo show the same record title, **Cross-Domain Reliability of YOLO11m for Safety-Critical PPE Monitoring: Numerical Evaluation Results and Benchmark Metadata**. The public v2 page links v1 and lists the [all-versions DOI](https://doi.org/10.5281/zenodo.23550611). The resource type and ZIP changed between versions. The v2 description still describes numerical data. The displayed creator differs from the author named by the article and the v1 README. Verify control, attribution and intended record type before any release. Do not silently change the creator, licence, title or description. No separate software concept was verified by the title search, the initial submission or the project sources.

| Source | Resource | File | Bytes | Verified Zenodo MD5 |
|---|---|---|---:|---|
| [v1](https://zenodo.org/records/23550612) | Dataset | PPE_ZENODO_NUMERICAL_DATA_v1.0_2026-10-22.zip | 33945 | 0e2821bd6c62de54d60919b6e5af23f4 |
| [v2](https://zenodo.org/records/23550770) | Software | PPE_ZENODO_CODE_SUPPORT_v1.0_2026-10-22.zip | 21076 | 5af17226a96f1567095deb31d7d80fcf |

Original ZIP SHA-256 digests computed on the downloaded files:

- Data — 184026c86dd817826beac7e3b97a997775023cbcf1d31aa811ec0731f2e27860
- Software — 212a0fcb5dbf65ba0e8a7e2b0f81c860ec8d504ff6c4e6993cafbcba366868f6

## Comparison

| Payload | Previous | Candidate | Decision |
|---|---|---|---|
| Numerical | 26 members | 99 members, 322018 bytes | Retain 20 unchanged, revise 5, leave one source-link index in the prior release and add 74 including the manifest. |
| Software | 15 members | 43 members, 102852 bytes | Retain 3 unchanged, replace 2, leave 10 historical-only and add 38 including the manifest. |

Read release.sha256 for both new ZIP digests. D means numerical data and S means software. Each manifest excludes itself and its checksum file. file_delta.csv compares each original member and the successor payloads, with newly generated manifests counted separately above. The omission of direct links, authoring utilities and old download wrappers changes only the staged payload. No original was removed.

## Reproducibility checks

- Source snapshot on revision/stage14 at 0ee3423b44db1e6e834ab11f7118fcd8432ba48b. Screened 29 branch trees. No GitHub release or tag was returned. Cross-checked the final/reference-v12-2026-12-17 tree at c352ee2d9615545f721405515e0b988680228983. Separate cross-resolution software and archives are outside this study.
- The original 83b20fd28e567a0022934821718f78e55d37a6c3 reference and 10e7b7e116288869647c61287d0c88056bf0a972 index were distinguished. The training blob is the same at both run-level commits and the packaged revision. Stage 6 evaluator matches f02f7f44772ac67ff820610721ec828a38de1b1a. The original ZIP referenced the broader source tree externally. New replay drivers are clearly separated from pinned research code.
- Six completed training runs of 100 epochs each, 12 primary and 12 validation-selected cells. The 13 primary and checkpoint files were byte-identical to Drive. Stage 11E2 was recovered despite the October documentation gap. Confidence limits for six mAP summaries were rechecked from the saved 2000 paired replicates. Stage 11E safety confidence endpoints were preserved. Its original 10000 individual draws and generator were unavailable. No exact replay of that random stream is claimed.
- AP_comparison.csv separates the primary and E2 validator passes. One Y-source seed differs by approximately 2.146e-6. The 12 reconstructions agree with their own E2 validator at tolerance 1e-10. Eleven of 36 safety recalls differ after filtering AP flags instead of rematching detections. The two scoring rules remain separate.
- G06 Table 10 is represented by the aggregate envelope. A distinct recovered allocation result refines three ranges. Update any account of allocation availability if reusing that finding. The 100000-draw paired resolution analysis reproduces G06 Table 11 and V08.1 S7. The exploratory 10000-draw resolution summary is excluded.
- Matched analyses regenerated from 12 archives and the frozen manifests and labels match S14, S15 and the 1000 direction-draw rows byte for byte. A complete public retraining run requires separately authorized inputs and weights. The earlier row-level exclusion workflow artifact expired. No upstream substitution was made.

The [Zenodo versioning instructions](https://help.zenodo.org/docs/deposit/manage-versions/) distinguish a new linked version from a separate record. A coordinated version containing both ZIPs is an option only after the owner resolves the creator, description and resource-type discrepancy. Two separate histories cannot be inferred from these version DOIs.


## Post-deposition verification — 17 December 2026

The two staged V12 ZIP packages were subsequently deposited in Zenodo and are visible in the uploaded five-page record PDF supplied for project verification. This supersedes the pre-deposition status statement above; it does not erase the historical audit findings or alter the original v1/v2 files.

| Resource in this record history | Published version | Version DOI | File |
|---|---:|---|---|
| Software | v3 | https://doi.org/10.5281/zenodo.25345636 | PPE_ZENODO_CODE_SUPPORT_V12_2026-12-17.zip |
| Dataset | v4 | https://doi.org/10.5281/zenodo.25349411 | PPE_ZENODO_NUMERICAL_DATA_V12_2026-12-17.zip |

The record page shows one shared all-versions Concept DOI: https://doi.org/10.5281/zenodo.23550611. The v1–v4 sequence is a single Zenodo version history, not two independent record histories. Resource type varies by version (v3 Software; v4 Dataset). Do not describe these as separate Zenodo records or as separate Concept DOIs.

The supplied PDF confirms:
- v4 is published on 17 December 2026 and is classified as Dataset;
- the numerical V12 ZIP is the file attached to v4;
- the displayed creator is Al-Tayar, Ezzaldeen;
- the displayed licence is Creative Commons Attribution 4.0 International;
- the citation displayed by Zenodo is: Al-Tayar, E. (2026). *Cross-Domain Reliability of YOLO11m for Safety-Critical PPE Monitoring: Numerical Evaluation Results and Benchmark Metadata* [Dataset]. Zenodo. https://doi.org/10.5281/zenodo.25349411

The previously recorded ZIP SHA-256 values remain the intended package digests, but the PDF's visible MD5 is not a substitute for independently downloading the public Zenodo files and recomputing SHA-256. The PDF verifies publication metadata and file names, not the binary contents' SHA-256 after publication.

## Manuscript citation mapping

Use the version-specific DOI in the corresponding manuscript statement:
- Data Availability: https://doi.org/10.5281/zenodo.25349411
- Code Availability: https://doi.org/10.5281/zenodo.25345636
- Cite the all-versions DOI https://doi.org/10.5281/zenodo.23550611 only when a citation intended to resolve to the latest version of the whole Zenodo version history is appropriate.

The DOI mapping is recorded for insertion into the official V12 manuscript and reviewer-response package. The manuscript DOCX/PDF and response DOCX/PDF have not been edited in this commit. Their existing candidate checksums must not be treated as current after any later DOI insertion; regenerate and verify them after editing.

## Current Zenodo disposition

Published and evidenced: Software v3 and Dataset v4 in the same Zenodo version history. No additional Zenodo upload, new version, or metadata edit is authorized or needed for recording these DOI values. Preserve v1–v4 and their historical metadata.
