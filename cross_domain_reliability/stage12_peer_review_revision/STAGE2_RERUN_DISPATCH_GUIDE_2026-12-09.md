# Stage 2 workflow rerun dispatch guide
**Date:** 9 December 2026  
**Purpose:** Reproduce the three historical Stage 2 review bundles at the exact original source commits.

## Execution outcome so far
The GitHub Actions rerun-failed-jobs endpoint was called for all three original run IDs. GitHub rejected each request with HTTP 403: "Unable to retry this workflow run because it was created over a month ago." No new workflow attempt was created by those requests.

The three workflows are enabled and their original YAML files contain `workflow_dispatch`. The connected GitHub action set available in this session exposes GET operations and rerun-failed-job operations, but no workflow-dispatch operation. To preserve the original source commits for a manual dispatch, three temporary branch refs were created. Each branch was fetched back and verified to point exactly to the original SHA. No source files, datasets, labels, or split membership were changed by branch creation.

## Exact commit branches and workflow links

| Task | Original run | Original commit SHA | Temporary dispatch branch | Workflow |
| --- | --- | --- | --- | --- |
| Y-PPE Run #3 reproduction | 35417099735 | `7d0ded16ea494946709b9501b754aa7f18218c01` | `recovery/stage2-y-ppe-run3-20260919` | [Roboflow Stage 2 Dataset Audit](https://github.com/EZZALDEEN049/Y-PPE-Detection-RFDETR/actions/workflows/roboflow-stage2-audit.yml) |
| Y-PPE Run #4 reproduction | 35418509146 | `15d994505564342e829b8bee0057e705c87da231` | `recovery/stage2-y-ppe-run4-20260919` | [Roboflow Stage 2 Dataset Audit](https://github.com/EZZALDEEN049/Y-PPE-Detection-RFDETR/actions/workflows/roboflow-stage2-audit.yml) |
| Construction-PPE original reproduction | 35471342526 | `77d688b7d5d7408859c1bc118e569cc2b733773b` | `recovery/stage2-construction-original-20260919` | [Construction-PPE Stage 2 Dataset Audit](https://github.com/EZZALDEEN049/Y-PPE-Detection-RFDETR/actions/workflows/construction-ppe-stage2-audit.yml) |

Verified branch-to-SHA mappings:
- `recovery/stage2-y-ppe-run3-20260919` -> `7d0ded16ea494946709b9501b754aa7f18218c01`
- `recovery/stage2-y-ppe-run4-20260919` -> `15d994505564342e829b8bee0057e705c87da231`
- `recovery/stage2-construction-original-20260919` -> `77d688b7d5d7408859c1bc118e569cc2b733773b`

## Manual dispatch steps
For each workflow link:
1. Open the workflow page and select **Run workflow**.
2. Select the corresponding temporary branch from the branch dropdown (listed above).
3. Preserve the original inputs below, then start the workflow.

### Y-PPE Run #3 and Run #4 inputs
- workspace: `master-fylfq`
- project: `altayyar-0oflt-lafos-qqauz-ty5nh`
- version: `1`
- export_format: `yolov11`
- dataset_name: `Y-PPE`
- near_hash_distance: `4`

These are the workflow defaults at both original commits and match the recovered run metadata (Y-PPE v1, YOLOv11, dHash radius 4).

### Construction-PPE original inputs
- near_hash_distance: `4`

The workflow fetches the official Ultralytics Construction-PPE archive and pins its YAML to upstream commit `42044baf5eda3d52aa4bd7d8a098375d2c7fdad7`.

## After dispatch
Once each run is started, its new run ID should be recorded. After completion:
1. Confirm the checked-out `head_sha` equals the corresponding original SHA above.
2. Confirm the visual/manual review bundle and upload steps succeeded.
3. Download the newly generated ZIP artifact.
4. Record the new artifact ID, file count, size, creation time, and SHA-256.
5. Store the reproduced ZIP and its provenance record in the restricted project evidence folder.
6. Fetch the ZIP back and verify its checksum before using its contact sheets or manifests.
7. Label all new archives **reproduced artifacts**. They are not the original September ZIP bytes.
8. Delete the temporary recovery branches only after all three bundles have been retrieved, checksum-verified, and preserved.

## Current status
- Original historical ZIPs: unavailable (30-day retention elapsed).
- Rerun-failed-jobs API attempts: rejected for all three runs because they are older than one month.
- Exact-SHA temporary branches: created and read-back verified.
- Workflow files: both enabled; `workflow_dispatch` confirmed at each original commit.
- New workflow dispatches: **not yet started**; a user action in the GitHub Actions UI is required.
- No training, model evaluation, label edit, or split edit was performed.
