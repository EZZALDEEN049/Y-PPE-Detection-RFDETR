# Stage 14 revision v08 • Resume here

**16 December 2026 · Checkpoint 3 · Working copy for author review**

Branch `revision/stage14`. Audited input commit `8e199e1ab8f7f0ae9173f610615dbb81d4485eb2`. The earlier closure register and decision records are preserved. The material here records a later working revision and does not authorize submission.

## Completed

- Checked the branch inventory and the 334 files in the input snapshot. Compared 13 additional distinct project file versions across branch tips.
- Recomputed image-level failure counts from 235 unique object keys, size strata, leave-one-positive-image-out ranges and fixed-test-set contrasts. A second execution reproduced the four exported tables.
- Rebuilt six figures and revised the manuscript, supplement and response. The v08 manuscript PDF has 21 pages and 727 continuously numbered lines. Prior line references belong to different drafts.
- Recorded the author's clarification that some exploratory automated screening was followed by human verification. This does not establish independent inter-rater agreement.

## Reproducing the aggregate checks

Run `python Additional_analyses.py INPUT OUTPUT` with the archived stage7_consensus_fn_records.csv, stage6_12cell_summary.csv and stage11d_best_12cell_summary.csv in INPUT. The script checks distinct object keys, seed flags and the two complete evaluation grids. The outputs match the four CSV files here. Table 10 reports complete failures in class-positive images, S9 counts consensus misses by size, S10 gives leave-one-image-out ranges and S11 gives same-domain minus external training scores on a fixed target. S10 is a sensitivity range. It is not a confidence interval.

Run `python Make_figures.py Figure_data.json FIGURES` to regenerate six data figures. Calculations used Python 3.12, pandas 2.2.3, SciPy 1.17.0, NumPy 2.3.5 and Matplotlib 3.10.8. The separate Stage12E triage copy appends an empty last cell to 27 within-domain rows so all 36 records have 16 fields. The source is untouched.

## Private document checkpoint

The author copy is stored separately as `RINENG_Revision_v08.zip`. To resume, verify its SHA-256 in `Revision_v08.sha256` before extraction, then check `SHA256SUMS.txt` inside the archive. It contains five editable documents, five PDF renditions, six vector figures and six equivalent PNGs. Use the numbered manuscript in the archive as the reference for page and line numbers. The supplementary methods and data availability statement link to the code at `a6b96db809a3dded852dd8a4984cf0727ecb00c6`.

All 13 responses are present. All 55 ranges refer to the intended pages of the final 21-page manuscript. Its 727 line numbers are sequential. Table 10 and Supplementary Tables S9–S11 match their aggregate CSVs cell for cell.

## Next

Complete the private audit report and retain checksums for its evidence package. Retain the explicit limits on the unfinished architecture comparison, controlled training-data intervention and standard-training control. No new training or field validation was performed.

Original correspondence, nonpublic drafts and individual image records are kept outside this public repository. Resume from this file and the latest recorded private package, keeping the original frozen inputs unchanged.
