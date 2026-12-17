# Stage 14 V12 recovery and S14/S15 independent reproduction report
**Date:** 17 December 2026 (UTC+3)  
**Manuscript:** RINENG-D-26-23702  
**Branch:** `revision/stage14`  
**Disposition:** Original prediction archives and frozen dataset bundle recovered; S14/S15 independently reproduced; V12 working candidates assembled and preserved. This is not final author approval or an unconditional submission release.

## 1. Recovery outcome

### 1.1 Stage 11E2 prediction archives

Recovered the original Drive folder `MyDrive/Stage11E2_MAP_Bootstrap` (folder ID `1wMcNirD8QFgEx3S7J2i0EerD6VjNuLdF`) and its prediction-archive subfolder (ID `1BB5IicP7qUepvcQABp391ZkOLCq4VylG`). All twelve original NPZ files were downloaded and SHA-256 checked against the twelve fingerprints hard-coded in the committed `analyses_v12/size_matching.py`. Every hash matched.

| NPZ archive | Drive file ID | SHA-256 |
|---|---|---|
| C_YOLO_s17__TEST_C.npz | `1OvZ-HQ0PADyUi4sM8e2_FWwJZTDZcq_a` | `e05878784cab04ed865be2849808aa9f2bb1c26e486885f658514147af833bdf` |
| C_YOLO_s17__TEST_Y.npz | `1UrvSjDmnCyDrZOcgv2I82odRXniLNvvI` | `7cb3fbe611b0ab9940a5748404d709b4a09dfe098e53159de42ea17d92c4f5d3` |
| C_YOLO_s2026__TEST_C.npz | `1Us3c_PtHLmkb2MR9VioUu4qqLe3EK5bF` | `2fc9b0eb9b1d80b2f9f8c49d960b45f472cfba588bbbf6279cf4974b527c6b42` |
| C_YOLO_s2026__TEST_Y.npz | `1HqniAHE1bTNGbYC2-esuohRdcD2CpMU9` | `807f821290f8a5b51c65c671c59e3a29c856c7eaf7717c026350fca0acaf9a32` |
| C_YOLO_s42__TEST_C.npz | `1nmdlCN2KwArOPq7giPH13srdIboRhMQo` | `881ee767d5400f461e6b78904d126351e02c9b34298f74c90e6a3613dad54e5c` |
| C_YOLO_s42__TEST_Y.npz | `1CR3PYQDYmP4rbTNqKLJvXF7_g-YQSgfK` | `079011d061f2536b557ee5b3e728bbeee6c64732f3af99afa96b161ea960ce86` |
| Y_YOLO_s17__TEST_C.npz | `15ZcO1LXK9Wlut3xvp_F3Ssvx2zcg9uVy` | `5d9c9d3a037551be1bc9ab818690e43ce97a738e76d258e3f5f1fefd23fc3691` |
| Y_YOLO_s17__TEST_Y.npz | `1GC2OlMdRAQ_tiW4iDTjf0ZGLRc2cAKAd` | `a9744244508f8ed9cf745dbc25b52544e7786188e70776062a35c510ae780c18` |
| Y_YOLO_s2026__TEST_C.npz | `1PMfsGiIRNcxaKnwkBxgIpIJgr5LVi5F9` | `dcf8bbf58fe6b9ea9ee94560a10ad00594e87a26ef99e2f07137f0f35ff16219` |
| Y_YOLO_s2026__TEST_Y.npz | `1g1QYlvJNx2q6dprBXe7YGa-p1jN5r5PQ` | `82c80bbfb974281983d6d12e85fd80bc7420af4fdf090612c177ce60862eefeb` |
| Y_YOLO_s42__TEST_C.npz | `17T7YjDN6P79zekdfXOBBnuWaCVu8Si2F` | `b594c7417635b2d8d3913ccd8d1dfff2cde1ecc7e8c1508f3d569967a0490099` |
| Y_YOLO_s42__TEST_Y.npz | `16jI3DQgumJvhagEO2ZiRW3JJ3GtQLwBg` | `aec2cb9b5d3073ccc1ad2f2376d5cdae7f1e55ee42100dbb3a01bd3dcdacaac9` |

