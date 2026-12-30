# SRAC-PPE — Roboflow Workspace Capacity and Duplicate-Candidate Audit

**Date:** 31 December 2026 (Asia/Aden)  
**Status:** VERIFIED METADATA AUDIT; import remains BLOCKED  
**Workspace:** `softyyemen`  
**Scope:** non-destructive inventory, Source-ID count, metadata-level similarity analysis, and capacity options  
**Mutation policy:** no project, image, annotation, version, model, or workspace was deleted or modified.

## 1. Executive result

The connected workspace contains **11,461 searchable image Sources** across six projects. A fresh workspace-wide `images_workspace_search(query="")` returned 11,461 records. Every returned record had exactly one project membership; no Source ID was shared between projects. The project-level image counts sum to 11,462 because the Y-PPE research project reports 1,592 project images while the workspace search and its version-1 Dataset return 1,591; one image is outside the searchable Dataset result and requires separate status clarification.

The two public candidate versions total **1,387 images** (Construction Site Safety v30: 717; APD PPE v2: 670). The earlier `projects_fork` attempts were refused with the explicit 10,000-image hard-limit message. Roboflow's API reference documents HTTP 402 for a Universe fork when the workspace lacks sufficient credits or image quota. No candidate project or partial copy was created.

A metadata comparison found two ALTAYYAR copies that are highly similar to the model-bearing ALTAYYAR project. Their image filename–dimension signature sets match exactly, but their Source IDs are different. This establishes distinct Source records and strong metadata-level duplication; it does **not** establish byte-identical image content. No pixel hash, SHA-256, or perceptual hash comparison was possible because image bytes were not transferred.

**No deletion is authorized or recommended at this stage.** Preserve the model-bearing original and all historical copies until provenance and content-level equivalence are established.

## 2. Workspace inventory

| Project | Project image count | Workspace-search Sources | Dataset versions | Trained models |
|---|---:|---:|---:|---:|
| `1-500-yqoby-mqn83` | 499 | 499 | 0 | 0 |
| `altayyar-0oflt-lafos-qqauz` (model-bearing original) | 2,327 | 2,327 | 4 | 3 |
| `altayyar-0oflt-lafos-qqauz-ty5nh-acrur` | 2,327 | 2,327 | 0 | 0 |
| `altayyar-0oflt-lafos-qqauz-ty5nh-b1in5` | 2,327 | 2,327 | 0 | 0 |
| `altayyar-0oflt-orku8` (older variant) | 2,390 | 2,390 | 0 | 0 |
| `y-ppe-h9-v2-research` | 1,592 | 1,591 | 1 | 0 |
| **Total** | **11,462** | **11,461** | — | **3** |

The model-bearing original ALTAYYAR project has versions 1–4 and three model records: RF-DETR Small on versions 1 and 2, and YOLO26s on version 4. The frozen SRAC-PPE model remains `altayyar-0oflt-lafos-qqauz/2`; this project must be preserved.

The three other ALTAYYAR projects return no dataset versions and no trained models in the current metadata reads. This is a metadata observation, not proof that the projects have no historical or external dependencies.

The Y-PPE research project reports `unannotated=1591` at project level, yet workspace search records and the version metadata expose annotated class instances. This internal metadata discrepancy is unresolved. Do not treat the project-level unannotated field as a verified label-loss count and do not delete or overwrite the project on that basis.

The workspace Trash was empty at the time of the read.

## 3. Workspace-wide Source accounting

A paginated workspace-wide search returned 11,461 Source records. The `projects` field contained exactly one project slug for every returned record; the audit found **zero shared Source memberships** across the six projects.

This is a Source-ID accounting result, not an image-content deduplication result. The aggregate of per-project image counts is 11,462, while the searchable Dataset Source count is 11,461 because the Y-PPE project has one additional project image not present in its searchable Dataset/version result.

The 10,000-image limit returned by Roboflow is therefore a real import blocker, but the connector does not expose the workspace's authoritative Usage page or quota meter. Do not infer the precise billable/eligible quota calculation solely from project counts. Roboflow's API reference describes the fork refusal as HTTP 402 when the workspace lacks sufficient credits or image quota for the requested project's images:
https://docs.roboflow.com/reference/fr/platform/rest-api/platform-api-openapi

## 4. ALTAYYAR metadata-similarity analysis

For each project, all image records were paginated through `images_workspace_search`. The comparison signature was:

`filename + width + height`

This is a coarse metadata signature. It is not a cryptographic digest and is not a visual-content hash.

### 4.1 Model-bearing original vs copy A

Original: `altayyar-0oflt-lafos-qqauz`  
Copy A: `altayyar-0oflt-lafos-qqauz-ty5nh-acrur`

- Each project contains 2,327 image records.
- Each has 2,303 unique filename–dimension signatures.
- The two unique signature sets are identical (2,303/2,303).
- Source-ID intersection: 0.
- Among the 2,303 common signatures, split assignment matches for 2,298 and differs for 5.
- Both projects have identical project-level class-instance counts across the 17 class names.

### 4.2 Model-bearing original vs copy B

Original: `altayyar-0oflt-lafos-qqauz`  
Copy B: `altayyar-0oflt-lafos-qqauz-ty5nh-b1in5`

- Each project contains 2,327 image records.
- Each has 2,303 unique filename–dimension signatures.
- The two unique signature sets are identical (2,303/2,303).
- Among the 2,303 common signatures, split assignment matches for 2,300 and differs for 3.
- Both projects have identical project-level class-instance counts across the 17 class names.

