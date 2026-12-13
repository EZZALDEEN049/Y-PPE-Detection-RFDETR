# R1.2 Stage 4.5 recovery execution — 2026-12-13

**Disposition: BLOCKED — the workflow ran, but neither Exclusion Manifest was produced.** This execution supersedes the earlier instruction to wait for a workflow run after commit `493e00695c7bdc96db5ce19938bd1856a657a267`.

## 1. Workflow execution record

- Repository: `EZZALDEEN049/Y-PPE-Detection-RFDETR`
- Branch: `revision/stage12`
- Workflow: `.github/workflows/stage4-5-conservative-harmonized-v2-freeze.yml`
- Trigger: `push` on the workflow-file change (not a manual `workflow_dispatch` invocation).
- Commit: `493e00695c7bdc96db5ce19938bd1856a657a267`
- Run: **#2**, ID `49110180506`, conclusion `failure`.
- Job: ID `151067887307`.

The Y-PPE download and frozen Stage 2 correction step completed. The job then ran `download_ultralytics_construction_ppe.py` and stopped in `find_dataset_root()`, which requires all of `images/{train,val,test}` and `labels/{train,val,test}`. The current download did not satisfy that pinned three-split structure. No downstream Stage 4.5 filter/audit/reconstruction step ran. The run has **no uploaded artifact**. Neither the 510-row Y-PPE exclusion manifest nor the 36-row Construction-PPE exclusion manifest was produced or checksum-verified.

## 2. Confirmed upstream source-version drift

The frozen source expected by the project is the pre-November-2026 Ultralytics Construction-PPE archive:

- SHA-256: `bef8dcb599aa4e9d9f5e602cb6fa7143d3c84d7f6a0ff40463d7f2a4c2632ccc`
- Size: `178,415,813` bytes
- ZIP entries: `2,852`
- Original split: train `1,132`, validation `143`, test `141`
- Original ontology: 11 classes
- Original licence file: AGPL-3.0

The workflow's pinned Ultralytics YAML commit is `42044baf5eda3d52aa4bd7d8a098375d2c7fdad7`, which declares those three splits and 11 classes.

The same upstream release URL now points to a different asset:

- Current release asset ID: `705336072`
- Created: `2026-11-03`
- Size: `647,666,037` bytes
- GitHub API SHA-256 digest: `e5817aa9c73f33e525d76ca6bc6af4e4eac9dcea9bcfef1cfd1a71c09fbc1232`

The current Ultralytics YAML/docs commit `3b79eca071d2e539e39c19cd0acfb940e5544290` describes a November-2026 replacement dataset: 1,000 images, 800 train / 200 validation, no test split, 12 classes (including `forklift` and `no_vest`), and CC BY 4.0. This is not the source used in the frozen Stage 2 audit.

**Conclusion:** the upstream URL is mutable and its asset was replaced. The failure is not safely fixable by merely relaxing the three-split directory check. Doing so would substitute a different dataset, invalidate the frozen Stage 2 correction manifests, and break provenance. The current 647 MB archive was not accepted or used.

## 3. Recovery searches and preservation

- Both connected Google Drive accounts were searched for the original ZIP, filename variants, source-folder names, and the recorded byte size. No exact original archive was found.
- The available `Construction-PPE-h9-v2` Drive folders are downstream filtered outputs, not the raw 1,416-image source archive.
- Public Roboflow project metadata were inspected as possible leads. The available exports are not established as byte-identical to the original archive; versions with augmentation or changed split membership were not substituted.
- No training, inference, threshold tuning, label edit, split change, checkpoint change, manuscript edit, or primary-metric recomputation occurred.
- No exclusion manifest was recovered or recreated in this attempt.

## 4. Required next action

Recover the original archive (or an independently verified byte-identical copy) with SHA-256 `bef8dcb599aa4e9d9f5e602cb6fa7143d3c84d7f6a0ff40463d7f2a4c2632ccc`, size `178,415,813` bytes, and the original three-split/11-class structure. Once available, configure the workflow to consume that exact file and verify its checksum **before extraction or filtering**. Then rerun the frozen Stage 4.5 pipeline, retrieve the artifact, validate both CSV manifests (510 Y-PPE and 36 Construction-PPE rows), reconcile their split counts, and compute SHA-256 checksums.

If the byte-identical archive cannot be recovered, any reconstruction from Roboflow metadata/source must be treated as a separate provenance-recovery procedure, validated against the frozen source manifests and approved before it replaces the original workflow input. Do not silently substitute the November-2026 dataset.

**Historical recovery disposition:** the row-level manifest recovery task remains open. R1.2 and R2.3 reviewer-response items are closed within the evidence limits disclosed in G06/G07. R1.4 may proceed; the outstanding manifest-recovery task is retained as a separate provenance limitation.


## Reviewer-response closure update — 14 December 2026

The G06 manuscript and G07 point-by-point response have been revised to disclose the unequal filtering rates and negative-class support changes, correct the row-level manifest availability statements, and mark the preliminary Animal-only empty-image exception as superseded by the final executed rule.

**Reviewer-response disposition:** R1.2 and R2.3 are closed within the explicitly stated evidence limits. This does not mean that the row-level exclusion manifests were recovered. The historical artifact remains expired, the 13 December recovery attempt produced no manifests, and the exact-source recovery task remains open as a separate provenance item.

**Next reviewer audit:** R1.4 may proceed. The unresolved row-level manifest recovery is retained as a limitation and is not treated as a reason to defer the R1.4 audit. No source substitution, label edit, split change, retraining, or primary-metric recomputation was performed.