### 1.2 Original Stage 11E2 bootstrap outputs

Recovered and inspected:
- `stage11e2_archive_validation.csv` — Drive ID `142OUgQey7-j6DoEk2LOH73RriQGqAbPE`, 12 rows; all stored validator/archive deltas equal zero.
- `stage11e2_map_bootstrap_summary.csv` — Drive ID `1KIaSX5jLjk014HLi8BFnQhNA8Z1K8S3C`, six summary rows.
- `stage11e2_map_bootstrap_replicates.csv` — Drive ID `10v0hky1K4tzzlh7c8Nk2BVv7beyp-dit`, exactly 2,000 replicates.
- `stage11e2_status.json` — Drive ID `1pSgPbcymeV8iFIlgkY_c3yhfh2E3_DHw`; records completion, 2,000 replicates, seed 20261009, no training, and 12 archived evaluation cells.

The stored 2.5th and 97.5th percentile limits in the summary CSV were recomputed from the 2,000 replicate rows and matched. The point estimates are the original fixed-cohort estimates, not the bootstrap-replicate means.

### 1.3 Frozen h9-v2 dataset archive

Recovered the three original bundle parts:
- Part 00: Drive ID `1Y6iA92QJpVBF_0lE28JxkHER5amuVsul`, 94,371,840 bytes.
- Part 01: Drive ID `1oQLxBNqh_RNbpRtwDKmBrqhfAiD3xKBi`, 94,371,840 bytes.
- Part 02: Drive ID `1GWMsuB33nPvjjpXgls3zAjjZxV0uXjEb`, 74,033,378 bytes.

Reassembled archive size: 262,777,058 bytes. SHA-256:
`dd8ce20f2650848133ce4323b00139684b0d4ac8b7db618e8df469244221cee9`
This matches the previously recorded historical archive fingerprint. The prior 6,193-entry CRC and frozen-dataset integrity closure is retained; it was not repeated as a separate audit task.

## 2. Independent reproduction of S14/S15

Ran the committed `analyses_v12/size_matching.py` procedure using:
- the recovered twelve NPZ archives;
- the recovered Stage 11E2 validation CSV;
- the reconstructed frozen h9-v2 bundle, including both manifest.jsonl files and test-label files.

**Reproduction gates passed:**
1. All twelve NPZ hashes matched the committed script fingerprints.
2. Both dataset manifest hashes matched the committed script fingerprints.
3. Every test-label file hash matched the corresponding manifest record.
4. Both test cohorts matched the required 186 Y-PPE and 138 Construction-PPE images.
5. All twelve original validator macro AP50:95 values were reconstructed within absolute tolerance 1e-10.
6. The 500 paired selection draws were regenerated using NumPy seed 20261217.
7. Tables S14 and S15 and `Matched_draws.csv` were regenerated.

### 2.1 Reproduced mean results

| Metric | Y-PPE-trained | Construction-PPE-trained |
|---|---:|---:|
| Full-cohort gap | 0.16997 | 0.16968 |
| Presence-matched gap | 0.17676 | 0.16337 |
| Presence-plus-size-matched gap | 0.12900 | 0.15330 |
| Paired change (size-matched minus presence-only) | -0.04776 | -0.01007 |
| Empirical 5th–95th percentile | -0.07397 to -0.02046 | -0.02417 to 0.00415 |

Table S14 support was reproduced exactly. The no_boots size-matched positive support is four images (two small, two medium, zero large). Empirical percentiles are not confidence intervals. The analysis is post hoc and cannot isolate object size from context, crowding, visibility, or annotation quality; it does not identify a causal training-policy or scale effect.

### 2.2 Reproduced output fingerprints

| Output | SHA-256 |
|---|---|
| Table_S14.csv | `46d24b84714dfc0d348732934162f7fa76c9a814011e398bd2a2694d953aef84` |
| Table_S15.csv | `5945ce73130abe90566e51392e3d3a9bd450ea396028330d14176f2460260d2d` |
| Matched_draws.csv | `bd4ddb8b377cc26d2ef6817da4c876754d842970fc5bb120fcc8680100486803` |

The aggregate Table S14/S15 values reproduce the committed CSV values. The regenerated 500-draw raw output is preserved separately.

