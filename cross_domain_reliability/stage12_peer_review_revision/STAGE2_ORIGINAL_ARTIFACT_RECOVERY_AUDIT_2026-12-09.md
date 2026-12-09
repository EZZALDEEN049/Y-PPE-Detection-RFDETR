# Stage 2 original review artifact recovery audit
**Date:** 9 December 2026  
**Repository:** `EZZALDEEN049/Y-PPE-Detection-RFDETR`  
**Branch for this recovery record:** `revision/stage12`

## Executive result
The original Stage 2 visual-review artifacts were successfully generated and uploaded by GitHub Actions on 19 September 2026. Their run logs and artifact metadata are still accessible, but the ZIP artifacts themselves are no longer downloadable: the workflows set `retention-days: 30`, the current GitHub artifact index no longer lists them, and direct artifact download attempts return HTTP 404. A local and connected-Drive search found no duplicate copies.

Therefore, **the original ZIP bytes have not been recovered**. What has been recovered is their provenance: run IDs, source commits, job IDs, artifact IDs, file counts, sizes, SHA-256 digests, contact-sheet page counts, and the workflow summaries. These logs are sufficient to identify the exact original workflow revisions for a controlled rerun, but they do not replace the missing images/CSVs.

## 1. Y-PPE Stage 2 Run #3
- Workflow: `Roboflow Stage 2 Dataset Audit`
- Workflow run number: 3
- Run ID: `35417099735`
- Created: 2026-09-19 02:55:54 UTC
- Source commit: `7d0ded16ea494946709b9501b754aa7f18218c01`
- Job ID: `105827745243`
- Dataset: Y-PPE, Roboflow version 1, YOLOv11 export
- Visual bundle generation: completed
- Contact-sheet pages: 10
- Upload: completed successfully; 21 files
- Artifact: `stage2-Y-PPE-v1.zip`
- Artifact ID: `10576277052`
- Artifact size: 2,376,138 bytes
- Artifact SHA-256: `a050e22e9258179cfb005022ab180099633e15bc94972ab2376b62c4f1bded03`
- Artifact URL: https://github.com/EZZALDEEN049/Y-PPE-Detection-RFDETR/actions/runs/35417099735/artifacts/10576277052
- Workflow conclusion: failure at the final audit gate (exit code 2), **after** successful artifact upload.

## 2. Y-PPE Stage 2 Run #4
- Workflow: `Roboflow Stage 2 Dataset Audit`
- Workflow run number: 4
- Run ID: `35418509146`
- Created: 2026-09-19 03:25:41 UTC
- Source commit: `15d994505564342e829b8bee0057e705c87da231`
- Job ID: `105831670460`
- Dataset: Y-PPE, Roboflow version 1, YOLOv11 export
- Visual bundle generation: completed
- Near-identical box overlay generation: completed
- Contact-sheet pages: 10
- Upload: completed successfully; 33 files
- Artifact: `stage2-Y-PPE-v1.zip`
- Artifact ID: `10576164094`
- Artifact size: 3,188,722 bytes
- Artifact SHA-256: `41b944d31e81a88a553b93044acf74b769e9004a46dc362eeb9e60273ea6829f`
- Artifact URL: https://github.com/EZZALDEEN049/Y-PPE-Detection-RFDETR/actions/runs/35418509146/artifacts/10576164094
- Workflow conclusion: failure at the final audit gate (core exit code 2; source-group exit code 2), **after** successful artifact upload.

## 3. Construction-PPE original Stage 2 visual-review bundle
- Workflow: `Construction-PPE Stage 2 Dataset Audit`
- Workflow run number: 1
- Run ID: `35471342526`
- Created: 2026-09-19 21:45:14 UTC
- Source commit: `77d688b7d5d7408859c1bc118e569cc2b733773b`
- Job ID: `105972754557`
- Source: official Ultralytics `construction-ppe.zip`, with YAML pinned to commit `42044baf5eda3d52aa4bd7d8a098375d2c7fdad7`
- Visual bundle generation: completed
- Contact-sheet pages: 19
- Upload: completed successfully; 2,878 files
- Artifact: `stage2-Construction-PPE-official.zip`
- Artifact ID: `10592549093`
- Artifact size: 361,007,963 bytes
- Artifact SHA-256: `3e72aeb7f4201f17da05d12ccdd8fbd165fe9c88a6722d79e1358a94541c4d9c`
- Artifact URL: https://github.com/EZZALDEEN049/Y-PPE-Detection-RFDETR/actions/runs/35471342526/artifacts/10592549093
- Workflow conclusion: failure at the final audit gate, **after** successful artifact upload.

