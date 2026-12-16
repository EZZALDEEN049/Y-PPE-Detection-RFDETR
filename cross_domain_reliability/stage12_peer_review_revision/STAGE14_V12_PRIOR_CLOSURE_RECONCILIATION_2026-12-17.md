# Stage 14 — V12 prior-closure reconciliation
**Date:** 17 December 2026 (UTC+3)  
**Manuscript:** RINENG-D-26-23702  
**Branch:** `revision/stage14`  
**Purpose:** Reconcile the user's instruction that four previously listed blockers had already been closed against the actual repository evidence.  
**Disposition:** Preserve all valid earlier closures; distinguish V11 closure evidence from the later 16 December R2.2 candidate and from a V12 release. No scientific artifacts were modified.

## Executive decision

The earlier response overstated the open work by treating all historical work as if it had to be repeated. That is corrected here. The repository does contain prior completed work that must be retained and not repeated. However, the four blockers cannot all be marked closed for the current V12 package because the evidence refers to different artifacts or explicitly records missing documentary evidence.

| User-listed item | Earlier work that is genuinely closed | What is not yet proven for the V12 release | V12 disposition |
|---|---|---|---|
| 1. Independent verification of S14/S15 | Frozen h9-v2 dataset archive was reassembled; 6,193 archive entries passed CRC; manifests, YAML, 3,094 images, 3,094 label files, 18,985 annotations, and 54 dataset/split/class counts passed integrity checks (Stage 14 v08 README, Frozen-data verification, 17 Dec). | This verifies the frozen datasets, not the twelve Stage 11E2 NPZ prediction archives or the exact S14/S15 calculation. The S14/S15 README and code require twelve NPZ hashes, the validation CSV, reconstruction of all twelve original macro AP values within 1e-10, and generation of Matched_draws.csv. No NPZ files, validation CSV, or Matched_draws.csv are in the audited Git tree; targeted Drive searches did not locate them. | **Dataset integrity CLOSED; S14/S15 independent reproduction NOT VERIFIED.** Do not claim the latter closed without the archived NPZ/validation inputs or an independently reproducible output bundle. |
| 2. Integrate S14/S15 into supplement and manuscript | S14/S15 CSVs and the size-matching implementation are committed in `stage14_v08/analyses_v12/`. | The 16 Dec G06 R2.2 candidate does not cite S14/S15; available Supplementary Methods v07 contains S1–S13 and Tables S1–S7 only. No later integrated V12 manuscript or supplement is present in the audited branch. | **Analysis artifacts preserved; manuscript/supplement integration OPEN.** Integration is conditional on reproducibility verification and explicit post hoc/non-causal interpretation. |
| 3. Re-anchor all 13 responses | Stage 14 v08 README documents a prior V11 checkpoint: 21 pages, 725 numbered lines, all 60 location ranges across 13 responses checked. It also records re-verification of the private V11 archive's 22 internal files against SHA-256. This is a valid V11-specific closure record. | The later 16 Dec G06 R2.2 candidate PDF is a different artifact: 30 pages and 829 numbered lines. The G07 candidate only recalculates the three R2.2 insertion anchors; the other twelve comments retain older anchors. The V11 check cannot be transferred to the later 829-line candidate. | **V11 anchor check CLOSED for V11 only; 16 Dec R2.2 candidate / V12 anchors OPEN.** Re-anchor after the V12 manuscript is frozen. |
| 4. Ethics, image rights, and final approval | Author carry-forward of unchanged author, affiliation, funding, competing-interest, CRediT, data/code, and baseline ethics wording is documented in the 15 Dec author declaration addendum. The manuscript's disclosure of metadata removal and the public Y-PPE platform CC BY 4.0 label are preserved. | The same addendum and the 16 Dec QA assessment explicitly state that no formal ethics approval identifier is available, no separate institutional/organizational redistribution authorization for primary Y-PPE field images is documented, and Construction-PPE license obligations must be confirmed from its original release. The live Results in Engineering Guide/Editorial Manager revision file inventory and author approval of the exact final package are also not documented as complete. | **Baseline declaration carry-forward CLOSED; ethics determination / image-rights documentary clearance / live journal checks / exact V12 package approval NOT CLOSED.** Do not convert a carried-forward statement or platform license label into a legal/ethics clearance. |

## Detailed evidence and interpretation

### A. S14/S15: distinguish frozen-dataset integrity from analysis reproduction

The Stage 14 v08 README records successful recovery and integrity verification of the frozen dataset archive on 17 December. This supersedes any statement that the h9-v2 dataset roots themselves remain unavailable.

It does not supersede the separate requirements in `analyses_v12/README.md` and `size_matching.py`. Those files require:
- twelve original Stage 11E2 NPZ archives, each with a specified SHA-256;
- `stage11e2_archive_validation.csv`;
- the two frozen h9-v2 dataset roots;
- reconstruction of all twelve original macro AP values within 1e-10;
- exact regeneration of Table S14, Table S15, and `Matched_draws.csv`.

The source tree contains the analysis script and two aggregate CSV tables, but not the twelve NPZ archives, validation CSV, or matched-draw output. The Drive searches in this reconciliation did not locate them. Therefore the prior frozen-dataset integrity work is closed and must not be repeated; independent reproduction of the S14/S15 calculations remains unverified.

### B. S14/S15 manuscript integration

