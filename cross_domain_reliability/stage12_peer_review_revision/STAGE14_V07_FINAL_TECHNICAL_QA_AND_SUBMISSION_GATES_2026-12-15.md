# Stage 14 — v07 technical QA and submission gates

**Date:** 15 December 2026  
**Branch:** `revision/stage14`  
**Base Stage 13 head:** `b0e83da691a5f090ddaf9ea2ad2621ca0dc6e125`  
**Manuscript:** RINENG-D-26-23702  
**Decision:** **HOLD — technical files prepared; author/legal/editorial gates remain open.**

## 1. v07 artifact fingerprints

The v07 files were created locally in the Stage 14 work area. These hashes are for those exact local files; do not infer that they have been uploaded to Google Drive or Editorial Manager.

| File | Bytes | SHA-256 |
|---|---:|---|
| G06 editable manuscript v07 DOCX | 1,360,898 | `08a671215c6f20f6fa30abe7c0a8e0b9ce70ba8b615158888a37d7a525ab3501` |
| G06 manuscript v07 rendered PDF | 1,154,337 | `27633e5af1013e3f0aff73c5706a0af7abc8d53371fb0d38d4a33b7f51c24086` |
| G06 v07 line-numbered PDF | 1,278,424 | `bc6689eb34fc54f6a9203333bdc3a3982a272523319ccaca9466c81c8baa8031` |
| G07 response v07 DOCX | 20,558 | `c90d00c93984aeec9bd63f5dde938549e14aa9c8de1980061e7d5ead08c231c9` |
| G07 response v07 PDF | 127,639 | `fbc0ecedd50e7acc930b64263f1141b8df1cdf9ccb2bbff8a802c0417f452ca0` |
| Supplementary Methods v07 DOCX | 591,313 | `d8960c015a421a8700e2e8aa54c1d88baec721b06c5aee80af9ced64d832cf29` |
| Supplementary Methods v07 PDF | 357,713 | `89f2ac55879739a660a43e8bb04f0bbe4ade3b43db725908754f187168ae8cef` |

## 2. Technical checks completed

- G06 v07 contains 267 paragraphs, 11 tables, and six embedded figures.
- Supplementary Methods v07 contains 273 paragraphs and seven tables.
- G07 v07 contains all 13 formal reviewer comments and 13 final page/line anchors.
- G06 v07 PDF: 30 pages. Line-numbered PDF: 30 pages; numbering is continuous 1–800. Table-cell contents are cited by table number/page and are not individually line-numbered.
- G07 v07 PDF: 11 pages. Supplementary Methods v07 PDF: 13 pages.
- No Word comments, tracked insertions/deletions, RTL/bidi formatting flags, TODO/TBD placeholders, or stale v05/28-page references were found in the final DOCX packages.
- No empty table cells were found.
- G06 Table 1 ↔ Supplementary Table S2, G06 Table 7 ↔ Supplementary Table S5, and G06 Table 11 ↔ Supplementary Table S7 match cell-by-cell after normalizing S2 and S5 headers.
- Six PNG figure sources and six vector PDF figure sources were read from Drive. PNG SHA-256 values match Drive metadata; all six PNGs are approximately 600 DPI. Each vector PDF is one page, contains embedded vector drawing objects, and its SHA-256 matches Drive metadata.
- The disclosure now states that ChatGPT assisted only with selecting, sorting, and grouping image-review materials; the author personally performed the visual inspection and all image-content/annotation judgments. The historical ChatGPT model/version was not retained. This disclosure does not claim independent second-rater adjudication.

## 3. Elsevier policy and Editorial Manager preparation

The current Elsevier generative-AI policy was checked on 15 December 2026. It requires a separate AI declaration for manuscript-preparation use and, when AI is part of research methods, a reproducible Methods description including tool/model/version and developer where applicable. The manuscript now distinguishes manuscript-preparation use from the limited image-review organization activity and discloses that the exact historical model/version is unavailable. The policy does not remove the need for author accountability or rights clearance.

The current Elsevier Editorial Manager revision guidance was checked. It directs authors to follow the journal's Guide for Authors, review previous file versions, upload the new revision files, choose the journal-configured item types, and verify the final file list. The journal-specific Results in Engineering Guide for Authors and the live Editorial Manager configuration were not verified in this session; do not infer item-type requirements from generic Elsevier guidance alone.