## 4. Construction-PPE clean Stage 2 companion artifact
This is a later clean-derivative audit artifact, not a substitute for the original full visual-review bundle.
- Workflow: `Construction-PPE Clean Stage 2 Audit`
- Run ID: `35473715789`
- Created: 2026-09-19 22:34:27 UTC
- Source commit: `e41b7eb2c69d9b8a3c7c521be14be0d74a84de02`
- Job ID: `105979194343`
- Contact-sheet pages: 1
- Upload: completed successfully; 15 files
- Artifact: `construction-ppe-clean-stage2-audit.zip`
- Artifact ID: `10593326807`
- Artifact size: 183,428 bytes
- Artifact SHA-256: `9eb409abb3dd4d03bfe2ecc3e2f06640c9630d162c93f6b6e5b8c17e50f2d2e3`
- Workflow conclusion: success.

## 5. Why the artifacts are currently unavailable
- The relevant workflow YAML files specify `retention-days: 30`.
- All four artifacts were created on 19 September 2026; they are beyond the configured retention window as of 9 December 2026.
- The current repository-wide GitHub Actions artifact index (372 artifacts across four pages) contains no Stage 2 artifacts.
- `fetch_workflow_run_artifacts` returns an empty artifact list for the two Y-PPE runs and the Construction runs.
- Direct downloads by artifact IDs `10576277052`, `10576164094`, `10592549093`, and `10593326807` each return GitHub API HTTP 404 / NOT_FOUND.
- Run logs remain accessible and explicitly record successful artifact finalization and the metadata above.

## 6. Local and Google Drive search performed
### Local filesystem
- Reassembled and integrity-tested `Stage12E_PRIVATE_review_packet.zip` from four local parts: 985 members, containing Stage 12 raw/overlay review images, reviewer templates, HTML review pages, and instructions; no Stage 2 Run #3/#4 or Construction-PPE Stage 2 review bundle.
- Reassembled and integrity-tested `Stage5_Frozen_h9_v2_Data_Bundle.zip` from three local parts: 6,193 members, containing frozen h9_v2 images/labels and metadata; no Stage 2 visual-review bundles.
- Inspected `STAGE12E_STAGE2_RECONCILIATION_PRIVATE_TRIAGE_2026-12-09.zip`: it contains the Stage 12E historical-reconciliation note and current 27/9 component triage CSVs, not the original Stage 2 artifacts.
- Searched local filenames and text records for Stage 2, Run #3, Run #4, contact sheets, visual adjudication, near-box overlays, and original review bundle terms; no original archive was present.

### Connected Google Drive
- Inspected the direct contents of `Stage12_Annotation_Audit`; it contains the Stage 12E similarity and semantic-review archives, not the original Stage 2 artifacts.
- Inspected the SEER-PPE project, Stage5 baseline/resource folders, Clean17 restricted vault, Phase6, Stage12 failure diagnostics, and dataset-copy folders; no original Stage 2 review archive was listed.
- Searched Drive for the exact artifact names, artifact IDs/associated file terms, Y-PPE Run #3/#4, near-box CSV, contact sheets, and Construction-PPE visual review; no matching original bundle was returned.

## 7. Recovery decision and next action
The exact historical ZIP files cannot be restored from the local files, current Drive inventory, or GitHub artifact storage. The reproducible recovery route is to rerun the original failed audit jobs at their original commits:
1. Y-PPE Run #3: run ID `35417099735`, commit `7d0ded16ea494946709b9501b754aa7f18218c01`.
2. Y-PPE Run #4: run ID `35418509146`, commit `15d994505564342e829b8bee0057e705c87da231`.
3. Construction-PPE original audit: run ID `35471342526`, commit `77d688b7d5d7408859c1bc118e569cc2b733773b`.

