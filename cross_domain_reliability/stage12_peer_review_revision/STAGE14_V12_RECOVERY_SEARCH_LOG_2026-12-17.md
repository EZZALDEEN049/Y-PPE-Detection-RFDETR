# Stage 14 V12 — Recovery search log
**Date:** 17 December 2026 (UTC+3)  
**Branch:** `revision/stage14`  
**Scope:** Locate the private V11 archive and original Stage 11E2 outputs before preparing a new V12 package. Read-only search; no original scientific artifacts modified.

## Recovery targets

1. Private author archive `RINENG_Revision_v11.zip`, expected SHA-256:
   `deab29a1fa17805ae45b76b45f053739109bfae0b94e181ba2701fa94022c96d`.
2. Twelve original Stage 11E2 NPZ prediction archives.
3. `stage11e2_archive_validation.csv`.
4. `stage11e2_map_bootstrap_summary.csv` and `stage11e2_map_bootstrap_replicates.csv`.
5. For S14/S15: `Matched_draws.csv` or equivalent raw 500-draw paired selection output.

## Search performed

### GitHub repository and Actions artifacts
- Inspected `revision/stage14` branch tree and historical V11 hash record.
- Confirmed the repository stores only the Stage 11E2 protocol, runner and notebook, not the twelve NPZ files or original validation/replicate outputs.
- Enumerated all 442 currently retained Actions artifacts (five pages). None is named as the V11 manuscript archive, Stage 11E2 prediction archive, validation CSV, bootstrap replicate output, or matched-draw output.
- The available Stage 11E2 notebook specifies that outputs were originally written to Google Drive `MyDrive/Stage11E2_MAP_Bootstrap`; it also specifies the original Stage 5 frozen bundle parts and expected bundle hash.
- Current Actions artifacts include later Stage 12 and unrelated SEER-PPE artifacts; they are not substitutes for the Stage 11E2 NPZ archives.

### Google Drive
- Searched both connected Drive accounts by exact V11 archive name, checksum, NPZ filename, validation CSV name, matched-draw filename, and Stage11E2 directory name.
- Searched broader RINENG, Stage14, V11, Stage11E2, S14/S15, archive and bootstrap terms.
- Inspected the Stage14 v07 working checkpoint folder, final-review candidate folder, and v07 submission candidate folder. These contain v07 manuscript/response/supplement/figure assets and QA records, not the private V11 ZIP or Stage 11E2 NPZ outputs.
- No exact V11 ZIP, Stage11E2 output directory, NPZ archive, validation CSV, or Matched_draws.csv was returned by the connected Drive searches.

### Gmail
- Searched both exact filenames/checksum strings and broader RINENG / Stage14 / Stage11E2 / S14-S15 terms, including attachment queries.
- No matching message or attachment containing the V11 archive or Stage11E2 outputs was found. The RINENG correspondence confirms the 30 November major-revision decision, but does not supply the missing research archive.

## Verified source-code facts

The Stage 11E2 notebook and protocol establish:
- Original output directory: `MyDrive/Stage11E2_MAP_Bootstrap`.
- Twelve evaluation archives are produced from six primary `last.pt` checkpoints across two test domains.
- The original Stage 11E2 procedure uses 2,000 image-cluster bootstrap replicates with seed 20261009.
- The later S14/S15 matching script is a distinct post hoc analysis. It requires the twelve NPZ archives, validation CSV, and frozen dataset roots; it reconstructs all twelve AP values within 1e-10 and writes Table S14, Table S15 and Matched_draws.csv using 500 paired draws and seed 20261217.

Do not conflate the original Stage 11E2 2,000-replicate bootstrap with the later S14/S15 500-draw size-matching sensitivity analysis.

## Recovery outcome

| Target | Outcome |
|---|---|
| V11 archive by exact name/hash | Not located in connected Drive, Gmail or current GitHub repository files/Actions artifacts |
| Original 12 Stage 11E2 NPZ archives | Not located |
| Stage11E2 validation CSV | Not located |
| Stage11E2 bootstrap replicate/summary CSVs | Not located |
| S14/S15 Matched_draws.csv | Not located |
| Frozen h9-v2 dataset archive | Previously recovered and integrity-verified; do not repeat |

## Decision / safeguards

- No archive was reconstructed from aggregate tables or regenerated from incomplete evidence.
- No new inference, bootstrap, model training, threshold tuning, dataset modification or annotation change was performed.
- S14/S15 aggregate CSVs remain preserved as existing analysis outputs, but independent reproduction remains unverified.
- V11 line-anchor closure remains valid only for the V11 artifact identified in the V11 checkpoint record.
- Do not label V12 as complete or submission-ready.
- Do not repeat frozen dataset integrity checks already recorded as passed.

## Exact continuation point

The expected original Colab/Drive location is `MyDrive/Stage11E2_MAP_Bootstrap`. The notebook also identifies `MyDrive/Stage5_Baselines` and three `Stage5_Frozen_h9_v2_Data_Bundle.zip.part_00/01/02` parts. The exact V11 archive name/hash and the original NPZ filenames above are the recovery fingerprints to use if the user supplies a Colab export, Drive folder link, or an alternate connected account location.

**Status:** Repository/Drive/Gmail/Actions recovery search completed; private V11 and Stage 11E2 files not recovered in the currently accessible sources.

## Superseding discovery • 17 December 2026

The initial exact-name search did not find the Stage11E2 folder because it was discoverable only through broader Drive folder exploration. Subsequent folder inspection located `MyDrive/Stage11E2_MAP_Bootstrap` and its prediction-archive subfolder. All twelve original NPZ files, validation CSV, 2,000-replicate bootstrap output, summary CSV and status JSON were recovered. All twelve NPZ hashes matched the committed script. The three Stage5 frozen h9-v2 bundle parts were also located, reassembled, and matched the historical full-archive SHA-256.

The exact S14/S15 pipeline has now been independently rerun successfully: both manifest hashes and all test-label hashes passed; the twelve original validator AP values were reproduced within 1e-10; 500 paired draws were regenerated; Tables S14/S15 were reproduced; and Matched_draws.csv was committed. The previous "not located" conclusion for these Stage11E2 outputs is superseded. The private `RINENG_Revision_v11.zip` remains unlocated and must not be confused with the successfully recovered Stage11E2 prediction/data inputs.