The 17 Dec GitHub/Drive integration audit records that the 16 Dec G06 candidate and available Supplementary Methods v07 contain no S14/S15 callouts or corresponding methods/results/discussion. The v07 supplement is the only supplement read back in that audit. The branch has no V12 manuscript archive, V12 supplement, or V12 final checksum manifest.

Consequently, the existence of committed CSV files is not equivalent to integration into the manuscript. The tables must not be inserted as validated results until the analysis reproducibility gate is satisfied. If the original archives remain unavailable, they can only be described as unverified exploratory analysis outputs and should not be used to upgrade reviewer responses.

### C. Response-anchor history

The V11 checkpoint in `stage14_v08/README.md` states that all 60 location ranges across the 13 responses were checked against the 21-page, 725-line V11 manuscript. Preserve that completed work as V11 history.

The later 16 Dec R2.2 candidate has a different 30-page PDF with 829 line markers. Its G07 response retains older references except for the three recalculated R2.2 anchors. The 17 Dec audit confirms that a full anchor-by-anchor semantic check of this later candidate was not completed. Therefore no prior V11 anchor sign-off can be reused for a materially different manuscript candidate.

### D. Ethics, rights, and author approval

The 15 Dec author declaration addendum confirms carry-forward of unchanged author/funding/competing-interest/CRediT and baseline ethics wording. It also explicitly states:
- no formal ethics approval identifier is in the available source materials;
- no separate institutional approval for public redistribution of the primary Y-PPE field images is documented;
- the public platform's CC BY 4.0 label is source-platform metadata and is not proof of separate third-party authorization;
- Construction-PPE license obligations must be checked against the original release.

The 16 Dec QA assessment additionally leaves the live journal-specific Guide for Authors, live Editorial Manager file types, exact final file inventory, and approval of the exact package open. These are not closed by technical file checks or by carrying forward baseline declarations.

## Required V12 release sequence

1. Preserve the already completed frozen-dataset archive integrity checks; do not repeat them.
2. Recover the twelve Stage 11E2 NPZ files and validation CSV, or locate an existing verified output bundle with equivalent hashes and provenance. Re-run the exact S14/S15 pipeline and verify the 1e-10 reconstruction requirement. If unavailable, keep S14/S15 out of the validated manuscript.
3. Build the next Supplementary Methods and G06 manuscript from the selected canonical V11/V07/R2.2 source, with clear version ancestry; do not mix line-number references across variants.
4. Render the final line-numbered PDF and verify all 13 response anchors against that exact PDF. Retain the V11 60-range verification as historical evidence, not as a substitute for V12.
5. Preserve the author-confirmed carry-forward declarations. For ethics and image rights, attach the actual institutional/data-owner/license evidence or record the exact unresolved determination without inventing clearance.
6. Verify the live journal-specific and Editorial Manager requirements and record author approval of the exact final G06/G07/supplement/figure set.
7. Generate the immutable V12 archive and SHA-256 manifest only after all applicable gates are resolved.

## Preservation rules

- Do not redo the verified frozen dataset recovery/integrity work.
- Do not reopen the seven scoped reviewer-response closures in the Permanent Reviewer Closure Register absent the reopening conditions stated there.
- Preserve the V11 archive and its hash record unchanged.
- Preserve the 16 Dec R2.2 candidate unchanged as a historical candidate.
- Do not describe V12 as released, integrated, fully re-anchored, or submission-approved until its own artifacts and checks are present.

**Current V12 status:** prior evidence retained; V11-specific closures acknowledged; V12 release gates remain explicitly scoped above.

## Superseding recovery update • 17 December 2026

The earlier table above was written before the Stage11E2 Drive folder and frozen bundle parts were discovered. It is superseded as follows:

- **S14/S15 independent reproduction: CLOSED.** The twelve original NPZ archives, original 12-cell validation CSV, frozen dataset archive, and required labels/manifests were recovered. All twelve NPZ hashes and both manifest hashes matched the committed script; all test-label hashes passed; all twelve original macro AP50:95 values reconstructed within 1e-10; the 500 paired draws regenerated. The original S14/S15 CSV values were reproduced, and `Matched_draws.csv` is now committed.
- **Frozen h9-v2 dataset integrity: remains CLOSED** from the earlier archive recovery. The same historical combined SHA-256 was reverified when reassembling the recovered three parts; no new dataset integrity audit was substituted for or required beyond the original closure.
- **V12 integration: candidate completed.** S14/S15 methods and tables were added to G06 and Supplementary Methods V08 candidates; R1.4, R2.4 and R2.5 were updated without upgrading partial reviewer dispositions to complete causal experiments. All 13 response anchors were recalculated against the rendered 32-page/863-line V12 candidate PDF.
- **V11 private ZIP: still not located.** The exact `RINENG_Revision_v11.zip` fingerprint was not found in the connected sources. Therefore the V12 candidate is explicitly derived from the accessible 16 Dec G06 R2.2 integrated candidate, not a verified extraction of V11.
- **Ethics, image rights, live journal/Editorial Manager checks and exact author approval remain open.** No carried-forward declaration is treated as documentary clearance.

See [STAGE14_V12_RECOVERY_AND_S14_S15_REPRODUCTION_REPORT_2026-12-17.md](STAGE14_V12_RECOVERY_AND_S14_S15_REPRODUCTION_REPORT_2026-12-17.md) for exact Drive file IDs, hashes, recovered data, reproduction outputs and candidate artifacts.