## 4. Figure and supplementary inventory

- Six PNG figure files and six matching vector PDF files are present in Drive and their fingerprints have been checked.
- The Supplementary Methods v07 PDF and editable DOCX were generated and checked locally.
- The exact final Stage 14 files and all 12 figure source files still require upload/readback into a dedicated Stage 14 Drive folder and inclusion in the live Editorial Manager file inventory. Existing Stage 13 folder is not evidence of Stage 14 upload.
- No Editorial Manager upload or compiled submission PDF approval has been performed.

## 5. Author-controlled and legal/ethics gates — not closed

| Gate | Status | Why it cannot be closed by technical QA |
|---|---|---|
| Author approval of G06 v07, G07 v07, Supplement v07 | **Pending** | Only the corresponding author can approve the final scientific text and agree to submission. |
| Approval of scope-limited responses to R2.2/R2.5/R2.8 | **Pending** | The three experiments remain unperformed; author must approve the decision to submit with explicit limitations rather than run the experiments. |
| Funding statement | **Author confirmation required** | Current text says no external funding; verify against actual funding/support. |
| Competing interests | **Author confirmation required** | Current declaration requires author confirmation. |
| CRediT contributions | **Author confirmation required** | The author must verify the roles accurately reflect actual contributions. |
| Ethics/consent/institutional approval | **Unverified** | The available source documentation states alignment with Taiz University guidelines but gives no formal approval/waiver identifier. No approval is inferred. |
| Primary-image redistribution rights | **Unverified** | A public CC BY 4.0 platform label is recorded for Y-PPE, but no separate documented institutional/third-party authorization for redistribution of primary field images was found. Construction-PPE is cited as AGPL-3.0; confirm the dataset's precise license and obligations from the original release record before redistribution. |
| Original row-level exclusion manifests | **Unrecovered** | Expired workflow artifact; do not claim recovery. |
| Live journal-specific Guide for Authors | **Not verified** | Exact current requirements must be checked at the journal page. |
| Live Editorial Manager item types and final file list | **Not verified** | Requires author login and review of the live revision record. |
| Final immutable release/tag | **Not created** | Freeze only after approval, legal/ethics verification, and upload inventory check. |

## 6. Empirical reviewer requests remain disclosed

- R2.2 additional detector architecture: experimentally unfulfilled.
- R2.5 controlled training/data intervention: experimentally unfulfilled; 640-vs-960 is inference-only sensitivity.
- R2.8 standard-augmentation training control: experimentally unfulfilled; best.pt sensitivity does not substitute for augmentation control.
- R1.4/R2.6 causal learning-failure mechanism: not established.
- R2.4 sparse positive test support: partially addressed; limited support remains.
- Operational field validation, site/source independence, and independent second-rater agreement: not established.

## 7. Next controlled actions

1. Upload the exact v07 DOCX/PDF files and all 12 figure sources to a new Stage 14 Drive folder; read back metadata and SHA-256.
2. Check the current Results in Engineering Guide for Authors and the live Editorial Manager item-type list.
3. Obtain the corresponding author's explicit approval of the exact v07 artifacts and scope-limited reviewer dispositions.
4. Obtain/verify documentary evidence for ethics/waiver/consent as applicable and permissions/licensing for the image sources.
5. Verify funding, competing-interest, CRediT, data/code links, and supplementary-file metadata.
6. Only then freeze the exact package, create an immutable Git tag/release, and proceed with the author-controlled Editorial Manager revision.

**No unconditional resubmission is authorized by this record.**


---

## 8. 15 December 2026 addendum — declaration carry-forward and readiness

The corresponding author has confirmed that unchanged author, funding, competing-interest, CRediT, data/code and baseline AI declarations are carried forward from the original submitted manuscript; they are not reopened solely because this is a peer-review revision. See [Stage 14 v07 declaration carry-forward and readiness addendum](STAGE14_V07_AUTHOR_DECLARATION_CARRYFORWARD_AND_90P_READINESS_2026-12-15.md).

