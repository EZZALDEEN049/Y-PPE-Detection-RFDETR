# Stage 12E — Comprehensive Closeout Register and Verified Project Checkpoint

**Snapshot date:** 14 December 2026  
**Repository:** `EZZALDEEN049/Y-PPE-Detection-RFDETR`  
**Branch:** `revision/stage12`  
**Branch head at audit start:** `05c1ac80bf40fc7ff92eb1d1394278d8eb05ad6f`  
**Overall submission gate:** **HOLD — not approved for resubmission**  
**Purpose:** Preserve accumulated evidence, correct the project-status record, and control the remaining work through explicit evidence-based closure.

> This file is a project-management and evidence-control record. It is not manuscript text, a claim of journal acceptance, or proof that every reviewer request has been experimentally fulfilled. A task is not 100% complete merely because an earlier status note called it complete. Closure requires the relevant source artifact, a reproducible check or direct readback, and consistency with the current manuscript and response.

## 1. Controlling rules

1. Preserve historical records, frozen data, labels, splits, checkpoints, metrics, and original source fingerprints. Add dated addenda; do not silently rewrite history.
2. Do not replace the historical Construction-PPE source archive with the current upstream release. The original archive must be recovered and SHA-256 verified before any frozen Stage 4.5 reconstruction.
3. The existing author decision recorded in the master status remains **no new training or checkpoint continuation** unless the author explicitly changes that decision. No training, inference, threshold tuning, checkpoint reselection, label changes, split changes, or primary-metric recomputation is authorized by this checkpoint.
4. Keep experimental non-fulfilment separate from a scope-limited reviewer response. A transparent limitation is not an experiment and must never be described as one.
5. Distinguish: (a) reviewer-response disposition, (b) source/provenance recovery, (c) manuscript integration, and (d) final submission readiness.
6. A line/page anchor is valid only against the exact final rendered manuscript version being submitted.
7. Do not claim source-disjoint, blind/untouched test sets, independent second-rater validation, causal failure mechanisms, architecture-independent generalization, or operational safety effectiveness.

## 2. Verified repository baseline and key evidence

The branch head at the start of this audit was `05c1ac80bf40fc7ff92eb1d1394278d8eb05ad6f`. The following repository files were read from `revision/stage12`:

| File | Verified blob SHA | Current role |
|---|---|---|
| `cross_domain_reliability/stage12_peer_review_revision/REVISION_MASTER_STATUS_2026-12-10.md` | `5940a4edb63296133a234cdf75cd5dc7889042dd` | Historical master status; contains older entries that are superseded by later dated addenda |
| `cross_domain_reliability/stage12_peer_review_revision/STAGE12E_EVIDENCE_REGISTER.md` | `59e14c1cc4b2e8ee3b2862ecac606293517e43e6` | Accumulated evidence register through the 14 December reviewer audits |
| `cross_domain_reliability/stage12_peer_review_revision/STAGE12E_G07_POINT_BY_POINT_RESPONSE_2026-12-11.md` | `cde8157146adc237d3cb8520a5cc9703e905bcb7` | Markdown working response |
| `cross_domain_reliability/stage12_peer_review_revision/STAGE12E_G07_COMMENT_AUDIT_2026-12-11.md` | `76e7902cf3e97b47aa702c5d3bde4cabe0bf3d99` | Independent comment audit |
| `cross_domain_reliability/stage12_peer_review_revision/STAGE12E_G05_SCOPE_LIMITED_REBUTTAL_AND_OPEN_REQUESTS_2026-12-11.md` | Read during this audit; retain as G05 scope record | Scope-limited rebuttal and author decisions |
| `paper_draft/MANUSCRIPT_STAGE12_Q1_COMMITTEE_G06_INTEGRATED_2026-12-11.md` | `502859c93e678d2a61999585603b8cd3ba47e584` | G06 Markdown manuscript source |
| `submission/results_in_engineering/SUPPLEMENTARY_METHODS_G06_2026-12-11.md` | `bc8970049eb7b1327237603cdbb7911f2769ad17` | Supplementary Methods Markdown source |

