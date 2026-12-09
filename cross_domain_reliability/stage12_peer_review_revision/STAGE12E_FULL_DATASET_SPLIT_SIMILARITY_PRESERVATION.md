# Stage 12E — Full-dataset split/source similarity audit preservation receipt

Date: 2026-12-09  
Branch: `revision/stage12`  
Project path: `cross_domain_reliability/stage12_peer_review_revision/`

## Saved public, sanitized artifacts

1. Full methods/findings report: [STAGE12E_FULL_DATASET_SPLIT_SIMILARITY_AUDIT.md](https://github.com/EZZALDEEN049/Y-PPE-Detection-RFDETR/blob/revision/stage12/cross_domain_reliability/stage12_peer_review_revision/STAGE12E_FULL_DATASET_SPLIT_SIMILARITY_AUDIT.md)
2. Machine-readable aggregate results: [evidence/STAGE12E_FULL_DATASET_SPLIT_SIMILARITY_AGGREGATE.csv](https://github.com/EZZALDEEN049/Y-PPE-Detection-RFDETR/blob/revision/stage12/cross_domain_reliability/stage12_peer_review_revision/evidence/STAGE12E_FULL_DATASET_SPLIT_SIMILARITY_AGGREGATE.csv)

The CSV was created in this preservation operation and fetched back from the same branch; its content matched the submitted content.

## Private evidence archive

- File: `Stage12E_PRIVATE_full_dataset_split_similarity_2026-12-09_v02.zip`
- Google Drive file ID: `1N87I93gCREKeKIPVWZR8gkWhuKC1jnX4`
- URL: https://drive.google.com/file/d/1N87I93gCREKeKIPVWZR8gkWhuKC1jnX4/view?usp=drivesdk
- Size: 2,893,802 bytes
- SHA-256: `e4b94571d47dafb2fb36aa8426210092bb0d045ea500a3a43493d6118ad93359`
- Parent: restricted `Stage12_Annotation_Audit` folder
- Sharing: `shared=false`; owner-only permission reported by Drive metadata
- Readback: Drive metadata returned the same size, SHA-256, parent folder and non-shared state.

Archive v02 supersedes the earlier v01 archive for the reconciliation addendum; retain v01 as historical evidence rather than deleting it.

## Audit scope and key aggregate findings

- All 3,094 images in the two frozen h9_v2 manifests were covered; all 3,094 image hashes and all 3,094 label hashes matched their manifests.
- Dataset sizes: Construction-PPE 1,316 (1,046 train / 132 validation / 138 test); Y-PPE 1,778 (1,236 train / 356 validation / 186 test).
- One exact duplicate pair within Y-PPE train; no byte-identical cross-domain pair.
- 27 within-domain multi-split pHash candidate components containing 83 images.
- Nine cross-domain components containing 32 images, with 37 candidate edges at pHash distance <=6.
- Four cross-domain pHash-zero pairs have differing annotation files.
- A high-similarity Construction-PPE test to Y-PPE train candidate and a separate rooftop scene sequence across partitions require source review.
- A rerun of the historical Stage 2 dHash method on the current derivative yielded eight candidates and zero pair overlap with the DCT-pHash<=6 candidate set. The two methods/gates are not interchangeable.

The exact aggregate metrics and method parameters are in the CSV and full report.

## Interpretation and limits

These are similarity/source-scene risk candidates, not confirmed leakage. Source-video, subject, site and project IDs are absent; the visual review was AI-assisted and not independently human-adjudicated. The new DCT-pHash/ORB/SSIM screen is supplementary to, not a reversal of, the earlier Stage 2 dHash/exact-duplicate/source-prefix PASS. Pair-level reconciliation to the historical Stage 2 review remains pending.

No labels, frozen splits, model settings, training runs, primary metrics, or manuscript DOCX were modified. No group-wise retraining or controlled re-evaluation is claimed complete.

## Next gate

Recover original source/video/site provenance and historical Stage 2 pair-level artifacts; independently adjudicate candidate groups; then define a prespecified group-wise holdout and rerun the relevant evaluation if feasible. If provenance cannot be recovered, retain the frozen results as historical image-level evaluation and narrow claims of source/scene-independent generalization.
