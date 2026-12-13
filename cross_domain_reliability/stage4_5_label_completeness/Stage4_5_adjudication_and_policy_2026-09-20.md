# Stage 4.5 adjudication and correction policy — 2026-09-20

**Historical status (20 September 2026):** preliminary correction policy frozen before Stage 5 training. **Current implementation status:** superseded by the final Stage 4.5 conservative freeze; see the supersession record at the end of this file.

## Evidence reviewed

Stage 4.5 workflow run `35485667262` completed successfully at commit `fa9fbd140a960a0866f7c6bfef2aa2d48cb4817c`.

Artifact: `stage4-5-label-completeness-evidence` (`10597440734`), digest `sha256:086489f617e19c6483b3da5e7deb3f53acffb3701f279ffd835883fecf3b44ab`.

The audit used annotation metadata for all splits and opened image pixels only for train/validation visual review. Held-out test image pixels were not opened.

Structural findings before correction:

- **Y-PPE:** 462 train/validation images required visual review, 341 images across all splits contained at least one critical unmatched excluded-class box, and 48 test images were structurally flagged. The harmonized derivative contained 198/53/31 empty labels in train/val/test.
- **Construction-PPE:** 33 train/validation images required visual review, 36 images across all splits contained at least one critical unmatched `none` box, and 3 test images were structurally flagged.

All generated train/validation contact sheets were visually inspected during adjudication. The review confirmed that the structural alerts represent a mixture of (a) safe negative animal-only Y-PPE images and (b) images in which excluded labels can correspond to human/person or PPE-state content that must not silently become background after harmonization. No test pixels were inspected during this decision.

## Frozen correction rule

A deterministic annotation-only image-membership rule is used so the same rule can be applied to train, validation, and test without looking at test pixels or model predictions.

### Y-PPE

Exclude a whole image when either condition is true:

1. `risk_reasons` contains any `critical_unmatched:*` alert (`Child`, `No Safety Attire`, or `Soft Hat` under the frozen Stage 4.5 audit); or
2. the image is `harmonized_empty` **unless** its excluded annotation set is exactly `Animal`.

Rationale:

- `Child` and `No Safety Attire` can represent human instances that would otherwise become unlabeled background for the retained `person` class.
- `Soft Hat` can create an unresolved helmet-state/background ambiguity after dropping the native class.
- Y-PPE animal-only empty images are visually valid negative images for the shared nine-class ontology and are retained.
- Other harmonized-empty compositions are conservatively excluded rather than treated as negative background.

Expected image removals from the successful Stage 4.5 evidence are:

- train: 255 -> 1,340 images remain
- validation: 74 -> 385 images remain
- test: 30 -> 204 images remain

### Construction-PPE

Exclude a whole image when either condition is true:

1. `risk_reasons` contains `critical_unmatched:none`; or
2. the image is `harmonized_empty`.

The `none` class is nonshared. Images in which a `none` box does not satisfy the predeclared structural person-match rule are conservatively removed so the dropped annotation cannot become a false background target.

Expected image removals are:

- train: 31 -> 1,046 images remain
- validation: 2 -> 132 images remain
- test: 3 -> 138 images remain

## Scientific safeguards

- The rule is frozen before Stage 5 training and before held-out test performance is observed.
- Test decisions use annotation metadata only; test image pixels remain unopened for adjudication.
- No model prediction, score, loss, or test metric contributes to image removal.
- No annotation is relabeled or inferred. Problematic images are removed as whole samples rather than inventing replacement ground truth.
- Because membership changes, the previous Stage 4 fingerprints are retired for new experiments. A new harmonized derivative and new SHA256 fingerprints must be generated before Stage 5.
- The same frozen rule must be applied to every reconstruction of the corrected derivative.

## Stage 5 gate

Stage 5 full training remains **HOLD** until the corrected nine-class derivatives are rebuilt, audited, assigned new fingerprints, and those fingerprints replace the original Stage 4 identities in the Stage 5 experiment matrix/protocol.


## Supersession record — final executed Stage 4.5 policy (14 December 2026)

**Current implementation status: the preliminary animal-only exception above is superseded.** The earlier policy text is preserved as historical decision context, but it is not the rule used to create the final H9-v2 derivatives.

The later final conservative freeze, documented in Stage4_5_conservative_adjudication_decision_2026-09-20.md, adopted one uniform annotation-only membership rule for both datasets and all three splits: exclude an image if it becomes empty after nine-class harmonization OR if it contains at least one critical unmatched source annotation under the frozen structural criterion (IoU ≥ 0.50 OR excluded-box containment ≥ 0.80). The final implementation did not retain the earlier Y-PPE Animal-only harmonized-empty exception.

The final executed freeze is recorded under workflow run 35536050231, head SHA eb87aa14dab07d7546e713c2d5eb68ef583f2d5a, artifact ID 10612876023, and artifact digest sha256:24b5851f8eef044e17d6804272db2965fed9737098718ed229d0e5a57028786f. It excluded 510 Y-PPE images (359 train, 103 validation, 48 test) and 36 Construction-PPE images (31 train, 2 validation, 3 test), and the final freeze reported zero harmonized-empty images in both derivatives. The final dataset fingerprints are Y-PPE-h9-v2 82c08766d5c5e50e93d41d21c4751fd686a3932ea6a8cb24ffd2838d9e30fba8 and Construction-PPE-h9-v2 59469299ba67355dbcb0e725851f73d244a7ad6e93522d44601be3c8323d3c14.

The final freeze is authoritative for the executed Stage 4.5 derivatives. The earlier Animal-only exception must not be used to reconstruct or describe the final v2 membership. The preliminary policy record does not document a separate empirical re-evaluation explaining the removal of that exception; this supersession note records the later executed rule without asserting an additional rationale that is not present in the evidence. The Stage 5 gate above records the historical gate state at the date of the preliminary policy and is not a statement of the current Stage 5 status.