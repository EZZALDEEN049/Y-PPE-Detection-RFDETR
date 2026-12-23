# V41 — Initial scientific, ethics, document-integrity and bibliography audit

**Date:** 2026-12-24  
**Target:** Array (Elsevier)  
**Branch:** `research/v30-progressive-xai-2026-11-22`  
**Input:** `SEER_PPE_ARRAY_V40_RECONSTRUCTED_AUTHOR_REVIEW_2026-12-24.zip`  
**Disposition:** V41 audit tranche completed; critical release blockers remain. No manuscript edits made.

## 1. Local package integrity and structure

- ZIP integrity test: PASS (35 entries).
- Internal SHA-256 manifest: 29 file hashes checked; zero missing/mismatch entries.
- Main manuscript: 20-page PDF; S1: 8-page PDF; S2: 7-page PDF.
- Main Word/PDF, S1 Word/PDF and S2 Word/PDF are present.
- Separate artwork: 14 PDF files.
- Main manuscript reference list: 24 entries, numbered [1]–[24].
- Abstract: 233 whitespace-delimited tokens after removing structured labels; 247 lexical tokens under a word-token regex. This counting-method variation should be reconciled with the journal's submission counter if a strict abstract cap is enforced.
- The delivered archive is a reconstruction from V39 artifact plus V40 corrections; it is not byte-identical to the V40 ZIP hash recorded in the V40 index.

## 2. Scientific claims checked against archived evidence

The manuscript's headline V38-B figures agree with the committed independent summary:
- 24 Validation images; 48 frozen target detections.
- 4,984 attempted and successful hosted calls.
- 45 estimable target maps; 3 ambiguous targets retained as non-estimable.
- Mean target-level Spearman rho 0.648979; Kendall tau-b 0.519741; top-four overlap 66.6667%.
- Image-balanced Spearman 0.650758; descriptive image-resampling interval 0.594957–0.704350.
- 264 valid deletion/insertion curves for 11 executed targets; one selected target blocked.
- Paired gray/blur comparison n=14; mean rho 0.694259 versus 0.481092.
- Manuscript retains the important caveats: development-exposed Validation data, no external-site inference, no causal-faithfulness proof, no worker-level compliance validation, and deletion-floor saturation in 10/11 targets.

No numeric change is recommended in this tranche.

## 3. Critical release blockers

### CRITICAL-1 — Human-participant / vulnerable-population ethics and consent

The manuscript itself records:
- no formal ethics approval identifier or documented institutional exemption/waiver in the materials reviewed;
- no separate research-specific informed consent;
- 31 annotations labelled `Child` across 22 images, without verified ages or distinct-person counts;
- guardian permissions unavailable where applicable;
- individuals reportedly agreed to photography at capture and organizations reportedly permitted research use, but the relevant documentary evidence is not in the package.

This cannot be closed by editing the declaration or assuming that retrospective computational analysis is exempt. Elsevier's human-research policy requires compliance with relevant law/institutional guidance and appropriate institutional committee approval; informed consent for research with human participants and legal-representative consent where applicable; and written permission for identifiable individual photographs used in publication. Its non-identifiable-image exception is limited to entirely anonymized images without identifying marks or accompanying identifying text; merely blurring faces/using eye bars is not sufficient where consent is otherwise required.

**Required evidence before GO:** written determination from the competent Taiz University ethics/research authority addressing the existing dataset and secondary computational analysis, including whether approval, exemption, waiver or consent requirements apply; and a documented, image/source-specific determination of whether any people are identifiable in the article's actual figures/supplements and what consent/permission is required. Do not invent an approval, waiver, consent, age, or guardian permission. If the authority cannot confirm lawful/ethical use for any subset, exclude that subset and re-evaluate the scientific denominators/results before submission.

### CRITICAL-2 — Incomplete human review of AI-assisted content

The manuscript explicitly says the author has reviewed only part, not all, AI-assisted material. Elsevier's policy requires human oversight, careful verification of generated content and references, and author responsibility; its sample declaration states that the author reviewed/edited the output and takes responsibility. This is not closed by changing the wording. The author must substantively review and accept all AI-assisted text, code-derived statements, figures/schematic and references actually included. Only then may the declaration be updated truthfully.