## 3. V12 candidate artifacts assembled

Working candidate source used: the Drive file `RINENG-D-26-23702_G06_Manuscript_R2.2_Integrated_Candidate_2026-12-16.docx`, not the missing private V11 ZIP. The 16 Dec R2.2 candidate was selected because it is the latest accessible editable G06 source; its lineage is explicitly retained below and it is not represented as the recovered V11 archive.

Created and uploaded to Drive folder:
`RINENG-D-26-23702_V12_Candidate_2026-12-17`
Folder ID: `19DRqLfrzxAT4OYM4OzajM6PcQ_VAwAqR`

- G06 manuscript V12 candidate DOCX: [Drive file](https://docs.google.com/document/d/16BV8EiY6bTIYFjbO4TfO3XXgdzyTDSLp/edit)
- Supplementary Methods V08 candidate DOCX: [Drive file](https://docs.google.com/document/d/1bjoFrvMQeDWO9rPYraMauctm-afsYZuL/edit)
- G07 response V08 candidate DOCX: [Drive file](https://docs.google.com/document/d/1SyaJ3edqdpFCBABrzIQWh_Y1E0IIuak4/edit)
- Table S14 reproduced CSV: [Drive file](https://drive.google.com/file/d/1clTt4B_tMBYzrb3YY1X-LeLrpecYtZvd/view)
- Table S15 reproduced CSV: [Drive file](https://drive.google.com/file/d/13GJlXPkd0y6eDsSEVzy1s4zunJu2HyWQ/view)
- Matched draws CSV: [Drive file](https://drive.google.com/file/d/1rhhcpi-vF_6HwsgByL8gfcGqlK_VXzvr/view)

### 3.1 Manuscript integration

- Added subsection §3.6.1 describing the post hoc presence and presence-plus-size matching.
- Added the reproduced mean gaps and empirical paired percentile ranges.
- Added the no_boots matched-support caveat and explicit non-causal interpretation.
- Updated Discussion and Limitations to state that matching can change image context, crowding, visibility, and annotation composition.
- Preserved the YOLO11m-only scope and all uncompleted experiment limitations.

### 3.2 Supplementary integration

- Preserved S1–S13.
- Added S14 methods, support definitions, and Table S14.
- Added S15 results and Table S15.
- Clarified that the empirical 5th–95th percentile ranges are not confidence intervals and that no causal size effect is identified.

### 3.3 Reviewer response integration

Updated R1.4, R2.4, and R2.5 to report the reproduced image-selection sensitivity while retaining partial status where causal intervention or independent sample support remains absent. Updated all 13 comment page/line references against the rendered V12 candidate PDF.

## 4. Rendered candidate QA

- G06 V12 candidate PDF: 32 pages; continuous line-number sequence 1–863.
- Supplementary Methods V08 candidate PDF: 15 pages.
- G07 Response V08 candidate PDF: 12 pages.
- All 13 G07 response anchors were recalculated to the V12 candidate's page/line numbering; the response header no longer points to the older v07 PDF.
- Main manuscript, supplement and response remain separately versioned candidate artifacts. This is not final author approval or a claim of journal-upload readiness.

## 5. V11 archive status

The exact private archive `RINENG_Revision_v11.zip` with expected SHA-256
`deab29a1fa17805ae45b76b45f053739109bfae0b94e181ba2701fa94022c96d`
was not located in the two connected Drive accounts, Gmail, the audited GitHub tree, or the 442 retained GitHub Actions artifacts. The V11-specific 60-range anchor closure remains historical evidence for V11 only. The V12 candidate source lineage is therefore the accessible 16 Dec R2.2 integrated candidate, not a verified extraction of the V11 private ZIP.

## 6. Remaining non-scientific release gates

- Confirm exact V12 artifact set and author approval.
- Verify current Results in Engineering Guide for Authors and live Editorial Manager revision file designations.
- Documentary ethics determination and separate image-source redistribution authorization remain unproven in available records; do not infer them from the platform CC BY label or carried-forward manuscript wording.
- Preserve the explicit partial/unfulfilled statuses for R1.4, R2.2, R2.4, R2.5, R2.6, and R2.8.
- Create an immutable final release only after the remaining documentary/editorial gates and author approval.

**Final disposition:** S14/S15 independent reproduction is CLOSED. Frozen archive integrity closure is retained. V12 manuscript/supplement/response candidates are assembled and line-anchored. The private V11 ZIP and documentary ethics/image-rights clearance remain unresolved; do not mark the overall submission package final or approved.

## 7. Final candidate artifact hashes

The final rendered candidate package (after the response revision-control note was updated to record the completed 13-anchor recheck) is fingerprinted in [STAGE14_V12_CANDIDATE_SHA256SUMS_2026-12-17.txt](STAGE14_V12_CANDIDATE_SHA256SUMS_2026-12-17.txt). The G07 response PDF in that manifest is the final rendered 12-page response candidate; the G06 manuscript PDF is 32 pages with 863 sequential line numbers, and Supplementary Methods V08 is 15 pages.

## 8. Superseding closeout update — semantic crosswalk and clean candidate hashes (17 December 2026)
Following the recovery and assembly recorded above, the V12 clean manuscript, V08.1 response, and V08.1 clean Supplementary Methods were read back from the connected Drive account and checked directly.

### 8.1 Response-to-manuscript semantic crosswalk
- All 13 formal reviewer identifiers (R1.1–R1.5 and R2.1–R2.8) are present in V08.1.
- Each response item has a stated disposition, changes-in-manuscript description, and final page/line destination.
- All cited manuscript sections, supplementary sections, main-text tables, and S14/S15 supplementary tables are present in the corresponding V12/V08.1 source files.
- The response dispositions remain scientifically bounded: R1.4, R2.2, R2.4, R2.5, R2.6, and R2.8 remain partial or experimentally unfulfilled; no diagnostic analysis is represented as a completed controlled experiment.
- No material response-to-manuscript contradiction was identified in the completed crosswalk. See `STAGE14_V12_V08_1_SEMANTIC_RESPONSE_CROSSWALK_2026-12-17.md`.

### 8.2 Clean candidate SHA-256 verification
Google Drive metadata was queried for the six clean manuscript/response/supplement files, all six figure PNG/PDF source pairs, and the three reproduced S14/S15 outputs. The returned SHA-256 values are recorded in `STAGE14_V12_CLEAN_CANDIDATE_SHA256SUMS_2026-12-17.txt` (21 files). This replaces the earlier pre-clean candidate manifest for the clean derivatives listed in the new manifest. The values are provider-returned file-content checksums; they are not inferred from filenames or file sizes.

### 8.3 Figure QA distinction
The six embedded V12 images were previously matched to the six PNG sources by image similarity (SSIM 0.9971–0.9992). Current hashes are now recorded for both PNG and PDF counterparts. This does not establish visual pixel-equivalence between the separately stored PDF and PNG figure files; that specific check remains open.

### 8.4 Journal and submission gate
The official Results in Engineering journal homepage and its Editorial Manager portal were located. The journal-specific Guide for Authors content and the account-specific revision file inventory were not retrievable in this read-only check. Current Elsevier general guidance confirms that revision uploads must be classified using journal-configured item types, prior files should be reviewed/replaced as appropriate, required files and descriptions checked, and the compiled PDF reviewed before submission. These generic instructions do not establish the exact item types or mandatory forms for this specific revision. No Editorial Manager upload or compiled-PDF approval has been performed.

### 8.5 Author scope and final status
The author-approved scope record `STAGE14_AUTHOR_SCOPE_DECISION_ETHICS_2026-12-17.md` controls this revision: do not reopen the previously handled SFD/project-coordination matter; carry forward the original ethics/image-governance declaration unchanged; do not initiate new SFD contact or ethics follow-up; and do not invent approval or permission claims.

**Updated status:** scientific content and 13-comment response crosswalk PASS within the declared evidence scope; S14/S15 reproduction CLOSED; 50-range numeric anchor audit PASS; clean candidate checksums recorded for 21 files; PDF/PNG visual equivalence OPEN; journal-specific/Editorial Manager file inventory OPEN; exact-package author approval OPEN; final immutable release NOT CREATED. The package remains a candidate, not a submission-approved release.