**Important AI-disclosure correction:** the original submitted manuscript's AI disclosure is broader than image-review organization alone. It covers English-language/manuscript editing and organization, citation-consistency checks, drafting/refining Python analysis and figure-preparation code, plotting and explanatory-diagram planning. The author additionally confirmed that ChatGPT assisted in selecting, sorting and grouping image-review materials, while the author personally performed all visual inspection and annotation/image-content judgments. The revised disclosure must preserve the baseline scope and include this factual image-review detail; it must not imply AI adjudication or second-rater review. The historical model/version was not retained and must not be invented.

The ethics wording is carried forward, but the absence of a formal approval identifier remains explicit; this does not prove an approval/waiver or image redistribution rights. Experimental gaps R2.2, R2.5 and R2.8, unresolved causal mechanisms R1.4/R2.6, sparse support R2.4, rights verification, journal-specific requirements, file upload/readback and approval of the exact final artifacts remain open.

**Author-requested readiness label: 90% (provisional project-management estimate only).** It is not a measured percentage of reviewer-comment closure or experimental/legal/journal compliance. Unconditional resubmission remains on HOLD.


---

## 9. 15 December 2026 crosswalk audit — corrections to earlier QA statements

### 9.1 Drive checkpoint upload status

The Stage 14 Drive folder was reopened. Its listing contains the seven G06/G07/Supplementary v07 DOCX/PDF artifacts and all twelve figure-source files. The checkpoint index and SHA-256 manifest state that the 19 document/figure artifacts were uploaded and that Drive metadata hashes matched the local package. This supersedes the earlier statement in §4 that these artifacts still required upload/readback. The live Editorial Manager revision record and its final file inventory remain unverified; no Editorial Manager upload or compiled submission approval is recorded.

### 9.2 Line-number crosswalk discrepancy — must be resolved before final release

The actual Drive G06 v07 line-numbered PDF ends at line **800**. The corresponding Drive G07 v07 PDF explicitly states continuous numbering 1–800 and uses anchors such as References [30]–[31], page 30, lines 796–800. However, the GitHub Markdown file `STAGE14_G07_POINT_BY_POINT_RESPONSE_V07_2026-12-15.md` states lines 1–810 and contains different page/line anchors (for example, References [30]–[31] at lines 806–810). It is not synchronized with the current Drive G06/G07 v07 package. Do not use that Markdown file as the final response source until it is reconciled to the 800-line PDF and checked against the actual DOCX/PDF package.

### 9.3 R2.2 — newly observed partial RF-DETR resume; still unfulfilled

A fresh Drive readback of the canonical `Y_RFDETR_s17` folder found a pre-resume record dated 9 December 2026 with status `resume_starting`, checkpoint epoch 48, global step 3822, saved PyTorch `2.11.0+cu130`, and current PyTorch `2.14.1+cu130`; the pre-resume record states `test_evaluation_performed=false`. The current `metrics.csv` contains rows through epoch index 53, with validation rows through epoch index 52. The earlier R2.2 audit statement that the maximum logged epoch index was 49 is therefore stale and is corrected by the R2.2 audit addendum. No `run_manifest_post.json`, final `last_ema.pth`, completed 100-epoch run, or held-out RF-DETR evaluation artifact was found in the canonical folder. This is partial resumed training with runtime drift, not a completed second-architecture comparison. R2.2 remains experimentally unfulfilled.

### 9.4 AI disclosure provenance correction

The original submitted G06 editable DOCX and PDF were reopened; neither contains a ChatGPT/generative-AI declaration. The G06 v07 declaration is newly added during revision, not inherited from the original submission. The author's confirmation that visual inspection and annotation judgments were performed personally, while ChatGPT assisted with selecting/sorting/grouping image-review materials, is retained. The current G06 v07 declaration also lists literature organization/synthesis, manuscript organization/drafting, language editing, and consistency checking. The earlier assertion that the original submission contained a broader Python/Matplotlib AI disclosure was incorrect and is superseded by the corrected declaration addendum. Do not add code/analysis/figure-generation use unless confirmed as actual use in this study.

**Submission remains HOLD.** The reviewer crosswalk and all residuals are recorded in `STAGE14_V07_REVIEWER_COMMENT_TO_EVIDENCE_CROSSWALK_2026-12-15.md`.