### CRITICAL-3 — Dataset archive / reproducibility mismatch

The manuscript states that the v1 Zenodo archive is the available numerical archive, but also states that the post hoc residual analysis in S2.13 has not been verified against v1 contents. Thus the cited archive has not been shown to contain all materials needed to reproduce the complete manuscript and S2. This is a concrete data-availability mismatch, not merely a formatting issue.

**Required evidence:** inspect the actual Zenodo v1 record and file inventory; map each reported analysis/figure/table to a deposited file and checksum. If S2.13 source data/code are absent, either deposit a rights-cleared reproducibility supplement as a new, verified version or accurately narrow the data-availability/reproducibility claim. Do not mint or cite a v2 DOI before publication and verification.

## 4. Major issues / pending checks

1. Source-specific rights and permission scope remain unverified for each third-party image and derived visual output. The manuscript's exclusion of raw photographs from public release does not by itself establish rights to publish derived images, crops, or overlays.
2. Roboflow/cloud processing terms, retention and deletion evidence remain absent.
3. Elsevier Declaration of Interests generated Word document is absent; the worksheet is not a substitute.
4. Bibliographic verification: the pinned source file `03_Internal/References_24.csv` marks references [1]–[23] as `Checked` with publisher/proceedings evidence URLs and correction notes; reference [24] is explicitly `Deferred | v1 only`. In this V41 tranche, web spot-checks independently matched title/metadata/DOI for RF-DETR ICLR 2026 [5], Selective Explanations NeurIPS 2024 [6], CA4PPE [7], work-at-height scene-graph PPE assessment [8], Vaghani Sentry–Judge [9], PPE ViT explainability [10], D-CRISP [17], Interpretable object detection via integrated heatmap/concept attribution/Sobol analysis [18], and Explainability Metrics for Object Detection Models [19]. The other [1]–[4], [11]–[16], and [20]–[23] entries remain marked checked in the pinned evidence CSV, but were not all independently re-opened in this tranche. Zenodo [24] remains unresolved and is the only entry explicitly deferred in that CSV.
5. Abstract word count is convention-dependent (233 whitespace tokens versus 247 lexical tokens after structured labels are removed); confirm the exact Array limit and the portal's counter before submission.
6. Verify all cross-references to figures/tables/supplements and each figure's source, rights and final physical dimensions in the final Word/PDF pair. No full manual content proof has been completed in this tranche.

## 5. Verified external policy/source anchors

- Elsevier Research Ethics policy: https://www.elsevier.com/about/policies-and-standards/research-ethics
- Array journal scope and article types: https://www.sciencedirect.com/science/journal/25900056
- Elsevier AI disclosure/human-oversight requirements are reflected in Elsevier journal Guide for Authors examples; the Array-specific current guide must be checked again at the final portal release.

## 6. Decision

**NO-GO FOR SUBMISSION remains mandatory.** The two first-priority author/institutional gates are (1) formal institutional ethics determination plus source-specific consent/rights disposition, and (2) the author's complete review of all AI-assisted content. The archive/reproducibility mismatch is a third critical release gate. No manuscript edits, data changes, image changes, inference calls, retraining or portal actions were performed in this audit tranche.


## Superseding clarification — V41-B (2026-12-24)
This initial report is superseded where its ethics and Zenodo statements are incomplete. The V42-C2-L1 record closed the manuscript ethics-disclosure drafting task at the author's direction; this is not institutional approval/exemption. Array's current human-studies policy still makes applicability/editorial acceptance a critical open gate. The prior author decision not to send a new institutional request must be preserved unless Array or an authorized institution requires a formal determination. In addition, V37 documents a 44-file Zenodo v2 candidate with 43/43 checksums and offline reproduction of S2.12/S2.13, but explicitly records that no draft was created and public release remains on hold. The current manuscript cites v1 and requires reconciliation only after v2 publication is actually verified. See `V41B_ARRAY_POLICY_AND_ZENODO_RECONCILIATION_2026-12-24.md` for the authoritative updated assessment.
