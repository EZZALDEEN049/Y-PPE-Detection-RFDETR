# Stage 2 ↔ Stage 12E reconciliation, exclusion audit, and resume status
**Date:** 9 December 2026  
**Branch:** `revision/stage12`  
**Status:** Stage 12E archive recovered and inspected; manifest arithmetic verified; partial ND-to-clean-dataset crosswalk established; exact Y-PPE ND-to-SD/CD mapping remains unavailable; no labels, splits, models, or manuscript were changed.

## 1. Recovered archive and integrity
Retrieved the private Drive archive `Stage12E_PRIVATE_full_dataset_split_similarity_2026-12-09_v02.zip` from the restricted `Stage12_Annotation_Audit` folder.
- Size: 2,893,802 bytes.
- SHA-256: `e4b94571d47dafb2fb36aa8426210092bb0d045ea500a3a43493d6118ad93359`.
- ZIP integrity: opened successfully.
- Members: 21, including full image/label hash manifest, candidate component membership, all pHash pairs <=14, same-domain and cross-domain component summaries, test-relevant pair metrics, manual notes, exact-duplicate records, duplicate-annotation comparisons, 5 contact-sheet images, audit script, status JSON and aggregate tables.

The archive is a Stage 12E h9_v2 similarity bundle, not the original September Stage 2 ND bundle. It does not contain the historical Stage 2 ND pair-level CSV or ND contact sheets.

## 2. Stage 12E manifest integrity and component reconciliation
The archive status records 3,094 frozen images: Construction-PPE-h9-v2 1,316 and Y-PPE-h9-v2 1,778. All 3,094 image hashes and all 3,094 label hashes were reported verified against the frozen manifests.

Component membership independently read from `PRIVATE_candidate_component_membership.csv`:
- Same-domain: 27 components, 83 image records (Construction 70; Y-PPE 13).
- Cross-domain: 9 components, 32 image records.
- Four image records occur in both a same-domain and a cross-domain component:
  - Construction train `image676.jpg`: SD-06 and CD-06.
  - Construction train `image681.jpg`: SD-06 and CD-03.
  - Construction train `image690.jpg`: SD-06 and CD-03.
  - Construction val `image705.jpg`: SD-06 and CD-03.
- Therefore the unique image count across the strict 27+9 component sets is **111**, not 115 (83 + 32 - 4). This is an overlap reconciliation, not a change to component membership.
- The two test-risk extensions are not additive components. XTEST-01's seven Construction test frames overlap SD-01/SD-03 for five frames; two frames (`image884.jpg`, `image905.jpg`) are outside the 27 strict same-domain components. The Y-PPE training frame belongs to CD-02. XTEST-02 Construction test `image708.jpg` belongs to SD-22; its Y-PPE training counterpart is in CD-03.
- Do not add extension image counts to 27/9 component totals.

### Canonical cross-domain component ID crosswalk
The code-generated membership table is canonical. The legacy summary/contact-sheet labels differ for five two-image components:
| Canonical membership ID | Legacy summary/contact-sheet label |
|---|---|
| CD-01 | CD-01 |
| CD-02 | CD-02 |
| CD-03 | CD-03 |
| CD-04 | CD-04 |
| CD-05 | CD-07 |
| CD-06 | CD-09 |
| CD-07 | CD-05 |
| CD-08 | CD-06 |
| CD-09 | CD-08 |

Do not use the old sheet labels as canonical IDs for CD-05 through CD-09.

## 3. Historical Stage 2 ND ↔ current SD/CD mapping
### Construction-PPE
The historical Construction-PPE conservative correction manifest explicitly links ND IDs to excluded source filenames:
- 64 unique image exclusions (55 train, 9 val).
- 74 distinct ND pair IDs are represented in the manifest.
- ND015 and ND030 are absent because the historical visual adjudication marked them as the two false positives.
- Many ND IDs map to the same excluded image; the manifest has 64 unique file/split keys and no duplicate exclusion keys.
- These ND IDs can therefore be traced to the historical Construction-PPE correction decision and its named source image.

However, the 64 original Construction-PPE filenames do not occur in the current Stage 12E h9_v2 manifest/component membership under the same names. This prevents a deterministic filename-only crosswalk from historical Construction ND exclusions to current SD/CD membership. Do not infer that an absent name means no scene relationship; source-image hashes/provenance are needed for such a claim.

### Y-PPE
The Y-PPE v1 visual-adjudication report lists all 38 ND decisions but does not preserve the pair-to-filename mapping. The Y-PPE v2 correction manifest uses correction component IDs 1–24, not ND IDs. Consequently, an exact ND-to-current SD/CD mapping cannot be constructed from the currently recovered records. The ND contact sheets and pair-level manifest are still required.