The original jobs failed only at the final audit gate after successfully generating and uploading the review artifacts. Re-running their failed jobs should execute the same workflow revision and regenerate new artifacts, subject to current Roboflow credential validity and availability of the pinned upstream data. The regenerated ZIPs will have new artifact IDs and timestamps; they must be labelled as **reproduced artifacts**, not represented as the original ZIP bytes. The separate Construction-PPE clean companion can also be rerun if required.

**No workflow was rerun in this recovery audit.** Explicit authorization is required before starting the three GitHub Actions reruns.


## 8. Authorized rerun attempt and exact-SHA dispatch preparation (9 December 2026)
The user authorized reproducing all three original review bundles. The run metadata and original workflow YAMLs were rechecked before execution:
- Run 35417099735 is workflow `.github/workflows/roboflow-stage2-audit.yml`, head SHA `7d0ded16ea494946709b9501b754aa7f18218c01`.
- Run 35418509146 is the same workflow, head SHA `15d994505564342e829b8bee0057e705c87da231`.
- Run 35471342526 is workflow `.github/workflows/construction-ppe-stage2-audit.yml`, head SHA `77d688b7d5d7408859c1bc118e569cc2b733773b`.

All three original runs were completed failures with one failed `audit` job each. In each run, the artifact-building and upload steps succeeded; the final audit gate failed. Calls to GitHub's rerun-failed-jobs endpoint were attempted for all three run IDs, but GitHub rejected each with HTTP 403 and the explicit message: `Unable to retry this workflow run because it was created over a month ago`. No new attempt was created by those calls.

The original workflow YAMLs were fetched directly from each original commit. Both workflows are enabled and declare `workflow_dispatch`. The connected GitHub tool set in this session does not expose a workflow-dispatch write action. To allow exact-SHA dispatch through the GitHub Actions UI, the following temporary branches were created and then fetched back to verify their commit pointers:
- `recovery/stage2-y-ppe-run3-20260919` -> `7d0ded16ea494946709b9501b754aa7f18218c01`
- `recovery/stage2-y-ppe-run4-20260919` -> `15d994505564342e829b8bee0057e705c87da231`
- `recovery/stage2-construction-original-20260919` -> `77d688b7d5d7408859c1bc118e569cc2b733773b`

No code, data, labels, split membership, model weights, or predictions were changed. The temporary branches are refs only. The new dispatches have **not** yet been started. A user action in the GitHub Actions UI is required to select each branch and click **Run workflow**. Exact workflow links, branch names, and original input values are recorded in [Stage 2 rerun dispatch guide](STAGE2_RERUN_DISPATCH_GUIDE_2026-12-09.md).

The reproduced archives, if dispatched, must be identified as new reproduced artifacts, not as recovery of the original September ZIP bytes. After completion, verify head SHA, artifact contents, size, and SHA-256 before preserving them. Keep the temporary branches until all three artifacts are verified.


## 9. Additional structured metrics recovered from original job logs
After the initial provenance recovery, the complete retained job logs were fetched for all three jobs. They preserve the run-level summaries and near-duplicate summary JSON printed to the console. These metrics have been transcribed, with explicit provenance and limits, into [Stage 2 run-log data recovery](STAGE2_RUN_LOG_DATA_RECOVERY_2026-12-09.md).

Key recovered values:
- Y-PPE Run #3 and #4: 5,577 Version-1 images (4,875 train / 468 valid / 234 test), 67,209 instances, 364 core issues, 2 critical flags, 38 dHash candidates, 10 contact-sheet pages, 316 raw exact duplicate-row groups, and 8 near-identical box issues.
- Y-PPE Run #4 additionally detected three filename-derived cross-split video groups (`43_MOV`, `RPReplay_Final1667001201_MP4`, `Sapi-7_mp4`), with source-group exit code 2.
- Construction-PPE: 1,416 images (1,132 train / 143 val / 141 test), 11,521 instances, 87 core issues, 10 critical flags, 76 dHash candidates, 19 contact-sheet pages, one raw exact duplicate-row group, zero near-identical box issues, and zero explicit filename-derived video groups. The official source ZIP observed by the workflow had SHA-256 `bef8dcb599aa4e9d9f5e602cb6fa7143d3c84d7f6a0ff40463d7f2a4c2632ccc` and size 178,415,813 bytes.

These are console-log recoveries only. The original ZIPs, image manifests, issue JSON, pair-level CSVs, and Contact Sheets remain unavailable. The new note must not be cited as proof that those binary files have been restored.
