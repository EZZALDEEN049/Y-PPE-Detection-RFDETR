# SRAC-PPE execution audit after CP-04

**Date:** 29 December 2026  
**Record type:** Evidence audit and execution plan  
**Baseline:** CP-04, commit `1e00f7a06f1e6d868f104b563665d2ec5c81b4c9`  
**Status:** PARTIAL — this record is not CP-05 and does not authorize confirmatory testing.

## 1. Purpose and evidence boundary

This record documents direct repository and Roboflow checks performed after CP-04. It separates observations from inferences and unresolved requirements. It does not claim field data collection, detector inference, source-weight authentication, Scopus/Web of Science searches, ethics approval, or manuscript readiness.

## 2. Repository state checked

The GitHub repository `EZZALDEEN049/Y-PPE-Detection-RFDETR` was readable and writable through the connected GitHub integration. Its default branch is `main`; repository visibility is public. The CP-04 checkpoint exists on the recorded commit. The master roadmap and Issue #20 remain present; Issue #20 is open and records Stages 01–02 as incomplete, Stage 03 as registered, Stages 04–05 as blocked, and Stage 06 as partial.

The CP-04 baseline remains immutable. This audit is being recorded on a separate branch so it cannot silently rewrite the checkpoint or the registered protocol.

## 3. Roboflow project observations

A live project read for `softyyemen/altayyar-0oflt-lafos-qqauz` returned:

- Project: ALTAYYAR; task: object detection; public project.
- Project inventory: 2,327 images; split counts 1,625 train, 468 valid, 234 test.
- Seventeen class names were returned: Animal, Child, Face Masks, No Hard Hat, No Safety Boots, Soft Hat, Hard Hat, No Safety Vest, Pants, No Face Mask, No Safety Attire, No Gloves, Gloves, Safety Boots, Safety Vests, Goggles, Persons.
- Versions listed: v1 and v2 each report 5,577 generated records (4,875 train, 468 valid, 234 test); v3 and v4 each report 2,327 records (1,625 train, 468 valid, 234 test).
- The cached health report is for version 3 and reports 2,327 annotated images, zero unannotated images, 16,520 labels and 17 classes.

These are current project metadata and a cached health report, not proof of the exact training-time bytes, model weights digest, numeric inference class map, or field performance. The health report's timestamp/version must be retained when cited; it is not a fresh audit of the historical v2 export.

## 4. Critical version-control finding

The registered Stage 03 protocol explicitly freezes hosted model `altayyar-0oflt-lafos-qqauz/2`. The current project metadata also lists v3 and v4. The presence of later dataset versions does not prove that the trained model endpoint has changed, nor that v2 weights remain retrievable and identical. No model-version substitution is authorized.

**Required closure evidence:** read the exact model record and deployment/inference endpoint for v2; preserve the immutable model ID, associated dataset version, training job/configuration, class-name-to-numeric-ID mapping as returned by the inference API, preprocessing and inference parameters, and weight/checkpoint digest if the provider exposes it. If any item is unavailable, record it as unavailable rather than infer it from class order or dataset metadata.

## 5. Current stage decisions

| Stage | Status after this audit | Evidence / outstanding gate |
|---|---|---|
| 00 Governance | Ongoing | CP-04 retained; audit isolated on a branch. |
| 01 Provenance | PARTIAL | Live project metadata rechecked; numeric class map, v2 model/weight provenance, complete author census and source-to-target overlap remain open. |
| 02 Literature | DRAFT / PARTIAL | Targeted publisher review exists; Sentry–Judge correction and reproducible Scopus/WoS searches remain open. |
| 03 Protocol | VERIFIED for registered design only | v1.0 unchanged; no field authorization or results. |
| 04 Independent data | BLOCKED | No verified site permission, independent acquisition frame, overlap clearance or feasible quota inventory. |
| 05 Ground truth | BLOCKED | No complete worker inventory or independently adjudicated worker-level labels. |
| 06 Software | PARTIAL | Normalized-proposal policy bridge tests do not validate detector integration, pixel geometry, score fitting or the full pipeline. |
| 07–09 Experiments | NOT STARTED / BLOCKED | Baselines, calibration, sealed test and confirmatory analysis require prior gates. |
| 10–13 Manuscript and submission | NOT READY | Results, independent review and journal-specific compliance are not complete. |

## 6. Immediate execution sequence