### 2.1 Correction: current editable files exist in Google Drive

A targeted search of the institutional Google Drive account found and read the following current working files. Metadata and SHA-256 values were obtained from Drive; text extraction was performed for the DOCX/PDF contents.

| Artifact | Drive file ID | Size (bytes) | SHA-256 | Finding |
|---|---|---:|---|---|
| G06 editable manuscript v04, 14 Dec | `1dqeEb5JCl0qaTYZzxhbIXmyiJfRhW-Yp` | 1,358,824 | `fc71dad39e5ad0ec40cc5a853427fd2f2dbe4c8ac595ae7523c739e237a0f3cd` | Current editable working manuscript exists and was text-read |
| G07 response v04, 14 Dec | `1w154mX19IkiDYjztT-ewdB4iTV63YuQ6` | 20,492 | `c33bef7d203c386afa253af21fa526707624b2b5a3e6f547ea511394976cac7f` | Current editable response exists and was text-read |
| Supplementary Methods v04, 14 Dec | `18GD83WMYZdvJDQJ6ImuA-h_LwiPaEjuk` | 590,729 | `e443a8bfe7b13b863bcfb1fb9decf9f675d4da50aac5830452d8a52cff7a1599` | Current editable supplement exists and was text-read |
| G06 line-numbered PDF, v3, 11 Dec | `1sE8Bkp2du7dDvdtlzT9BPwILZhv79JPH` | 1,239,625 | `93af77d3d442b24a7bdd27b5485c71e4954894857490cc252cf902da022d3805` | Older line-numbered PDF, not v04 |
| G06 line-numbered DOCX, v3, 11 Dec | `1AE6ZK5hVgRAE9yErpDTcERHfvr6xHGPX` | 1,359,282 | `30f7555ff977912986047e00eb338d5cfd9b154307f382df997b6c630e89164b` | Older line-numbered editable file, not v04 |
| G07 final PDF, 11 Dec | `11wA31bzodDYdF_ldOugMcbNubTZUBvr8` | 124,268 | `c704f02462565c59c9f0a4abfa3f71bea27239556f8de5fcae6a2b35a414ae8f` | Older response PDF; not the 14 Dec v04 DOCX |

**Correction to earlier status notes:** the current editable G06, G07, and Supplementary Methods files are not missing. The exact historical revised-manuscript baseline previously sought (historical SHA-256 `0897a73d624e287c013280e282187a48d5c665e051801dcff44baac70a4a60c8`) was not recovered in the earlier search. The newly found G06 v04 is a current working revised manuscript, not proof that the historical submitted revised DOCX has been restored byte-for-byte.

### 2.2 Newly detected document-version mismatches — must be resolved before final QA

1. **G07 v04 anchors point to G06 v3.** The G07 v04 header explicitly states that its page/line anchors refer to the 29-page line-numbered G06 v3. The current editable G06 is v04 and is not the same text: direct normalized-text comparison found differences, including the Figure 1 caption and other revision content. The line-numbered G06 PDF currently found is dated 11 December and is v3. Therefore, the G07 page/line anchors are not yet certified against G06 v04. Re-render and line-number the approved G06 v04, then recheck every anchor in G07.
2. **Generative-AI declaration discrepancy.** The G06 Markdown source and the older G06 v3 Word/PDF include a “Declaration of generative AI and AI-assisted technologies” stating that ChatGPT supported manuscript organization, language editing, and consistency checking. The current G06 v04 DOCX text contains Funding, Competing interests, Author contributions, and Ethics/image-governance declarations, but the generative-AI declaration is absent from the extracted v04 text. Resolve this discrepancy against the actual use and current journal requirements; obtain author confirmation and ensure the final editable manuscript, PDF, and response are consistent. Do not silently broaden or narrow the disclosure.
3. **R1.3 critical literature synthesis.** G06 v04 §1.1 names and broadly describes both reviewer-suggested YOLOv10 studies, but the current paragraph does not report the specific findings needed for a substantive critical comparison (for example, the relevant acquisition-condition or performance findings). G07 v04 describes the papers' modalities/backbones and says the studies were critically discussed. This needs a content-level reconciliation. The ASCE study was previously verified from publisher metadata/abstract only; its full text was not available in that audit. Do not imply full-text verification.
4. **v04 PDF status.** The targeted Drive search found the older G06 v3 line-numbered PDF and the G06 v04 editable DOCX, but did not identify a corresponding G06 v04 line-numbered PDF or a v04 G07 response PDF. Treat both as outstanding deliverables until the exact files are found or regenerated and read back.

