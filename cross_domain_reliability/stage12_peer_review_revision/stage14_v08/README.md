# Stage 14 revisions v08–v11 • Resume here

**17 December 2026 · Checkpoint 10 · Working copy for author review**

Branch `revision/stage14`. Audited input commit `8e199e1ab8f7f0ae9173f610615dbb81d4485eb2`. The earlier closure register and decision records are preserved. The material here records a later working revision and does not authorize submission.

## Current checkpoint • v11

Verify the private archive RINENG_Revision_v11.zip against [Revision_v11.sha256](Revision_v11.sha256). The original thesis was consulted directly for collection methods, corpus size, research use and earlier platform availability. The manuscript cites the thesis at reference 32. The revised manuscript has 21 pages and 725 numbered lines. All 60 location ranges across 13 responses were checked. The experimental limitations remain unchanged. The [source use note](DATA_USE_NOTE.md) still applies. No thesis pages, signatures, images or private correspondence are included here.

## Archived checkpoint • v10

Use the privately held RINENG_Revision_v10.zip and check its digest in [Revision_v10.sha256](Revision_v10.sha256). The earlier private register remains separate. The revised source description and use statement appear on manuscript pages 4 and 19. Supplementary Methods §S10 documents file-level checks on the frozen analytical copies. File metadata alone cannot establish anonymity, permission or an ethics determination. Retain the [source use note](DATA_USE_NOTE.md). The same 59 response ranges were verified against the new 722-line manuscript. Experimental results and limitations are unchanged. No photographs, private records or manuscript files are added here.

## Archived checkpoint • v09

Use the private working copies `RINENG_Revision_v09.zip` and `RINENG_Private_v09.zip`. Verify their file hashes with [Revision_v09.sha256](Revision_v09.sha256) and the extracted contents with the SHA256SUMS.txt inside each archive. Older v08 references below are historical. The code snapshot cited by v09 is `e6c05f3aa79cd8bc6e49f26ea058145a83ffb8bd`.

The working manuscript has 21 pages with lines 1–722. Thirteen replies and 59 page and line references were checked against the numbered PDF. Table 10 and Tables S9–S13 match their CSVs. The six figures are plots or diagrams. No field photographs are embedded in the author revision. See [scope of use for source material](DATA_USE_NOTE.md) for the interpretation of earlier staging records.

For the next review, confirm the image-use documentation and applicable institutional requirements, then align the data statement across the submission and manuscript. Recheck page and line references after any edits. There are still three experimental limitations described below. No submission or new release of source images was made as part of this checkpoint.

## Previously completed

- Checked the branch inventory and the 334 files in the input snapshot. Compared 13 additional distinct project file versions across branch tips.
- Recomputed image-level failure counts from 235 unique object keys, size strata, leave-one-positive-image-out ranges and fixed-test-set contrasts. A second execution reproduced the four exported tables.
- Rebuilt six figures and revised the manuscript, supplement and response. The v08 manuscript PDF has 21 pages and 727 continuously numbered lines. Prior line references belong to different drafts.
- Recorded the author's clarification that some exploratory automated screening was followed by human verification. This does not establish independent inter-rater agreement.

## Reproducing the aggregate checks

Run `python Additional_analyses.py INPUT OUTPUT` with the archived stage7_consensus_fn_records.csv, stage6_12cell_summary.csv and stage11d_best_12cell_summary.csv in INPUT. The script checks distinct object keys, seed flags and the two complete evaluation grids. The outputs match the four CSV files here. Table 10 reports complete failures in class-positive images, S9 counts consensus misses by size, S10 gives leave-one-image-out ranges and S11 gives same-domain minus external training scores on a fixed target. S10 is a sensitivity range. It is not a confidence interval.

Run `python Make_figures.py Figure_data.json FIGURES` to regenerate six data figures. Calculations used Python 3.12, pandas 2.2.3, SciPy 1.17.0, NumPy 2.3.5 and Matplotlib 3.10.8. The separate Stage12E triage copy appends an empty last cell to 27 within-domain rows so all 36 records have 16 fields. The source is untouched.

## Earlier document checkpoint • v08

The author copy is stored separately as `RINENG_Revision_v08.zip`. To resume, verify its SHA-256 in `Revision_v08.sha256` before extraction, then check `SHA256SUMS.txt` inside the archive. It contains five editable documents, five PDF renditions, six vector figures and six equivalent PNGs. Use the numbered manuscript in the archive as the reference for page and line numbers. The supplementary methods and data availability statement link to the code at `a6b96db809a3dded852dd8a4984cf0727ecb00c6`.

All 13 responses are present. All 55 ranges refer to the intended pages of the final 21-page manuscript. Its 727 line numbers are sequential. Table 10 and Supplementary Tables S9–S11 match their aggregate CSVs cell for cell.

## Audit checkpoint