1. **Model provenance:** retrieve and archive the exact v2 model record and inference response schema; establish the numeric mapping by direct response evidence, not by sorting names.
2. **Software integration:** inspect the canonical source tree and migrate only audited changes into a dedicated research branch. Add end-to-end fixtures for empty responses, wrong classes, malformed boxes, image orientation, person–equipment association, ambiguous matches, missing workers, unknown policy and invalid scores. Run tests against the exact package intended for experiments.
3. **Literature closure:** inspect the Sentry–Judge correction notice and corrected article side by side. Execute the registered Scopus and Web of Science searches only where authenticated database access is available; preserve exact syntax, date, filters, exports and screening decisions. Do not claim database searches from web-only results.
4. **Field feasibility:** obtain written site permission and the relevant ethics determination; define the capture frame and source inventory; screen overlap with historical training/development sources; estimate independent connected components and qualifying violation yield before any confirmatory collection.
5. **Ground truth:** implement the registered annotation/adjudication procedure with complete person inventory, task/zone mandate evidence, wearing state, missed workers, uncertainty and reviewer audit trail.
6. **Freeze and test:** freeze model, code, policy sources, partitions and baseline implementations before opening the sealed test partition.

## 7. Sample feasibility guardrail

The registered allocation requires 500 score-fit groups, 400 qualifying calibration violations and 300 qualifying test violations under the specified component assignment. The CP-04 planning estimate of 8,095 independent components assumes a hypothetical 10% qualifying yield and 90% probability of meeting the quotas; it is not observed site evidence and does not include all possible losses or fit failures. A prospective feasibility report is required. Any design amendment must precede confirmatory test access and receive a new versioned protocol record.

## 8. CP-05 release gate

Do not create or label CP-05 until all of the following are supported by retained evidence:

- specified Stage 01 and Stage 02 exit criteria are met or explicitly scoped with justified non-blocking limitations;
- canonical integrated software passes reproducible tests on the exact experiment package;
- model version, weight provenance (or documented provider limitation), numeric class map and inference configuration are resolved;
- a permissioned site feasibility report establishes source provenance, independence and quota feasibility, or records a justified stop/re-scope decision;
- risk register and decision log are updated with evidence, impact and disposition.

Even if CP-05 is eventually issued, it will not imply confirmatory field results or submission readiness unless the later stage gates are separately passed.

## 9. Integrity statement

No new RF-DETR training, target-site inference, worker annotation, calibration, confirmatory test, Scopus search, Web of Science search, ethics approval, or site permission is claimed by this record. Synthetic software tests, metadata reads and literature screening are not field-performance evidence.


## 10. Additional direct v2 model and training-record verification

A version-specific Roboflow read was performed for version 2, followed by a model read and a training-run read.

Verified metadata:

- Dataset version ID: `softyyemen/altayyar-0oflt-lafos-qqauz/2`.
- Version creation label: `2025-09-11 6:33pm`.
- Generated records: 5,577; train 4,875, valid 468, test 234.
- Preprocessing: auto-orient and stretch resize to 640 × 640.
- Augmentation metadata: three training image variants and Mosaic enabled.
- Training ID: `CznUs9fXTpbyRFbcRZDR/2/training/0`.
- Training status: finished; job type: fine-tune; model type: `rfdetr-small`; one model produced.
- Model ID: `altayyar-0oflt-lafos-qqauz/2`; model record status: finished.

### Metric reconciliation remains open

The model-list record returned mAP50 96.22, precision 95.2, recall 93.4 and F1 94.2. The training-run model record returned mAP50 93.97, precision 94.36 and recall 88. These are different provider records and must not be merged or presented as one result. The evaluation context, split, metric implementation and threshold provenance have not yet been reconciled. Neither set is an SRAC-PPE worker-level safety result, and neither enters the registered risk claims.

### Still unavailable from these reads

The calls did not return a model-weights SHA-256 digest, a verified numeric inference class map, the complete resolved training configuration, or a sample inference response for the exact v2 endpoint. These remain explicit provenance gaps. The 17 class names are known, but numeric IDs must not be inferred from their order.

**Decision:** the exact v2 model and its completed RF-DETR Small fine-tuning run are now corroborated by provider metadata. Model identity is better established; full artifact provenance and inference-interface authentication remain PARTIAL.


## 11. Publisher correction notice check — Sentry–Judge

The original publisher article (DOI `10.3389/fbuil.2026.1976288`) links a formal Correction article (DOI `10.3389/fbuil.2026.2099389`). The correction landing page was directly opened on 29 December 2026. It identifies itself as a correction to the original article, records receipt on 16 December 2026 and acceptance on 18 December 2026, and states that the final formatted version will be published soon. The accessible correction page did not expose the substantive change list or corrected text.

**Disposition:** the existence and publisher linkage of the correction are verified; the nature and impact of the correction are not. Do not state that a particular method, metric, result or conclusion was corrected until the final correction text is accessible and compared with the original. Stage 02 remains open. Publisher records: [original article](https://doi.org/10.3389/fbuil.2026.1976288) and [correction](https://doi.org/10.3389/fbuil.2026.2099389).
