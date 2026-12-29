# Roboflow live provenance cross-check — 30 December 2026

**Purpose:** independent live metadata check of the frozen detector reference recorded in the SRAC-PPE protocol.  
**Status:** partial corroboration only. No training, retraining, dataset export, inference, weight download or project mutation was performed.

## 1. Exact resources queried

- Workspace/project: `softyyemen/altayyar-0oflt-lafos-qqauz`
- Frozen model ID: `altayyar-0oflt-lafos-qqauz/2`
- Dataset version: `2`
- Query date: 30 December 2026 (UTC date; tool-returned metadata).

## 2. Live metadata returned

### Project-level record
- Project name: ALTAYYAR
- Task: object detection
- Public project flag: true
- Current project image count: 2,327
- Current split counts: train 1,625; validation 468; test 234
- Current version list includes versions 1, 2, 3 and 4.
- Version 4 is the most recently listed version (created 8 December 2026); versions 3 and 4 each report 2,327 images and the 1,625/468/234 split.

### Frozen version 2
- Version ID: `softyyemen/altayyar-0oflt-lafos-qqauz/2`
- Creation label: 11 September 2025, 6:33 pm (platform-local display; do not infer timezone).
- Exported images: 5,577; train 4,875, validation 468, test 234.
- Preprocessing: auto-orient; stretch resize to 640×640.
- Augmentation summary: three image versions and Mosaic enabled.
- Training record: `CznUs9fXTpbyRFbcRZDR/2/training/0`, status finished, model type `rfdetr-small`, model ID `altayyar-0oflt-lafos-qqauz/2`.

### Model record
- Model name: ALTAYYAR 2
- Task: object detection
- Model type: RF-DETR Small
- Version: 2
- Training status: finished
- Platform-reported metrics: mAP50 96.22, precision 95.2, recall 93.4, F1 94.2.

These are platform metadata/metrics for the historical model. They are **not SRAC-PPE results**, are not independently reproduced here, and must not be used as evidence of target-site risk control.

### Project class inventory
The live project metadata returned 17 named categories:
Animal, Child, Face Masks, No Hard Hat, No Safety Boots, Soft Hat, Hard Hat, No Safety Vest, Pants, No Face Mask, No Safety Attire, No Gloves, Gloves, Safety Boots, Safety Vests, Goggles, Persons.

The protocol's three operationally relevant names (Persons, Hard Hat, No Hard Hat) exist in the returned name inventory. The tool response did not provide authoritative numeric class IDs or a raw inference payload. Do not infer numeric IDs from the order of this list.

## 3. Important discrepancy / version-control decision

The Roboflow project has since been updated and now lists versions 3 and 4. The protocol's frozen detector remains the exact version-2 model ID. Do not silently replace it with the latest dataset version or retrain against version 4. Versions 3/4 are provenance context only unless a prospective protocol amendment explicitly changes the detector.

The live project metadata reports 2,327 source images, while the generated version-2 export reports 5,577 images because training augmentation expands the training split. These counts have different meanings and must not be conflated.

## 4. What this cross-check closes

It corroborates the continued existence and platform identity of the exact version-2 RF-DETR Small model, the version-2 training record status, its preprocessing/augmentation summary, and the project class-name inventory.

## 5. What remains unresolved

- Training-time raw image bytes and complete original source inventory.
- Authoritative numeric class-ID mapping and class-order verification against an actual version-2 prediction response.
- Weight/checkpoint digest and exact model build identity.
- Exact inference request/response capture and preprocessing/orientation parity.
- Source overlap against any future target site.
- Independent site permission, ethics determination, acquisition-group independence and worker-level truth.
- Canonical detector-to-worker integration and end-to-end tests on authorized data.

**Stage 01 remains PARTIAL. Stage 04 remains BLOCKED. No empirical SRAC-PPE claim is advanced by this metadata cross-check.**
