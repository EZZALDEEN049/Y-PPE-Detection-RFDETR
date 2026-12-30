# E1/E2 evidence archive register — 30 December 2026

## Archive destination

A private, owner-only Google Drive folder was created under the project Google Drive account:

- Folder: `Y-PPE_Q1_E1_E2_Evidence_Archive_2026-12-30`
- Access state verified: not shared; owner-only permission metadata.
- The folder contains fourteen downloaded GitHub Actions artifact ZIPs.
- The folder URL is retained in the project handoff, not embedded here, to avoid publishing a private Drive reference in this public repository.

## Files archived and verified

All fourteen ZIPs were downloaded from their original GitHub Actions artifact IDs, CRC-tested locally, uploaded to the private Drive folder, and checked using Drive metadata. The SHA-256 reported by Drive matches the locally computed SHA-256 of the downloaded source ZIP for every file.

| Archive file | GitHub artifact ID | Source workflow run | Bytes | SHA-256 | ZIP CRC |
|---|---:|---:|---:|---|---|
| E1_V44_A_2026-12-07.zip | 16021026235 | 47729039417 | 274,197 | `f129683a52c802531a447f44e843c2fa50186999bc1a67ae04d47fdbbd58014a` | PASS |
| E1_V44_B_2026-12-07.zip | 16020696915 | 47729039417 | 274,197 | `9546640a507f43d9bc2d57c2c458ba6ad7b9cf0c2955c83cbab7f68b1c7c86a3` | PASS |
| E1_V43_A_2026-12-06.zip | 16016611027 | 47718754124 | 275,099 | `143a4064f7bc9ee2a3286106cd4f76d2d6dcfae8ec7a51a3e0bb39b57b2fdc8b` | PASS |
| E1_V43_B_2026-12-06.zip | 16016513039 | 47718754124 | 275,099 | `8fbd87662d594d7f41211a376eb95f996f5064c7689ff743198ec87ea2d67598` | PASS |
| E2_CPU_Preflight_2026-12-07.zip | 16022381229 | 47731998220 | 1,356 | `75cd51c12b45d15fb60b6a50141f2a9ff765c9dcbd2d9e6692d09e537e87de62` | PASS |
| E2_COCO_AP_Synthetic_Tests_2026-12-29.zip | 18190968598 | 52633947357 | 604 | `efda09753cdf16d0e3f852c4efe141a407274b84c9c63b624944dd865b346cf0` | PASS |
| E2_Real_V44_Preflight_2026-12-30.zip | 18196322167 | 52644267325 | 276,221 | `8fa872421c11b9b0e12262e069445580861e0823cc205cdf9f14acbeb5a37ec0` | PASS |
| E2_Native_Adapter_Preflight_PyTorch214_2026-12-30.zip | 18199825102 | 52649767755 | 276,769 | `d5d0698f016bedc6502739defe7732c9e181682da3f3433cc29dae951d39357e` | PASS |
| E2_Native_Adapter_Preflight_PyTorch214_Run2_2026-12-30.zip | 18199362198 | 52649791765 | 276,813 | `af9c9824b075732924a7f34054f5496ba0dcd5d4571ee63e8b5345e556e90b5a` | PASS |
| E2_Native_Head_Preflight_2026-12-30.zip | 18198902839 | 52651540427 | 276,657 | `653ecf10f4df15ce6f7c19c75e8267ab4f8424e12941176cadf2c5bf07efbacb` | PASS |
| E2_CPU_Contract_Update_2026-12-30.zip | 18198878420 | 52651883569 | 1,443 | `5f2fc973df6852e13763a7bcd1ffe6ecba4a0d0c9755fe21f9715f686d7a220a` | PASS |
| E2_Real_V44_Metric_Contract_2026-12-30.zip | 18199514722 | 52652696857 | 277,595 | `22be2f19cd68c960d6e45f39e4b2eb52a257d8bdfa7e17ab5034c76fdf29c37e` | PASS |
| E2_Real_V44_Metric_Contract_Run2_2026-12-30.zip | 18200356145 | 52652740093 | 277,595 | `2509a4fa659f009e3ef6f2249b97fc35c83533e4759dd7e70595468cafefb56a` | PASS |
| E2_Prediction_Output_Contract_2026-12-30.zip | 18201022008 | 52654956644 | 277,008 | `e02c15040551adda6979f4c6d38e207ffaceb800ccf117f7fbab6ca6890fe7c0` | PASS |

