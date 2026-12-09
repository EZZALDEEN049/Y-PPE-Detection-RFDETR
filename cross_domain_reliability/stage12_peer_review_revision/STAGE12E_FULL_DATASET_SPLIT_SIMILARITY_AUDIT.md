# Stage 12E — Full-Dataset Split and Source Similarity Audit

Date: 2026-12-09  
Scope: all 3,094 images in the frozen `h9_v2` manifests, not only the 486-image semantic-review sample.

## Integrity verification
Both frozen dataset manifest SHA-256 values matched the recorded values. All 3,094 image files and all 3,094 label files matched their manifest SHA-256 values. The class-name maps are identical across the two datasets.

Dataset sizes: Construction-PPE 1,316 images (1,046 train / 132 validation / 138 test); Y-PPE 1,778 images (1,236 train / 356 validation / 186 test).

## Screening procedure
- Exact byte-level SHA-256 and decoded-pixel hashes.
- 64-bit DCT perceptual hashes computed for every image; all pairwise distances screened.
- Conservative candidate graph threshold: pHash Hamming distance ≤6. A broader ≤14 threshold was used for retrieval, not as a duplicate classifier.
- Test-relevant candidates were assessed with ORB feature matches (1,500 features, Hamming KNN, Lowe ratio 0.75, RANSAC homography threshold 5 px) and SSIM on 320×320 resized images.
- Candidate component contact sheets were visually screened with AI assistance. No independent human rater or source-video/subject metadata was available.

## Findings
1. **Exact duplicates:** one byte-identical and decoded-pixel-identical pair occurs within Y-PPE training. The two files have different label files; the two boots boxes have IoUs 0.857 and 0.711 after same-class matching. No byte-identical cross-domain pair was found.

2. **Within-domain split dependence:** at pHash distance ≤6, 27 multi-split components contain 83 images (Construction-PPE: 70 images in 21 components; Y-PPE: 13 images in six components). These components span train/validation/test. Visual screening indicates repeated workers, scenes, and frame-like sequences. The 83 images include 20 Construction-PPE test images and three Y-PPE test images.

3. **Cross-domain overlap:** 37 cross-domain candidate edges at pHash distance ≤6 form nine components containing 32 images. Four cross-domain pairs have pHash distance zero; three have SSIM ≥0.99 and one has SSIM 0.932. These are visually identical or near-identical images stored under different dataset names/splits. Their label files differ. Across 49 same-class Hungarian-matched boxes, mean IoU is 0.578; 32/49 have IoU ≥0.5 and 11/49 have IoU ≥0.75. One pair includes a `no_gloves` annotation in Y-PPE that is absent in the Construction-PPE annotation. These differences require annotation-protocol reconciliation; they do not by themselves establish which label is correct.

4. **Cross-domain test risk:** one high-similarity candidate links a Construction-PPE test image to a Y-PPE training image (pHash distance 8, SSIM 0.858, 804 ORB ratio-test matches, 793 RANSAC inliers). Visual review indicates the same worker and fence/background sequence. A separate rooftop sequence contains one Y-PPE training image, four related Construction-PPE training images, and seven visually related Construction-PPE test images. The repeated worker appearance and rooftop setting suggest source/scene dependence, although original video identity is not independently verified.

5. **Candidate volume:** 69 within-domain cross-split test-relevant pairs were retrieved at pHash distance ≤8; 38 cross-domain test-relevant pairs were retrieved at pHash distance ≤14. These are screening candidates, not 107 confirmed leaks.

## Scientific interpretation
The frozen image-level splits do not establish independence at the subject, scene, or original-source level. The candidate clusters create a material risk that some evaluation images share a person, setting, or capture sequence with training images. If the cross-domain experiment trains on Y-PPE and evaluates on Construction-PPE, the identified cross-domain source/scene overlaps may make the reported target-domain performance optimistic. Within-domain split dependence may also affect conventional held-out performance.

This is a material threat to strict independent-generalization claims and should be treated as a high-priority issue for R1.4/R2.6. The cross-domain annotation differences also support further review relevant to R1.2/R2.3.

## Required next action
Do not alter the frozen split or remove selected test images post hoc. Recover source/video/site identifiers, adjudicate candidate groups, define source/scene-grouped splits before training, and rerun the primary evaluation and paired statistics on a leakage-controlled holdout. If retraining cannot be completed, disclose the limitation and narrow the generalization claim. No causal claim or definitive leakage finding is made until source provenance and human review confirm the candidate groups.

## Limitations and status
pHash, ORB, and SSIM are screening methods; shared backgrounds can produce false positives. Visual review was AI-assisted, not independently blinded or human-validated. Source IDs, video timestamps, subject IDs, and capture-site metadata were unavailable. No model retraining, metric recalculation, label modification, split modification, or manuscript DOCX edit was performed.

Private pair-level identifiers, filenames, hash records, label comparisons, and contact sheets are retained in the restricted university Drive archive. The public repository contains only aggregate results and this sanitized report.

## Reconciliation with the earlier Stage 2 / Stage 4.5 PASS

The earlier Stage 2 closures dated 2026-09-20 remain recorded as PASS under their defined audit scope: zero exact cross-split byte/pixel duplicates and zero explicit video/source-prefix groups after the documented corrections. The Y-PPE closure also records seven residual dHash candidates adjudicated as non-leakage; the Construction-PPE closure records two residual dHash candidates adjudicated as false positives.

This new screen is **not the same test**: it uses DCT pHash, ORB and SSIM, includes cross-domain image comparisons, and looks for broader scene/subject similarity rather than only exact duplicates or explicit filename/source prefixes. Its candidates therefore must not be treated as automatic reversals of the earlier PASS or as confirmed leakage. Pair-by-pair reconciliation against the earlier dHash review is still pending because the historical workflow artifacts/contact sheets were not retrievable in the current repository/Drive readback. The current h9_v2 manifests also contain no original source-video, subject, site or project identifiers.

Accordingly, this report is a supplementary risk screen. It exposes a source/scene-independence question not settled by the earlier within-dataset exact-duplicate/source-prefix gates, especially for cross-domain train-to-test overlap. The prior PASS remains valid for its original scope; strict source/scene independence remains unproven until the new candidates are reconciled and independently adjudicated.

### Technical reconciliation with the original Stage 2 dHash implementation

The Stage 2 code uses a 64-bit horizontal dHash with Hamming radius 4 and runs candidate comparisons within each dataset. Re-running that exact dHash implementation on the current h9_v2 derivative produced eight within-dataset candidates: the same two Construction-PPE pairs explicitly named in the 2026-09-20 closure, plus six Y-PPE pairs in this later derivative. The supplementary DCT-pHash≤6 set contains 254 pairs and has **zero pair overlap** with those eight dHash candidates. Therefore the new DCT-pHash screen is not a re-labelling of the prior dHash candidate list; it is a different similarity measure and needs its own adjudication.

For the 37 cross-domain DCT-pHash≤6 edges, all had at least 286 ORB ratio-test matches and 174 RANSAC inliers; 34/37 had SSIM≥0.80 (median SSIM 0.862; median RANSAC inliers 711). This strengthens the case that the cross-domain candidates merit source review, while remaining short of proof of shared acquisition identity. The original Stage 2 audit script operates on one dataset at a time, so it did not perform this cross-domain pair comparison.