## 3. Reviewer comment register — 13 original items

The current G07 v04 response contains all 13 reviewer IDs. The classifications below describe the working response and independent evidence record; they do not mean that the editor has accepted the response or that all experimental requests were fulfilled.

| Reviewer item | Working disposition | Evidence-based qualification / remaining closure condition |
|---|---|---|
| R1.1 | Addressed by revised framing | Author approval and final G06 anchor verification remain |
| R1.2 | Addressed within available evidence and disclosed limitations | Row-level exclusion-manifest recovery remains a separate open provenance task; no full contextual/policy equivalence or independent second-rater agreement is claimed |
| R1.3 | Marked addressed in G07 v04; provisional in independent audit | Strengthen the critical comparison with study-specific findings; one suggested study was assessed from publisher abstract only; refresh anchors |
| R1.4 | Partially addressed | Persistent failures and plausible correlates documented; no primary causal mechanism or controlled intervention established |
| R1.5 | Addressed within stated conditional estimands | Exact page/line anchors must be checked against the final regenerated G06 |
| R2.1 | Addressed by revised framing and comparative positioning | Author approval and final anchor verification remain |
| R2.2 | Experimentally unfulfilled | No completed second-architecture held-out comparison; the documented RF-DETR S17 attempt is incomplete |
| R2.3 | Addressed within available evidence and disclosed limitations | Same residual provenance and semantic-equivalence limitations as R1.2 |
| R2.4 | Partially addressed | Image/object denominators and boundary-aware uncertainty added; sparse external support and site/scene dependence remain |
| R2.5 | Partially addressed | 640-versus-960 is inference-only sensitivity; the requested controlled training/data intervention remains unfulfilled |
| R2.6 | Partially addressed | Output-level failure corroborated; representation-level or causal learning-failure mechanism not established |
| R2.7 | Addressed at object-detection evaluation level | Operational false alarms, worker compliance, incidents, and alert latency were not measured |
| R2.8 | Partially addressed | Training recipe and best.pt sensitivity documented; standard-augmentation control remains unfulfilled; original subjective rationale for last.pt was not preserved |

**Count in the current working classification:** 7 marked addressed, 5 marked partially addressed, and 1 experimentally unfulfilled. This is a response-classification count only. It is not an overall project-completion percentage. R1.3 remains provisional pending a stronger manuscript-level critical synthesis.

## 4. G01–G10 closeout ledger

| Gate | Current evidence-based status | Required closure evidence |
|---|---|---|
| G01 — Evidence consolidation | PASS for targeted consolidation; not an exhaustive audit of every historical source | Keep source limitations and inaccessible historical material explicit; no claim of exhaustive review |
| G02 — Baseline/source recovery | Original Editorial Manager PDF baseline verified; exact historical revised DOCX not restored. Current editable G06 v04 has now been found | Confirm that G06 v04 is the approved active working source; retain the distinction from the historical baseline; freeze its checksum |
| G03 — Semantic/source audit | Administratively closed with explicit limitations | Preserve 486/486 image coverage, 180/180 completeness screens, author-attested single-curator review, 325/416 target-membership audit, and unresolved source/site/session authentication; no source-disjoint claim |
| G04 — Numerical evidence lock | COMPLETE | Preserve the frozen metrics and their distinct estimands; reopen only for a documented defect |
| G05 — Reviewer rebuttal preparation | Draft prepared; NOT author-approved | Author approval of scope-limited responses, last.pt methodological distinction, and all residual limitations |
| G06 — Manuscript integration | Current G06 Markdown and editable DOCX v04 exist; final integration is NOT certified | Reconcile Markdown and DOCX; address R1.3; resolve AI-declaration mismatch; confirm ethics/licensing/data-code statements; freeze final editable source |
| G07 — Point-by-point response | Current G07 Markdown and DOCX v04 exist; NOT final | Reconcile all 13 responses to the approved G06; regenerate all page/line anchors against final G06; author approval |
| G08 — Scientific/editorial QA | OPEN | Full manuscript/response/supplement consistency, equations, denominators, tables, figures, references/DOIs, declarations, AI disclosure, ethics/image rights, data/code links, journal instructions |
| G09 — Submission package | OPEN | Final approved editable manuscript and rendered PDF, response, supplement, figures, declarations, data/code statements, exact inventory, checksums |
| G10 — Journal resubmission | NOT PERFORMED | Author-approved package uploaded to Editorial Manager and actual submission confirmation retained |

