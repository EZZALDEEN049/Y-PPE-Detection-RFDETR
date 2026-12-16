# Stage 14 — v07 working checkpoint (15 December 2026)

## Preservation status

This is a **working checkpoint**, not an author-approved or submission-ready release. Continue subsequent work from these exact v07 files. Do not overwrite this checkpoint or call it final.

Google Drive checkpoint folder:
https://drive.google.com/drive/folders/1te48_OQY8rG7pyxrB7SrWQ0Mwvznz2xF

## Preserved manuscript files

| Artifact | Google Drive |
|---|---|
| G06 Manuscript v07 — editable DOCX | https://docs.google.com/document/d/13GlMeuAu-s-H1S5HG_CFuzuRsccTe_ud/edit |
| G06 Manuscript v07 — PDF | https://drive.google.com/file/d/11quwHJtZsSO-nidrQMrkp5G2L-6q0Ck4/view |
| G06 Manuscript v07 — line-numbered PDF | https://drive.google.com/file/d/1Buj8bqtuQ1vMYtDVPSbArE2NTa9SW4_P/view |
| G07 Response v07 — editable DOCX | https://docs.google.com/document/d/1eJqvYUg20ZO2jS_mS2umORUOgbPf_5Bu/edit |
| G07 Response v07 — PDF | https://drive.google.com/file/d/1VzgmPSuEwOxQsnifgQfJPN9lRScNLQ-a/view |
| Supplementary Methods v07 — editable DOCX | https://docs.google.com/document/d/1KoeE0JdQLLOGQXMa7tjz7YG5r4fFkPJL/edit |
| Supplementary Methods v07 — PDF | https://drive.google.com/file/d/1NT7xiZUlJuLry84wz52Fh3CsiruG_oWw/view |

All six figure sources are also copied into this Drive folder in both PNG and PDF formats (12 files total).

## Integrity verification

- SHA-256 metadata for the seven uploaded document files was checked against the local checkpoint files.
- SHA-256 metadata for all twelve copied figure files was checked against the local figure sources.
- All 19 document/figure files matched the local manifest.
- Manifest: [STAGE14_V07_SHA256_MANIFEST_2026-12-15.json](./STAGE14_V07_SHA256_MANIFEST_2026-12-15.json)

## Open gates — must remain open until evidenced

1. Author approval of G06, G07, and Supplementary Methods v07.
2. Per author instruction, carry forward author identity/affiliation, funding, competing-interest, and CRediT declarations from the original manuscript. The AI declaration is newly added in G06 v07 (not inherited from the original submission); the author approved disclosure and confirmed that the author performed all visual inspection while ChatGPT assisted with selecting, sorting, and grouping image-review materials. The exact historical model/version was not retained.
3. Documentary confirmation of ethics/data/image permissions and image-reuse rights.
4. Recheck the current official Results in Engineering Guide for Authors.
5. Inspect the live Editorial Manager revision record and its actual file-type requirements.
6. Stage 14 Drive upload/readback is recorded complete for seven G06/G07/Supplementary DOCX/PDF artifacts and twelve figure-source files. Verify the live Editorial Manager file list and compiled submission PDF before resubmission.
7. Create a separate final release and a new final SHA-256 manifest only after all gates are closed.

7. Reconcile the GitHub G07 Markdown copy: it currently states lines 1–810, whereas the canonical Drive G06 line-numbered PDF and G07 PDF use lines 1–800.
8. Resolve remaining empirical reviewer items R2.2, R2.5, and R2.8 or retain explicit scope-limited dispositions with author approval.

**Administrative readiness label: 90% (provisional project-management estimate, not reviewer closure).**

**Do not resubmit from this checkpoint.** The due date recorded in the editor's decision email is 20 December 2026.


## Addendum — R2.2 architectural-scope amendment (16 December 2026)

A separate amendment record was created in the Stage 14 Google Drive checkpoint folder:

- [STAGE14_R2.2_ARCHITECTURAL_SCOPE_AMENDMENT_2026-12-16](https://docs.google.com/document/d/1djappe3Yj2qczwQ7yF2xpkW429tcXHY-dmlxu8pfubo/edit)

The amendment records the proposed replacement response to Reviewer 2, Comment R2.2, and the proposed manuscript insertions for §2 (Materials and Methods), §4.1 (Limitations), and §4.2 (Future Work). It explicitly states that the RF-DETR Small comparison was not completed and that architecture-independent degradation is not established.

**Important:** The original G06/G07 v07 files and their checksum manifest remain unchanged. The amendment is not yet integrated into the submission DOCX/PDF files. The next release must be separately versioned after integration, PDF regeneration, line-anchor verification, and author approval. Submission status remains HOLD.


## R2.2 integration update — 16 December 2026

The R2.2 amendment is integrated into separately versioned candidate files in the Stage 14 Drive folder. The original v07 files and SHA-256 manifest remain unchanged.

- G06 integrated manuscript DOCX: https://docs.google.com/document/d/1bQKzBr1IfseHGSOn8AUfqeqk5mFgmX9A/edit
- G07 integrated response DOCX: https://docs.google.com/document/d/1qe4qCl9557g9r50i44ssxDdvZGYGEzGQ/edit
- G07 response PDF: https://drive.google.com/file/d/1l955sf19qii9WhGDDiAlf9mNwE-CsYnp/view
- Detailed R2.2 amendment and integration record: https://github.com/EZZALDEEN049/Y-PPE-Detection-RFDETR/blob/revision/stage14/cross_domain_reliability/stage12_peer_review_revision/STAGE14_R2.2_ARCHITECTURAL_SCOPE_AMENDMENT_2026-12-16.md

Verified line anchors against the regenerated 30-page line-numbered manuscript candidate:
- §2.1, p. 4, lines 121–128.
- §4.1, p. 26, lines 638–644.
- §4.2, p. 27, lines 693–700.

The candidate DOCX retained 11 tables and 6 inline figures. G07 retains the original R2.2 reviewer comment and contains the replacement response and updated section/line anchors. R2.2 is textually integrated and its response anchors are verified, but the requested second-architecture experiment remains unfulfilled and is explicitly disclosed. Author approval and the other submission gates remain open. Status: HOLD; no final release or final checksum manifest has been created.


Candidate checksum record: [STAGE14_R2.2_CANDIDATE_SHA256_MANIFEST_2026-12-16.json](https://github.com/EZZALDEEN049/Y-PPE-Detection-RFDETR/blob/revision/stage14/cross_domain_reliability/stage12_peer_review_revision/STAGE14_R2.2_CANDIDATE_SHA256_MANIFEST_2026-12-16.json). This is a candidate integrity manifest only; it is not the final submission manifest and does not replace the preserved v07 manifest.
