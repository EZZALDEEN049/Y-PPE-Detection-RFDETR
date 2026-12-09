# Stage 12E source/scene review, test exposure, and retraining gate
**Date:** 9 December 2026  
**Status:** source/scene risk remains unresolved; protocol disclosure amendment required; no retraining or split changes authorized at this stage.

## 1. Prior stage closures remain valid within their original scope
The September clean derivatives have documented passes:
- Y-PPE v2 Clean Stage 2: 1,595 Train / 459 Validation / 234 Test; 39 non-test image exclusions, 68 exact duplicate annotation rows and one near-box row removed; core and explicit source-group audit exit codes 0; critical issues 0.
- Construction-PPE Clean Stage 2: 1,077 Train / 134 Validation / 141 Test; 64 non-test image exclusions, 10 orphan labels and one exact duplicate row removed; core audit exit code 0; critical issues 0.
- Stage 3 semantic harmonization: closed before harmonized training; nine shared classes accepted under a normalized axis-aligned bounding-box ontology, with Y-PPE polygons converted deterministically. The negative-state classes remain visual PPE-negative states, not automatically normative workplace violations.

These PASS decisions apply to the documented September clean derivatives and their dHash/source-prefix audit scope. They are not a guarantee of source/scene independence for the later Stage 5 h9_v2 bundle or the Stage 12E cross-domain audit. The Stage 12E pHash/ORB/SSIM screen is a different method and includes cross-domain comparisons.

## 2. Stage 12E test-set exposure — verified
The private Stage12E archive contains **six** contact sheets (not five):
- `PRIVATE_construction_split_candidates.jpg`
- `PRIVATE_y_split_candidates.jpg`
- `PRIVATE_cross_domain_components.jpg`
- `PRIVATE_cross_domain_phash0_pairs.jpg`
- `PRIVATE_cross_domain_rooftop_test_cluster.jpg`
- `PRIVATE_cross_domain_fence_test_cluster.jpg`

The test-relevant pair table contains **107 rows**: 69 within-domain test pairs and 38 cross-domain test pairs. These rows involve **54 unique test images** (37 Construction-PPE and 17 Y-PPE). All 23 test images in strict SD/CD component membership also occur in this table; a further 31 test images occur in the broader retrieval table outside the strict component membership.

The rooftop and fence test contact sheets visibly include test images alongside Train/Validation or cross-domain training representatives. Thus the test pixels were accessed for source-integrity screening and visual triage. This was **not** model-performance review: no predictions, performance scores, or test-label-based model decisions were used in this audit. Nevertheless, the test set is no longer accurately described as untouched or blind to the research team. Record its exposure as `source_integrity_review_only`; do not describe it as a prospectively unseen image set.

## 3. Visual triage observations from the six contact sheets
These are visual source/scene-risk observations, not authenticated video IDs or signed human source-family verdicts.

### Within-domain Construction-PPE
- **SD-01 rooftop:** test images `image860`, `image934`, `image935`; Train images `image857`, `image861`, `image862`, `image863`, `image932`; Validation `image933`. The contact sheet shows a highly consistent rooftop worker, clothing/PPE and background across splits.
- **SD-02 rooftop:** test `image1076`; Train `image1077`, `image1080`, `image1084`, `image1086`; Validation `image1083`, `image1085`. Similar rooftop subject/scene.
- **SD-03 fence:** test `image1088`, `image1089`; Train `image1092`, `image515`; Validation `image1091`. The contact sheet shows the same fence setting and highly similar worker/pose sequence.
- Additional rooftop/site components SD-07–SD-11 and SD-13–SD-21 also include test images paired with Train/Validation examples. They require source/session review before claiming split independence.

### Cross-domain Construction-PPE ↔ Y-PPE
- **CD-02 rooftop plus test extension:** Y-PPE Train `Video1_182`, Construction Train `image889`–`image892`, and seven visually related Construction Test frames `image1088`, `image1089`, `image860`, `image884`, `image905`, `image934`, `image935`. The contact sheet shows a consistent orange hardhat, red reflective vest, black clothing, red boots and rooftop setting. This is the highest-priority cross-domain Train↔Test scene-overlap candidate. Exact source-video/worker identity remains unauthenticated.
- **CD-03 fence plus test extension:** Y-PPE Train `image_158`; Construction Train `image681`, `image690`; Construction Validation `image705`; Construction Test `image708`. The test pair `image708` ↔ `image_158` has pHash distance 8, SSIM 0.858075, 804 ORB ratio-test matches and 793 RANSAC inliers. The contact sheet shows the same fence setting and highly similar worker/PPE. This is a critical cross-domain Train↔Test review candidate, not yet a confirmed common source.
- **CD-01:** repeated worker/fence scene across both datasets, all Train. No test member in the strict component.
- **CD-04–CD-07:** four pHash-zero cross-domain pairs; none are byte-identical or decoded-pixel-identical. Their label files differ materially (see Section 5).
- **CD-08:** same fence/site worker scene across both Validation sets.
- **CD-09:** same fence/site worker scene across both Train sets.