The workspace-wide Source search found no shared Source membership, so these matching signatures correspond to distinct Source records.

### 4.3 Model-bearing original vs older ALTAYYAR variant

Original: `altayyar-0oflt-lafos-qqauz`  
Older variant: `altayyar-0oflt-orku8`

- Original: 2,327 image records and 2,303 unique filename–dimension signatures.
- Older variant: 2,390 image records and 2,366 unique filename–dimension signatures.
- All 2,303 original unique signatures occur in the older variant (100% of the original signature set).
- The common signature count is 2,303/2,366 (97.34%) of the older variant's unique signatures.
- Split assignment matches for 2,163 common signatures and differs for 140.
- The older variant uses a differently named 17-class ontology; class counts are not identical.

This is strong evidence of substantial metadata-level overlap, not proof that all image bytes are identical or that the annotation ontologies are interchangeable.

## 5. What the audit does and does not establish

**Established**
- Six existing projects and their current image/version/model metadata were read.
- Workspace-wide search returned 11,461 Source records with one project membership each.
- The main ALTAYYAR project is the only one of the four ALTAYYAR projects with versions and model records in the current metadata response.
- Two ALTAYYAR copies match the original's complete filename–dimension signature set, with small split-assignment differences.
- The older variant contains every unique filename–dimension signature found in the original, plus 63 additional signatures.
- Trash was empty.
- No destructive mutation was made.

**Not established**
- Byte-identical or perceptual identity of the candidate duplicate images.
- Whether the duplicate-looking projects are safe to delete, archive, or merge.
- Whether deletion to Trash frees the quota immediately.
- The exact current plan, billing tier, quota meter, or image-credit balance.
- Whether the one extra Y-PPE project image is an unassigned source, a batch-only image, or another status.
- Whether all historical workflows, external links, or undocumented dependencies have been retired.

## 6. Capacity options — ordered by data safety

### Option A — separate Roboflow workspace (preferred, non-destructive)

Roboflow's current workspace documentation states that each workspace has its own resources and API keys. It documents creating a new workspace from the workspace name in the left sidebar using the `+` control, then choosing a plan. The workspace Usage page exposes Source Images and Generated Images:
https://docs.roboflow.com/platform/workspaces/roboflow-workspaces

Create a separate research workspace with sufficient image quota, then reconnect the Roboflow integration to that workspace. This preserves all existing projects and the frozen model-bearing workspace. Before importing, confirm the new workspace's plan and Usage values.

### Option B — archive/delete duplicate-looking projects (not authorized)

The two 2,327-image copies are the strongest cleanup candidates by metadata signature. The older 2,390-image variant is a less safe candidate because its ontology differs and it contains 63 additional filename–dimension signatures.

Do not delete any of them until:
1. exact archive/source image bytes are obtained;
2. SHA-256 and decoded-pixel/perceptual-hash comparisons are completed;
3. class mappings, annotations, split assignments, model/version dependencies and external links are mapped;
4. the researcher explicitly authorizes the exact project IDs to move to Trash.

The Roboflow delete operation moves a project to Trash for a 30-day retention period; the current connector/API documentation does not guarantee that quota is released immediately. Any authorized cleanup must be followed by a fresh Usage read and a controlled import test. Do not treat a soft delete as proof that the quota was freed.

## 7. External candidate versions remain unchanged

| Candidate | Version | Images | Split | Export | Export size |
|---|---:|---:|---|---|---:|
| Construction Site Safety | 30 | 717 | 521 / 114 / 82 | YOLOv8 ready | 82.155119 MB |
| PPE Detection for Construction Site (APD) | 2 | 670 | 470 / 135 / 65 | YOLOv8 ready | 161.227758 MB |
| **Combined** | — | **1,387** | — | — | **243.382877 MB** |

The temporary export URLs are not recorded in this public report. The archive bytes were not downloaded to the analysis workspace, and no SHA-256 or archive-level annotation audit has been completed.

## 8. Research-state decision

- Original Stage 03 v1.0 worker-level protocol: unchanged and frozen.
- Original worker-level Stage 04 site-acquisition gate: still BLOCKED.
- Alternative C image/object-level study: separate scope; Stage 04-R remains BLOCKED on candidate archive transfer/import and archive-level data validation.
- Candidate public project/version metadata and export readiness: VERIFIED.
- Candidate archive integrity, label completeness, pixel-level overlap and confirmatory inference: NOT VERIFIED / NOT STARTED.
- No training, inference, calibration, threshold selection, or empirical performance claim was produced.
- Project remains **NOT SUBMISSION-READY**.

**Next action:** create or connect a separate Roboflow workspace with adequate image quota, preferably without deleting existing projects. Once the new workspace is connected, import only the two pinned versions and complete the archive-level data audit before protocol freeze or confirmatory inference.


## 10. Academic Research plan option

Roboflow's official Research Credits page states that students and academic researchers with an academic email address using Roboflow for non-commercial research may request the Research plan. The page lists 50 credits per month, 15 team members and 20 projects. It also explicitly states that **all data in the workspace where the application is made will be made public on Roboflow Universe**.

Source: https://research.roboflow.com/credits

This may be relevant to the project, but it is not evidence that the current workspace's 10,000-image cap will be lifted automatically. If pursued, use an isolated workspace containing only public research datasets and non-sensitive materials, request Research access through Settings → Plan & Billing, and recheck the Usage page after approval. Do not place private datasets, unpublished model artefacts, confidential manuscripts or restricted imagery in a workspace that will become public.