### Artifact contents

- V4.4 A/B: `membership_manifest.json`, `exclusion_ledger.json`, `report.json`, `source_reconciliation.json`.
- V4.3 A/B: `membership_manifest.json`, `report.json`, `source_reconciliation.json`.
- E2 CPU: `contracts.json`, `weights_and_runtime.json`.
- COCO AP: `coco_ap_tests.json`.
- Real V4.4 structural preflight: `real_data_preflight.json`, `self_test.json`, plus the four E1 V4.4 JSON metadata members. This report is a structural preflight only, not an E2 pass.
- Native adapter preflight (two replicas): `native_adapter_report.json`, `pip-freeze.txt`, plus the four E1 V4.4 JSON metadata members. Both replicas report `NATIVE_ADAPTERS_PASS_NOT_E2_PASS`; YOLO and RF-DETR Train/Validation loaders agree with the canonical image/annotation/class/box counts. The second replica additionally records PyTorch 2.14.1+cpu and TorchVision 0.29.1+cpu in the machine-readable report.
- Native head preflight: `native_head_report.json`, `pip-freeze.txt`, plus the four E1 V4.4 JSON metadata members. It verifies YOLO11m `Detect.nc=17` and RF-DETR Small `class_embed.out_features=18` (17 foreground + no-object), without weights or forward passes.
- Updated CPU contract: `contracts.json` (25/25 checks, including bbox-only segmentation-ignore policy) and `weights_and_runtime.json` (public initialization SHA-256/MD5 fingerprints only; no model load or GPU test).
- Actual V4.4 metric contract: `real_data_metric_contract.json`, synthetic contract reports, package freeze, plus the four E1 V4.4 JSON metadata members. It reports `REAL_DATA_METRIC_CONTRACT_PASS_NOT_E2_PASS`; all predictions are GT-derived contract fixtures, not model predictions.

The two V4.4 artifacts have different outer ZIP hashes because the archive member ordering differs. The four contained JSON evidence members were independently checked earlier and are byte-identical across replicas.

## Critical distinction: evidence metadata is not the V4.4 dataset archive

The fourteen archived ZIPs are GitHub Actions evidence artifacts. **They do not contain the raw V4.4 dataset ZIP or source images.** The V4.4 workflow uploads JSON metadata only. The real-data E2 preflight workflow also uploads metadata only; the raw V4.4 dataset archive is built in temporary runner storage, used for the audit, and not included in the artifact set.

The V4.4 builder report records dataset ZIP SHA-256:

`626afb5754576a2f7f31e606fa25d05f7f0dc788dfa9b32288fa7b4cb6993272`

That digest is a recorded build result, not an independently re-computed checksum from a retained raw archive. Therefore, raw V4.4 archival remains OPEN. Do not describe the raw V4.4 ZIP as backed up until its bytes are retained in an access-controlled location and the SHA-256 is recomputed against this value.

## Retention risk and disposition

The original GitHub artifacts were due to expire between 5 and 28 January 2027. Their private Drive backups now preserve the metadata evidence beyond GitHub's artifact-retention window. The private Drive folder was verified as not shared and owner-only.

## Next preservation action

Create a controlled, access-restricted archive of the actual V4.4 dataset ZIP. Do not upload raw images or dataset members to this public GitHub repository. Verify the archive SHA-256 against the recorded build digest, preserve the exact source export/version and reconstruction commit, and document storage access controls.