### Y-PPE source-level components
- **SD-12:** test image `14` with Train images `13` and `15`; visually similar worker/site/rubble scene.
- **SD-23:** a Test/Validation same-domain candidate with matching sanitized filename family.
- **SD-24:** `20.jpg` Validation and `19.jpg` Train are source-ID/annotation-geometry mapped to the exact Stage 5 files. pHash distance 4; V13 SSIM 0.19662 and 234 ORB inliers. This is a cross-split source/scene candidate, not a same-frame finding.
- **SD-25:** the two `d3febe...` files are source-ID/annotation-geometry mapped to the exact Stage 5 files. pHash distance 6; V13 SSIM 0.90125 and 26 ORB inliers. Stronger same-image/derivative candidate, but not byte/pixel-identical.
- **SD-27:** Test/Validation safety-eyewear product images appear to be a lower-priority likely false-positive pair; retain the uncertainty until independent review.

## 4. Exact duplicates and annotation consistency inside the current h9_v2 bundle
The full manifest identifies one **byte-identical and decoded-pixel-identical** two-file group within Y-PPE Train:
- `men-legs-green-rubber-boots-gray-asphalt-road-street-rubber-_jpg.rf.70d0762d7ea133265d4448a4a6e8c1cb.jpg`
- `men-legs-green-rubber-boots-gray-asphalt-road-street-rubber-_jpg.rf.a426904626936b751c6be1b369ccf782.jpg`

Both label files contain two `boots` boxes, but their corresponding box IoUs are 0.857 and 0.711 (mean IoU 0.7837). The overlay review shows both label sets target the same two boots with different extents; neither should be silently selected as correct. This is an intra-Train duplicate-weight/label-consistency issue, not cross-split leakage. Preserve both originals; adjudicate against a frozen annotation rule, then remove one duplicate record or correct a derivative only through a documented decision and rerun the audit.

## 5. Cross-domain pHash-zero annotation-scope disagreement
Four cross-domain pairs have pHash distance zero, but none has equal image-byte or decoded-pixel hashes. Their label files also differ:
- Across 49 same-class Hungarian-matched boxes, mean IoU = 0.578; 32/49 have IoU ≥0.5 and 11/49 have IoU ≥0.75.
- One pair has a `no_gloves` annotation in Y-PPE but not Construction-PPE; other pairs differ in object counts and box extent.
- These are annotation-scope/geometry discrepancies requiring policy review, not automatic evidence that one dataset's boxes are wrong.
- Stage 3 accepted the nine class mappings at the target-type level; it did not establish identical annotation density or box extent. Retain the observed domain/annotation shift and avoid silent relabeling.

## 6. Protocol and retraining decision

### Required now
1. Amend the evaluation record to state that 54 test images were processed by source-similarity screening and test content appeared in source-integrity contact sheets. The test was not used for model-outcome selection.
2. Keep all frozen source archives and split identities unchanged until independent review is complete. Do not post hoc remove test images.
3. Obtain independent human adjudication, preferably blinded to model outcomes, for CD-02 rooftop, CD-03 fence, SD-01/SD-02/SD-03 and other high-priority test-linked groups, plus SD-24/SD-25 and the exact duplicate annotation group.
4. Seek source-video, capture-session, worker and site evidence where available. Filenames, pHash, ORB and SSIM alone do not authenticate identity.
5. Reconcile annotation policy for the four cross-domain pHash-zero pairs before claiming fully equivalent cross-domain ground truth.

### Conditional retraining rule
- **Do not retrain now solely because AI-assisted similarity candidates exist.**
- If independent review confirms Train/Validation members share a source/video/session/site group with Test, and the paper's estimand is source-/scene-disjoint cross-domain generalization, a group-wise protocol amendment is required. Preserve the test images, quarantine the confirmed lower-priority Train/Validation members, rebuild deterministic manifests, and retrain the affected models from scratch before re-evaluation.
- If the existing test cohort cannot be made source-disjoint without post hoc selection, obtain a new independently acquired external test cohort for a strict external-generalization claim. The current test may remain a previously exposed, source-integrity-screened internal benchmark.
- If the candidates are not confirmed as common source groups, retain the frozen splits, report the audit scope and residual uncertainty, and limit claims to the observed fixed-cohort results.
- If the exact duplicate Y-PPE Train group is corrected or deduplicated, rebuild the affected derivative and retrain models trained on the old derivative.
- No split, label, model, weight, inference or manuscript change is made by this decision note.

## 7. Final gate status
- Stage 2 Y-PPE Clean: PASS for its September clean derivative and defined dHash/source-prefix scope.
- Stage 2 Construction-PPE Clean: PASS for its September clean derivative and defined scope.
- Stage 3 nine-class semantic harmonization: PASS for its documented visual/geometry scope.
- Stage 12E source/scene independence: **NOT ESTABLISHED**; critical cross-domain Train↔Test candidates remain.
- Test-set status: **source-integrity review exposure only**; not an untouched/blind test.
- Retraining: **HOLD pending independent source-group adjudication and any protocol-approved data changes**.
