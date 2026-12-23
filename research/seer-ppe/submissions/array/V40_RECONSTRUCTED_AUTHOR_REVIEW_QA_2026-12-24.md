# V40 reconstructed Array author-review package — QA and release decision

**Date:** 2026-12-24  
**Target:** Array (Elsevier)  
**Branch:** `research/v30-progressive-xai-2026-11-22`  
**Status:** AUTHOR REVIEW ONLY — NO-GO FOR SUBMISSION

## Recovery findings

The exact Array source snapshot is `research/seer-ppe/submissions/array/review/2026-12-22-fb90e99f/`, not the generic `research/seer-ppe/MANUSCRIPT_MASTER.md`.

V40 commits through `3077d2c42e4f646dce758b6d88cca5c8d0b30533` are present. The V40 package index reports an author-review ZIP with SHA-256 `9bcc534059eea853bc797bcf7f4c02263809e2b2d121d9fa5b1692ace05eff09` (5,216,327 bytes). That exact ZIP is not committed in the branch tree and was not available as an artifact in the inspected V40 workflow inventory. The V40 audit says it was built locally from the successful V39 artifact.

A separate reconstruction was therefore produced from the downloaded V39 Actions artifact (run `50944650046`, artifact `17500071631`) plus the documented V40 corrections. It is deliberately named `SEER_PPE_ARRAY_V40_RECONSTRUCTED_AUTHOR_REVIEW_2026-12-24.zip` to distinguish it from the reported original V40 ZIP.

## Reconstructed package

- Main manuscript: DOCX + PDF, 20 pages, 6 editable tables, 7 display equations, 4 figures.
- Supplement S1: DOCX + PDF, 8 pages, 3 editable tables, 10 figures.
- Supplement S2: DOCX + PDF, 7 pages, 9 editable tables, 1 display equation.
- Separate artwork: 14 PDFs (4 main + 10 supplementary).
- Submission support: Highlights, unsigned cover-letter draft, author metadata/declarations worksheet.
- Internal QA: source/version manifest, QA JSON, reconstruction report, SHA-256 manifest.
- V40 edits: P.O. Box 6169 postal address; CRediT Data curation role.
- ZIP integrity test: PASS.
- New inference/retraining/source-image review during reconstruction: NONE.

**Reconstructed ZIP SHA-256:** `660019fad6bb1ee5ccd43f8129505b5518552d74149dec22c2a0337597ee536a`  
**Reconstructed ZIP size:** approximately 5.1 MB.

The reconstructed archive is a separate local deliverable and is not claimed to be byte-identical to the original V40 ZIP. The binary archive was delivered to the author in the ChatGPT conversation; this Git commit records its provenance and QA, not the binary payload itself.

## V38-B evidence reconciliation

The previously attached V38-B offline signoff is superseded by later, committed authorization and execution records:

- One-time author approval: `V38_B_AUTHOR_ONE_TIME_EXECUTION_APPROVAL_2026-11-23.json`.
- Single-use execution lock: `V38_B_PAID_EXECUTION_ONE_TIME_LOCK_2026-11-23.json`.
- Actual hosted inference: GitHub Actions run [45085935253](https://github.com/EZZALDEEN049/Y-PPE-Detection-RFDETR/actions/runs/45085935253), completed successfully.
- Independent numeric audit: GitHub Actions run [45088345895](https://github.com/EZZALDEEN049/Y-PPE-Detection-RFDETR/actions/runs/45088345895), completed successfully.
- Archived actual result JSON: blob `aff9f7dc6c754e79d0af75a071a94bbba4338b6e`.
- Append-only attempt ledger: blob `da345028e9dadb0c185f939b9305c11b41909fe9`.
- Independent numeric summary: blob `f65cd9c0d91159fb47c1e73701ab7c97e8ecf006`.

Reconciled V38-B values: 24 Validation images; 48 frozen target detections; 4,984/4,984 successful model calls; 45 estimable cross-resolution targets and 3 ambiguous targets; mean target-level Spearman rho 0.648979; mean Kendall tau-b 0.519741; mean top-four overlap 66.6667%; image-balanced rho 0.650758; descriptive image-resampling interval 0.594957–0.704350; 264 valid deletion/insertion curves for 11 targets. These are development-exposed internal diagnostics, not external-site or worker-compliance validation.

## Open release gates

1. Author review of all AI-assisted material included in the submitted version; the current record says review was partial.
2. Array-specific human-data / ethics-policy applicability and any required institutional determination. No approval, exemption, waiver, research-specific consent, or guardian permission is asserted.
3. Source-specific image rights and permission scope for publication of derived outputs; raw photographs and source-identifying records remain excluded from public release.
4. Roboflow/cloud processing, retention and deletion terms.
5. Elsevier Declaration of Interests tool output generated and approved by the author.
6. Live Array transfer record, portal metadata, file inventory and publisher-generated PDF review.
7. Final author approval of the exact files and declarations.
8. Zenodo v2 remains unpublished/unverified; reference [24] remains v1 DOI `10.5281/zenodo.24489644`.

## Decision

**NO-GO FOR JOURNAL SUBMISSION.** The reconstructed package is suitable for author review only. Do not upload it to Array until the mandatory gates above are resolved and the exact final portal files are approved.