## 5. Preserved completed evidence — do not repeat without a documented defect

### 5.1 Image and annotation audit

- Supplementary review packet: 486 unique images; exact coverage 486/486.
- Planned image-level completeness screen: 180/180.
- Structured AI-assisted target-membership table: 325/416 memberships assessed (213 compatible, 56 uncertain, 56 possible localization discrepancies); 91 were not assessed in that specific table.
- Fourteen final completeness screens: one possible negative omission, 11 with no clear negative omission, two uncertain.
- Candidate textually absent image–class labels: 31 across 25 images; these are not confirmed missing annotations or a prevalence estimate.
- Original author-performed image review and iterative annotation/bounding-box correction: completed as a single-curator process, author-attested.
- Independent second-rater ratings/inter-rater agreement: unavailable; do not claim them.
- Structural audit: 3,094 images and 18,985 retained objects; no exact duplicate annotation rows or opposite-state overlaps at IoU ≥ 0.50; one byte-identical Y-PPE training-image pair with differing boots-box geometry retained unchanged.
- Source-video, subject, site, and session identities are not authenticated. Test sets must not be described as source-disjoint, blind, or untouched.

### 5.2 Numerical and model evidence

- G04 numerical evidence lock is complete; fixed-point aggregate/class metrics, image-cluster bootstrap, six-mask archived AP sensitivity, finite-cohort source-mask bounds, archived threshold diagnostics, and inference-resolution sensitivity are recorded as distinct analyses.
- Primary results and the frozen six YOLO11m checkpoints are not to be recomputed or replaced merely to refresh wording.
- The 10,000-replicate safety-class image-cluster bootstrap is conditional on fixed models and observed images.
- The separate 2,000-replicate mAP50:95 image bootstrap was checked from archived outputs; 12/12 archive reconstructions had zero validator delta and the six percentile intervals matched the summary.
- The 100,000-draw 640-versus-960 paired image bootstrap is an inference-only sensitivity on 15 Y-PPE positive images; it is not a controlled training/data intervention.
- All six completed YOLO11m training runs have 100 epoch rows; best.pt sensitivity was completed for 12 held-out cells. The active detection augmentation probabilities were zero and the custom Albumentations list was empty.
- No completed RF-DETR/second-architecture held-out matrix is evidenced. The documented RF-DETR S17 attempt is incomplete (validation logs through epoch index 49; no final last_ema.pth or run_manifest_post).

## 6. Separate open provenance task — original Stage 4.5 exclusion manifests

This task must not be confused with the reviewer-response disposition for R1.2/R2.3.

- Historical workflow artifact `10612876023` expired; the original upload log records ZIP SHA-256 `24b5851f8eef044e17d6804272db2965fed9737098718ed229d0e5a57028786f`.
- Frozen Construction-PPE source archive expected by the pipeline: SHA-256 `bef8dcb599aa4e9d9f5e602cb6fa7143d3c84d7f6a0ff40463d7f2a4c2632ccc`, 178,415,813 bytes.
- Current upstream release asset is different: SHA-256 `e5817aa9c73f33e525d76ca6bc6af4e4eac9dcea9bcfef1cfd1a71c09fbc1232`, 647,666,037 bytes. It is not a substitute for the frozen historical source.
- GitHub Actions run `49110180506` (job `151067887307`) failed during Construction-PPE source download/root discovery. The workflow stopped before filtering; no row-level manifests and no recovery artifact were produced.
- Required original manifests: 510 Y-PPE exclusion rows and 36 Construction-PPE exclusion rows.
- Both connected Drive accounts were searched during the recovery attempt; no byte-identical archive was found in those searches.

