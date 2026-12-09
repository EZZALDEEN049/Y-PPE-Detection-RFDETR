# Stage 12E source/scene review, test exposure, and retraining gate
**Date:** 9 December 2026  
**Status:** source/scene risk remains unresolved; protocol disclosure amendment required; no retraining or split changes authorized at this stage.

## 1. Prior stage closures remain valid within their original scope
The September clean derivatives have documented passes:
- Y-PPE v2 Clean Stage 2: 1,595 Train / 459 Validation / 234 Test; 39 non-test image exclusions, 68 exact duplicate annotation rows and one near-box row removed; core and explicit source-group audit exit codes 0; critical issues 0.
- Construction-PPE Clean Stage 2: 1,077 Train / 134 Validation / 141 Test; 64 non-test image exclusions, 10 orphan labels and one exact duplicate row removed; core audit exit code 0; critical issues 0.
- Stage 3 semantic harmonization: closed before harmonized training; nine shared classes accepted under a normalized axis-aligned bounding-box ontology.

These PASS decisions apply to the documented September clean derivatives and their dHash/source-prefix audit scope. They do not guarantee source/scene independence for the later Stage 5 h9_v2 bundle or the Stage 12E cross-domain audit.

## 2. Stage 12E test-set exposure — verified
The private Stage12E archive contains six contact sheets. The test-relevant pair table contains 107 rows: 69 within-domain test pairs and 38 cross-domain test pairs. These rows involve 54 unique test images (37 Construction-PPE and 17 Y-PPE). All 23 test images in strict SD/CD component membership occur in this table; a further 31 test images occur in broader retrieval pairs.

Test pixels were accessed for source-integrity screening and visual triage. This was not model-performance review: no predictions, performance scores, or test-label-based model decisions were used. Nevertheless, the test set is not accurately described as untouched or blind to the research team. Record exposure as `source_integrity_review_only`.

## 3. Visual triage observations
These are visual source/scene-risk observations, not authenticated video IDs or signed human source-family verdicts.

### Within-domain Construction-PPE
- SD-01, SD-02 and SD-03 show highly consistent rooftop/fence worker and scene sequences spanning Train, Validation and Test.
- Additional high-priority test-linked groups occur in SD-05, SD-07–SD-17 and SD-20–SD-22.
- SD-18 and SD-19 remain medium-priority subject/site candidates.

### Cross-domain Construction-PPE ↔ Y-PPE
- **CD-02 rooftop plus test extension:** one Y-PPE Train reference, four Construction Train frames and seven visually related Construction Test frames. The contact sheet shows a consistent PPE-clad worker and rooftop setting. This is the highest-priority cross-domain Train↔Test scene-overlap candidate; exact source-video/worker identity remains unauthenticated.
- **CD-03 fence plus test extension:** Construction Train/Validation and Y-PPE Train members share a distinctive fence scene; a Construction Test member has pHash distance 8, SSIM 0.858075, 804 ORB ratio-test matches and 793 RANSAC inliers against a Y-PPE Train member. This is a critical cross-domain Train↔Test review candidate, not a confirmed common source.
- CD-01 is a cross-domain Train-only scene candidate.
- CD-04–CD-07 are four pHash-zero cross-domain pairs; none is byte-identical or decoded-pixel-identical.
- CD-08 is a Validation/Validation scene candidate; CD-09 is a Train/Train scene candidate.

### Y-PPE source-level components
- SD-12 and SD-23 are test-linked same-domain scene candidates.
- SD-24 is a Train/Validation source/scene candidate (current pHash distance 4; V13 SSIM 0.19662 and 234 ORB inliers).
- SD-25 is a stronger same-image/derivative candidate (current pHash distance 6; V13 SSIM 0.90125 and 26 ORB inliers), but not byte/pixel-identical.
- SD-26 and SD-27 remain lower-priority likely false positives pending independent review.

## 4. Exact duplicates and annotation consistency
The current h9_v2 bundle contains one byte-identical and decoded-pixel-identical two-file group within Y-PPE Train. Both label files contain two boots boxes, but corresponding box IoUs are 0.857 and 0.711 (mean 0.7837). The overlay review shows both label sets target the same two boots with different extents; neither should be silently selected as correct. This is an intra-Train duplicate-weight/label-consistency issue, not cross-split leakage.

Four cross-domain pHash-zero pairs have differing label files. Across 49 same-class Hungarian-matched boxes, mean IoU = 0.578; 32/49 have IoU ≥0.5 and 11/49 have IoU ≥0.75. One pair has a negative-state annotation in Y-PPE but not Construction-PPE; other pairs differ in object counts and box extent. These are annotation-scope/geometry discrepancies requiring policy review, not automatic evidence that one dataset's boxes are wrong.

## 5. Protocol and retraining decision

### Required now
1. Amend the evaluation record to state that 54 test images were processed by source-similarity screening and test content appeared in source-integrity contact sheets. The test was not used for model-outcome selection.
2. Keep all frozen source archives and split identities unchanged until independent review is complete. Do not post hoc remove test images.
3. Obtain independent human adjudication, preferably blinded to model outcomes, for CD-02 rooftop, CD-03 fence, SD-01/SD-02/SD-03 and other high-priority test-linked groups, plus SD-24/SD-25 and the exact duplicate annotation group.
4. Seek source-video, capture-session, worker and site evidence where available. Filenames, pHash, ORB and SSIM alone do not authenticate identity.
5. Reconcile annotation policy for the four cross-domain pHash-zero pairs before claiming fully equivalent cross-domain ground truth.

### Conditional retraining rule
- **Do not retrain now solely because AI-assisted similarity candidates exist.**
- If independent review confirms Train/Validation members share a source/video/session/site group with Test, and the paper's estimand is source-/scene-disjoint cross-domain generalization, a group-wise protocol amendment is required. Preserve the test images, quarantine the confirmed lower-priority Train/Validation members, rebuild deterministic manifests, and retrain affected models from scratch before re-evaluation.
- If the existing test cohort cannot be made source-disjoint without post hoc selection, obtain a new independently acquired external test cohort for a strict external-generalization claim. The current test may remain a previously exposed, source-integrity-screened internal benchmark.
- If the candidates are not confirmed as common source groups, retain the frozen splits, report the audit scope and residual uncertainty, and limit claims to the observed fixed-cohort results.
- If the exact duplicate Y-PPE Train group is corrected or deduplicated, rebuild the affected derivative and retrain models trained on the old derivative.

## 6. Final gate status
- Stage 2 Y-PPE Clean: PASS for its September clean derivative and defined dHash/source-prefix scope.
- Stage 2 Construction-PPE Clean: PASS for its September clean derivative and defined scope.
- Stage 3 nine-class semantic harmonization: PASS for its documented scope.
- Stage 12E source/scene independence: **NOT ESTABLISHED**; critical cross-domain Train↔Test candidates remain.
- Test-set status: **source-integrity review exposure only**; not an untouched/blind test.
- Retraining: **HOLD pending independent source-group adjudication and any protocol-approved data changes**.

Detailed sample-level identifiers, source IDs, filenames and annotation-geometry matches are retained only in the restricted Drive evidence record.