Reverified the author package and all 22 internal files against their SHA-256 values on 17 December. The five-page private Arabic audit, revision comparison, additional calculation checks and a reusable review protocol are preserved in `RINENG_Audit_Evidence.zip`. Check the archive hash against `Audit_v08.sha256`. A private convenience PDF is also available. The archive copy is the reference for checksum verification.

The working assessment keeps the seven scoped dispositions from the prior register. Three further items have added diagnostic evidence within the observed cohorts. No new sites, causal identification or evidence of independent human agreement was obtained. Three requested experimental comparisons are outstanding. Do not mark all requests as experimentally completed.

## Frozen-data verification • 17 December 2026

The three historical archive parts were reassembled privately. The reconstructed archive SHA-256 matched `dd8ce20f2650848133ce4323b00139684b0d4ac8b7db618e8df469244221cee9`. All 6,193 archive entries passed the CRC check. The two frozen manifests, YAML, 3,094 images and their 3,094 matching label files passed the integrity checks. The 18,985 object annotations and all 54 dataset/split/class counts agree with the recorded totals. This confirms the retained datasets only. It does not recover the original exclusion manifests or establish annotation correctness.

Run `python verify_linkage.py H9_V2_ROOT STAGE7_CONSENSUS_CSV NEW_OUTPUT` inside this repository. All 235 transfer-negative records matched the frozen test labels on direction, basename, class, zero-based box index, normalized area and size stratum. All consensus indicators agreed with the three stored seed flags (221 missed). Detection decisions were not regenerated. Aggregate results are in `dataset_preflight.json` and `linkage.json`. No image identifiers, images, weights or individual label records are stored here.

## Prospective training control • R2.8

The [separate control protocol](STANDARD_CONTROL.md) and runner are ready for GPU validation. All eight offline checks passed. Training preflight verified both datasets and stopped at the computing prerequisites. No control run was launched. The plan in [control_plan.json](control_plan.json) covers six fits and twelve held-out cells. These are planned counts only.

## Archived checkpoint 6

1. Start with the two private ZIP archives and their hashes above. No need to redo the document comparisons unless a file changes.
2. The next experimental task is to confirm the matched runtime and original initialization on an authorized GPU, then validate the proposed training control. Use the status command to identify unstarted runs. Do not use an incomplete run as new evidence.
3. Review the unresolved source-overlap limitations before interpreting any new experiment. Review image permissions, ethics documentation and current journal submission fields before an author-approved release. Retain the explicit limits on the unfinished architecture comparison, controlled training-data intervention and standard-training control. No new training or field validation was performed.

Original correspondence, nonpublic drafts and individual image records are kept outside this public repository. Resume from this file and the latest recorded private package, keeping the original frozen inputs unchanged.

## Archived checkpoint 7 • 17 December 2026

The later v09 response now uses two further analyses of the archived records. From this directory run `python analyses_v09/class_mix.py INPUT OUTPUT` with stage6_12cell_summary.csv, stage11d_best_12cell_summary.csv and stage7_class_instance_counts.csv in the input folder. Table S12 standardizes the three fixed-point negative-state recalls to the arithmetic mean of the two domain-specific vectors of class shares. The composition term is the observed gap minus the gap with these common weights. Table S13 pairs the two checkpoint-policy gaps by source and seed. Both tables were independently checked against archived per-class TP/FN counts and the two archived seed-gap summaries.

These are descriptive sensitivity analyses. No new model was trained. The standard-augmentation protocol is retained for possible later research. It is not a completed arm of this study.


## V12 reconciliation checkpoint • 17 December 2026

The user's four previously reported blockers were reconciled against the full Stage 14 branch and connected Drive source records. See [STAGE14_V12_PRIOR_CLOSURE_RECONCILIATION_2026-12-17.md](../STAGE14_V12_PRIOR_CLOSURE_RECONCILIATION_2026-12-17.md).

Preserve the following earlier work as closed and do not repeat it:
- Frozen h9-v2 dataset archive recovery and integrity verification: reconstructed archive SHA-256 matched `dd8ce20f2650848133ce4323b00139684b0d4ac8b7db618e8df469244221cee9`; all 6,193 entries passed CRC; frozen manifests, YAML, 3,094 images, 3,094 labels, 18,985 annotations and 54 dataset/split/class counts passed the recorded checks.
- V11 line-anchor verification: 60 response location ranges across all 13 comments were checked against the 21-page, 725-line V11 manuscript; the private V11 archive's 22 internal files were reverified against SHA-256.
- Author-approved carry-forward of unchanged author, affiliation, funding, competing-interest, CRediT, data/code and baseline ethics wording.