**Closure rule:** recover the original archive or a byte-identical copy, verify SHA-256 and size before running the frozen workflow, then validate both manifest row counts, source IDs, and checksums. If the archive cannot be recovered, retain the limitation and do not fabricate or infer row-level records from aggregate counts.

## 7. Author decisions and disclosures still required

1. Confirm that the current G06 v04 DOCX is the active manuscript source for finalization.
2. Confirm that the AI-use declaration accurately reflects all uses of ChatGPT/AI-assisted tools in the research and manuscript workflow; reconcile its absence from G06 v04 DOCX.
3. Confirm acceptance of the disclosed fact that the exploratory AI-assisted screening record does not preserve the tool/model/version/developer. Do not infer these details.
4. Approve the scope-limited disposition of R2.2, the controlled training/data intervention component of R2.5, and the standard-augmentation control component of R2.8 as unfulfilled, unless the author explicitly authorizes and resources the missing experiments.
5. Confirm the methodological distinction for last.pt versus best.pt without presenting an undocumented subjective reason as a historical fact.
6. Confirm ethics/image-governance wording, any available institutional documentation, and licensing/redistribution basis for source imagery. Do not invent an ethics approval identifier or permission.
7. Confirm final repository release/commit, data/code availability links, and supplementary-file inventory.

## 8. Ordered closeout workflow

1. **Freeze source versions:** approve G06 v04 as the active editable source, compare it with the G06 Markdown, and record final checksums.
2. **Resolve manuscript content:** strengthen R1.3 with verified study-specific findings; reconcile the AI declaration; check ethics, licensing, data/code availability, and all limitations.
3. **Finalize supplementary material:** compare Supplementary Methods v04 against the approved G06 tables/figures and the evidence register; verify S1–S7, denominators, and cross-references.
4. **Render and line-number G06:** produce the final editable Word and PDF from the same approved source; record page count, line-numbering method, SHA-256, and file sizes.
5. **Rebuild G07 anchors:** map all 13 reviewer points to the exact final G06 pages/lines/tables/figures; remove any stale v3 anchor; independently spot-check every citation.
6. **G08 independent QA:** conduct scientific, statistical, numerical, citation, ethical, disclosure, graphical, language, and journal-format checks. Reopen a completed item only when a specific defect is evidenced.
7. **G05/G07 author approval:** obtain explicit approval of the final rebuttal and all scope-limited non-fulfilment statements.
8. **G09 package lock:** create a manifest of every submission file with exact name, format, size, SHA-256, and role; verify no stale or duplicate versions.
9. **G10 resubmission:** only after author approval; retain Editorial Manager confirmation and the exact uploaded-file inventory.
10. **Stage 4.5 recovery:** continue separately when the byte-identical original Construction-PPE archive becomes available; never block accurate disclosure by inventing a reconstruction.

## 9. Current decision

**The project is in active closeout, not submission-ready.** The response covers all 13 reviewer IDs, the main numerical evidence lock is complete, and the current editable G06/G07/supplement files have now been located. However, the final manuscript/response pair is not yet version-aligned: G07 v04 anchors to G06 v3, the v04 line-numbered PDF has not been identified, and the AI declaration differs between the Markdown/v3 and v04 DOCX. R1.3 also needs a stronger critical synthesis. The original row-level exclusion-manifest recovery remains open, and the experimental requests R2.2, R2.5 (controlled intervention), and R2.8 (standard-augmentation control) remain unfulfilled.

**No claim of 100% completion or resubmission readiness is authorized by this checkpoint.** The next safe action is to reconcile and freeze the G06 v04 source, not to train a new model or alter the frozen data.