### Scope reconciliation
Stage 2 used 64-bit horizontal dHash, Hamming radius 4, within-dataset comparisons and filename-derived source/video-prefix checks. Stage 12E used DCT pHash, ORB/SSIM and cross-domain comparisons. These methods and scopes differ; candidate/component IDs are not interchangeable. Stage 2 did not perform cross-dataset comparison, so CD-01–CD-09 are not retrospective Stage 2 results.

## 4. Exclusion-manifest audit
### Y-PPE v2
The correction manifest contains 65 rows: 26 retain references and 39 exclude decisions.
- 39/39 excluded file/split keys are unique; no duplicate exclusion key was found.
- Exclusions: 30 train and 9 validation; no test exclusions.
- Reason partition by unique excluded file: 21 confirmed visual-leakage rows (including three also tagged as video-group cases), 8 conservative uncertain source-family rows, and 10 video-group-only rows.
- The 10 video-group-only rows correspond to the three named source groups: Sapi-7, 43_MOV and RPReplay_Final1667001201_MP4. The three Sapi-7 overlap rows carry both visual-leakage and video-group tags and are counted once in the partition above.
- Locked test representatives remain in the manifest as retain records.

### Construction-PPE
The correction manifest contains 64 exclusion rows, all unique by split/file:
- Train: 55; validation: 9; test: 0.
- All 64 rows cite visually confirmed source-family leakage while preserving test.
- The evidence-pair field covers 74 distinct ND IDs; multiple ND pairs can implicate one source image, so 74 pair IDs must not be reported as 74 image exclusions.
- Orphan-label manifest: 10 unique train label files with no corresponding image.
- The clean closure records one exact duplicate annotation row removed.
- No duplicate image exclusion key was detected in either correction manifest.

These checks validate the internal arithmetic and key uniqueness of the committed manifests. They do not independently re-adjudicate the underlying images or prove source identity.

## 5. Unresolved cases and visual triage status
### Historical Y-PPE Stage 2
- 38 candidates: 21 visually judged leakage/same-source or temporal near-duplicates; 7 false positives; 10 uncertain product/source-family cases.
- The 10 uncertain cases are ND010, ND011, ND012, ND024, ND025, ND026, ND027, ND028, ND036 and ND037. They are mainly similar helmet product/color variants; the original contact sheets alone did not establish shared source provenance.
- The seven historical false positives are ND003, ND004, ND016, ND017, ND019, ND029 and ND034.
- Eight near-identical same-class box pairs were adjudicated as duplicate boxes; retain row A/remove row B. These are separate from the 316 raw exact duplicate rows.

### Stage 12E current h9_v2 triage
The current contact sheets were opened and visually inspected in this session. The archived AI-assisted triage remains provisional, not independent human adjudication:
- Within-domain: 21 high-priority, 4 medium/identity-uncertain, 2 low-priority likely false positives among 27 components.
- Cross-domain: CD-02 and CD-03 are critical test-risk extensions; CD-01, CD-04–CD-08 high priority; CD-09 medium.
- No leakage decision is confirmed solely from the AI-assisted screen. The high/medium groups require independent qualified human review and source/video/site/subject evidence.
- The two low-priority safety-eyewear components should remain frozen unless independent review confirms a shared source.

## 6. Reproduction/export status
The Roboflow project metadata was re-read. Version 1 is ready and is the augmentation-expanded export (4,875/468/234 images). Version 2 is the original non-augmented split (1,625/468/234). A fresh Version-1 YOLOv11 export request returned ready=true and a temporary export link. The ZIP bytes have **not** yet been downloaded or inspected in this step; therefore no new ND contact sheets/manifests have been regenerated.

The original September GitHub Actions artifacts remain expired (30-day retention). The three exact-SHA recovery branches still point to their historical source commits. No new workflow dispatch has been started because the connected GitHub action set has no workflow-dispatch write operation. The temporary export link is sensitive and is not recorded here.

## 7. Protocol and retraining decision
- Do not alter any frozen split or test identity based on the AI-assisted visual screen.
- Do not claim independent subject/scene generalization while the high/medium candidate groups remain unresolved.
- If qualified independent review and source metadata confirm train/test source-family overlap, define a group-wise holdout or a prespecified sensitivity analysis and rerun only the affected cross-domain evaluation. Preserve the original locked-test result as a separate, potentially source-dependent estimate; do not silently replace it.
- If the groups are not confirmed as shared source, retain the frozen split and document the adjudication evidence and uncertainty.
- Do not retrain merely because pHash/ORB/SSIM candidates exist. Retraining is conditional on a documented protocol amendment and confirmed change in admissible split membership or labels.
- No model training, inference, re-evaluation, label edit, split edit, model-weight change or manuscript edit was performed.