Do not transfer those closures to a different artifact:
- The twelve Stage 11E2 NPZ archives, their validation CSV and `Matched_draws.csv` are not in the audited GitHub tree or the targeted Drive results. Dataset integrity verification is not independent reproduction of S14/S15.
- The 16 December R2.2 G06 candidate is a separate 30-page, 829-line PDF. Its G07 candidate recalculates only the three R2.2 anchors; it is not covered by the V11 60-range check.
- The available G06 candidate and Supplementary Methods v07 do not integrate S14/S15.
- The source records explicitly do not document a formal ethics approval identifier or separate institutional authorization for public redistribution of the primary Y-PPE images. Live journal/Editorial Manager checks and approval of the exact final package also remain unrecorded.

Accordingly, V12 is a reconciliation checkpoint, not a final manuscript release. Preserve the V11 closure evidence; complete only the V12-specific analysis reproduction/integration, line-anchor check, and documentary/editorial approval gates described in the reconciliation record. Do not redo frozen dataset integrity checks or reopen the seven scoped reviewer closures without the stated reopening conditions.


## V11 / Stage11E2 recovery search • 17 December 2026

A read-only recovery search was completed across the repository tree, all 442 currently retained GitHub Actions artifacts, both connected Google Drive accounts, the Stage14 v07 working/final/submission folders, and Gmail. The exact private V11 archive name/hash, twelve Stage11E2 NPZ files, validation CSV, bootstrap outputs, and S14/S15 Matched_draws.csv were not located. Full search scope and findings are recorded in [STAGE14_V12_RECOVERY_SEARCH_LOG_2026-12-17.md](../STAGE14_V12_RECOVERY_SEARCH_LOG_2026-12-17.md).

The Stage11E2 notebook identifies the original expected Drive locations as `MyDrive/Stage11E2_MAP_Bootstrap` and `MyDrive/Stage5_Baselines`, with the three frozen bundle parts `Stage5_Frozen_h9_v2_Data_Bundle.zip.part_00/01/02`. The frozen h9-v2 dataset archive itself was already recovered and integrity-verified; do not repeat that completed work.

No archive was fabricated or reconstructed from aggregate CSVs. No new inference, bootstrap, training, or dataset modification was performed. S14/S15 remain preserved but not independently reproduced in this recovery pass. V11 anchor closure remains V11-specific. V12 is not a final release.


## V12 recovery and reproduced analysis checkpoint • 17 December 2026

**Supersedes the earlier recovery-search statement that the Stage11E2 NPZ/validation files were not located.** They were subsequently found in the connected Drive folder `MyDrive/Stage11E2_MAP_Bootstrap`. All twelve NPZ SHA-256 values matched the fingerprints in `analyses_v12/size_matching.py`. The original validation CSV (12 rows, zero stored deltas), 2,000-replicate Stage11E2 bootstrap CSV, summary CSV, and status JSON were recovered. The three frozen h9-v2 archive parts were also recovered and reassembled; the combined archive SHA-256 matched the historical `dd8ce20f...` fingerprint.

The exact S14/S15 pipeline was then run with the recovered twelve NPZ files, validation CSV and frozen dataset roots. All twelve original validator macro AP50:95 values were reconstructed within 1e-10; manifest and test-label hashes passed; the required 186/138 test image counts were met; 500 paired draws were regenerated using seed 20261217. **Independent S14/S15 reproduction is now CLOSED.** The reproduced outputs are committed here:
- `analyses_v12/Table_S14.csv`
- `analyses_v12/Table_S15.csv`
- `analyses_v12/Matched_draws.csv`

The mean matched-gap results reproduce the committed tables: Y-trained 0.16997 → 0.17676 → 0.12900 (paired change −0.04776; empirical 5th–95th percentile −0.07397 to −0.02046); Construction-trained 0.16968 → 0.16337 → 0.15330 (change −0.01007; range −0.02417 to 0.00415). These percentiles are not confidence intervals. The matched no_boots support is only four positive images (two small, two medium, no large); no causal size or training-policy effect is established.

V12 working candidates were assembled from the latest accessible 16 Dec G06 R2.2 integrated candidate, with S14/S15 added to the manuscript and supplement, R1.4/R2.4/R2.5 updated, and all 13 response anchors recalculated against the rendered 32-page/863-line G06 candidate PDF. The candidate DOCX files and reproduced CSVs are in Drive folder [RINENG-D-26-23702_V12_Candidate_2026-12-17](https://drive.google.com/drive/folders/19DRqLfrzxAT4OYM4OzajM6PcQ_VAwAqR).

The private `RINENG_Revision_v11.zip` still was not located; its expected SHA-256 remains `deab29a1fa17805ae45b76b45f053739109bfae0b94e181ba2701fa94022c96d`. Therefore the V12 working candidate is explicitly derived from the accessible 16 Dec R2.2 integrated candidate, not a verified extraction of the private V11 archive. Do not represent the V12 candidate as final author-approved or submission-ready. Ethics/image-rights documentary clearance, live journal/Editorial Manager checks, and exact author approval remain open.