## 10. Change log

- 2026-12-14: Created this comprehensive checkpoint after reading the current `revision/stage12` repository records, the G06/G07/supplement Markdown sources, and the current editable Drive v04 files. Corrected the earlier “editable files not found” status, recorded the G06 v3/v04 anchor mismatch, recorded the missing AI declaration in G06 v04 DOCX relative to the Markdown/v3 source, and downgraded R1.3 to provisional pending a stronger critical synthesis.


## 14 December 2026 — R1.3 and AI-disclosure patch prepared (not yet integrated)

A source-checked patch was added at `STAGE12E_G06_V04_R1.3_AND_AI_DISCLOSURE_PATCH_2026-12-14.md` (commit `ee2d6e795179a57c3ae307e8cc4235a9c6d2207f`). It contains:
- A proposed replacement for the brief YOLOv10 literature paragraph in G06 v04, including the reported AP50/mAP results from the ASCE abstract [30] and the full-text five-class and external-benchmark findings from Scientific Reports [31]. The ASCE full text was not accessed; only publisher abstract/metadata were used.
- Explicit caveats that the reported camera-stream difference in [30] is not itself a controlled transfer estimand; [31] reports a random 60/20/20 image split, external benchmark evaluation restricted to non-helmet, and no equivalence between non-shoes and the present no_boots class.
- Proposed Methods/Supplementary Methods/Limitations language to distinguish the 486-image packet, 180/180 completeness screen, 325/416 target-membership table, and 31 candidate label-absence cases, and to disclose that the AI screening tool/model/version/developer were not preserved.
- A proposed manuscript-preparation AI declaration, subject to author confirmation.

The official Elsevier generative-AI policy page was checked on 14 December 2026. It requires a separate manuscript-preparation declaration identifying the tool and purpose and confirming human review/accountability; it also says AI use within the research process should be described in Methods. This confirms that the omission of the declaration from G06 v04 and the missing model-level provenance for the exploratory visual screen require resolution, not silent omission.

**Status change:** R1.3 remains PROVISIONAL — patch drafted and source-checked, but not inserted into the G06 v04 Word file; G07 response and page/line anchors remain unchanged. AI declaration/Methods disclosure remain author-confirmation and integration gates. No G06/G07/supplement Word file was edited in this step. No training, inference, label/split changes, or primary-metric recomputation was performed.


## 14 December 2026 — G07 v04 to G06 v04 crosswalk completed

Created `STAGE12E_G07_V04_TO_G06_V04_SECTION_CROSSWALK_2026-12-14.md` (commit `a7ff6a892b2fe0fea63963d35eb6860d8c45abd2`). It maps all 13 reviewer items to the current G06 v04 sections, tables, figures, and supplementary sections. The section-level mapping is generally consistent; the audit isolates five cross-document blockers: (1) R1.3 is marked addressed in G07 although the current G06 v04 discussion is still high-level; (2) G07 discloses missing AI-screen tool/model/version/developer details but G06/Supplement v04 omit that provenance limitation; (3) G07 says 180/180 while G06/Supplement v04 do not state the explicit denominator; (4) the manuscript-preparation AI declaration is absent from G06 v04 DOCX; and (5) all G07 page/line anchors point to G06 v3, not v04.

The R1.3/AI disclosure patch is now at commit `9252208577f37f51dfd92c4f0b9b6942ed59aa9c`, including proposed G07 R1.3 response wording. It remains a patch only. No Word document or supplementary DOCX was edited. The 13-comment crosswalk is complete at section level; final page/line re-anchoring remains blocked until the author-approved G06 source is frozen and rendered.

**Current closeout decision:** G06 v04 remains the working editable source, but is not yet the submission-frozen source. G07 v04 remains a working response, not submission-locked. Submission gate remains HOLD. No new training, inference, checkpoint change, label/split change, or primary-metric recomputation was performed.


## 14 December 2026 — DOCX structural QA of v04 artifacts