## 8. Remaining work
1. Obtain the original Stage 2 Y-PPE #3/#4 and Construction-PPE ZIPs by exact-SHA workflow dispatch, or acquire equivalent source exports and regenerate clearly labelled *reproduced* Stage 2 artifacts.
2. Restore the original ND pair-level manifests/contact sheets; recover Y-PPE ND filename mapping in particular.
3. Obtain independent human adjudication of all high/medium SD/CD components and both test-risk extensions, blinded to model performance where feasible.
4. Reconcile source/video/site/subject groups across datasets using image hashes and provenance, not filenames alone.
5. Freeze a group-wise protocol amendment before any split changes or retraining.
6. Update evidence register, response-to-reviewers mapping and manuscript only after the above evidence supports a specific claim or correction.


## 9. V06/V13 source-to-h9_v2 crosswalk and updated protocol gate
A separate 21–22 November source audit (softyyemen ALTAYYAR Version 3, Train/Valid only) supplies original Source IDs and pair metrics; it is not the missing September Stage 2 ND bundle. V13 contains 50 source-pair records (46 dHash candidates plus four named-site pairs), 7 high automated same-frame candidates, 43 non-high/unresolved, and no human source-family signoffs.

Read-only annotation-geometry matching across the Stage 5 frozen h9_v2 bundle established exact source-to-export correspondences for 10 Source IDs (maximum normalized coordinate deviation ≤0.00040). This resolves current SD-24 and SD-25 membership and maps current CD-01/CD-09 members. It also rejects a misleading filename-only match: the current Stage 5 Train `image_153` export maps to Source ID TtoQ, not V13's high-pair Source ID zDk. The zDk source geometry has no exact match in the 1,778-image Stage 5 Y-PPE label set. The TimePhoto Validation side maps to KyVA; the Train side 6Vo remains unmapped. Full details: [V06/V13 source crosswalk](STAGE2_V06_V13_TO_STAGE12E_EXACT_SOURCE_CROSSWALK_2026-12-09.md).

### Test exposure correction
The Stage12E archive contains **six** contact sheets. Its test-relevant table contains 107 pairs (69 within-domain, 38 cross-domain) involving 54 unique test images (37 Construction-PPE, 17 Y-PPE). All 23 test images in strict component membership are among these 54; 31 additional test images occur in broader retrieval pairs. The rooftop and fence test contact sheets were visually inspected as part of source-integrity triage. Test pixels were therefore accessed for source-similarity review; no model outputs or test-performance values were used. The test is not accurately described as untouched/blind. Record exposure as source-integrity review only.

The visual sheets show high-priority same-worker/scene candidates across train/test, particularly CD-02 rooftop (seven Construction test frames plus Construction/Y-PPE training frames) and CD-03 fence (Construction test image708 versus Y-PPE training image_158, pHash 8, SSIM 0.858075, 804 ORB matches/793 inliers). These remain source/scene candidates, not authenticated common video/worker IDs. Additional within-domain test-linked components occur in Construction and Y-PPE.

The current h9_v2 bundle also contains one byte/pixel-identical duplicate image pair within Y-PPE Train with differing two-boot box extents (matched IoUs 0.857 and 0.711; mean 0.7837). This is an intra-Train label-consistency issue, not cross-split leakage. Four cross-domain pHash-zero pairs have non-identical image hashes and annotation-scope differences: 49 matched same-class boxes, mean IoU 0.578, 32/49 IoU≥0.5, 11/49 IoU≥0.75. Do not automatically relabel.

Stage 2 Y-PPE Clean, Stage 2 Construction-PPE Clean and Stage 3 semantic harmonization remain PASS for their respective September derivative scopes. They do not establish source/scene independence for Stage 12E h9_v2. Current decision: protocol disclosure amendment required now for test source-integrity exposure and unresolved source/scene risk; no split or label changes and no retraining yet. If independent review confirms train/test source-group overlap, a prespecified group-wise amendment and affected-model retraining are required. If not confirmed, retain frozen splits and limit generalization claims. Detailed decision: [Stage12E source/scene and retraining gate](STAGE12E_SOURCE_SCENE_REVIEW_AND_RETRAINING_DECISION_2026-12-09.md).