Created `STAGE12E_G06_V04_STRUCTURAL_QA_2026-12-14.md` (commit `ca15f6ddc5998f22785a5d40c2546cb3654de5e3`). The exact G06 v04, Supplement v04, and G07 v04 DOCX packages were inspected. G06 contains 264 paragraphs, 11 non-empty tables, and six embedded inline images; Supplement contains 273 paragraphs and seven non-empty tables; G07 contains 246 paragraphs. No tracked changes, Word comments, or TODO/TBD placeholders were found. The tested main/supplement table pairs matched exactly: G06 Table 1 ↔ Supplementary Table S2, G06 Table 7 ↔ Supplementary Table S5, and G06 Table 11 ↔ Supplementary Table S7. No native Word line-numbering was found in the v04 files, so a separate line-numbered PDF must be generated after content freeze. Visual page-fit and figure/caption checks remain outstanding.

**Disposition:** DOCX structural QA PASS within its stated scope. It does not close scientific, statistical, reference/DOI, ethics, visual-layout, or submission QA. The previously identified content/version blockers remain. No Word file was modified.


## 14 December 2026 — targeted numerical QA of G06 Tables 8–10

Created `STAGE12E_G06_V04_TABLE9_TABLE10_NUMERICAL_QA_2026-12-14.md` (commit `3cb6931c0892058f0de62611202392f97d968b7b`). The 12 class-specific TP/FP/FN rows in G06 Table 8 sum exactly to the four pooled TP/FP/FN rows in Supplementary Table S6. All five pooled Table 9 metrics (micro recall, micro FNR, precision, F1, FPPI) recompute from those counts/seed-image denominators to the reported five decimal places; macro recall/FNR also match the three-class arithmetic means. All six Table 10 two-sided 95% Clopper–Pearson interval envelopes were independently recalculated across the feasible q values and match the displayed three-decimal bounds. This is a targeted pass only; it does not replace the archived bootstrap or raw prediction-source audits.


## 10. Integration outcome — 14 December 2026

The author approved the manuscript-preparation declaration wording on 14 December 2026. The proposed R1.3 synthesis and AI disclosures were integrated into new v05 artifacts:
- G06 editable DOCX: `RINENG-D-26-23702_G06_Editable_Manuscript_v05_2026-12-14.docx` (Drive ID `1xOEuEya_iRjTrHXUO7Oj0boWRiro364Q`).
- Supplementary Methods: `RINENG-D-26-23702_G06_Supplementary_Methods_v05_2026-12-14.docx` (Drive ID `1AIUboSg6I2M9-Ko6VngtQsLfflvDmCDH`).
- G07 response: `RINENG-D-26-23702_G07_Response_to_Reviewers_v05_2026-12-14.docx` (Drive ID `1Zr_AvMzMr1lS2ZM8x0KgiN7QtVpMbQXH`).
- Line-numbered G06 PDF: `RINENG-D-26-23702_G06_Manuscript_v05_LineNumbered.pdf` (Drive ID `1iz3AXiTuoBVLguRaFGxJv-rLUAwpumr0`).

The final line-numbered PDF has 28 A4 pages and continuous line numbering through line 793. G07 v05 now contains refreshed page/line anchors for all 13 reviewer items. See `STAGE12E_G07_V05_TO_G06_V05_LINE_ANCHOR_AUDIT_2026-12-14.md` (commit `722d120e2fb7056595562c4c34b59d714aba7d50`) for the complete crosswalk, source limitations, Drive links, and SHA-256 fingerprints.

The exploratory AI-assisted image-screening tool/model/version/developer remain unidentified in the archived record. This was disclosed as a limitation; no tool identity was invented or conflated with ChatGPT manuscript-preparation use. The explicit completeness denominator 180/180 and distinct 325/416 target-membership denominator are now present in the manuscript and supplement.

**Integration status:** G06 v05, Supplement v05, G07 v05, and line-numbered PDF are created, uploaded, and read back. This patch is no longer pending integration. The submission gate nevertheless remains HOLD because R2.2 additional architecture, the controlled intervention component of R2.5, and the standard-augmentation component of R2.8 remain experimentally unfulfilled, and the original row-level exclusion manifests remain unrecovered.
