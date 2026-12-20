# V36-A — Manuscript scope and internal-consistency audit
Date: 2026-12-21
Source inspected: `research/seer-ppe/MANUSCRIPT_MASTER.md` at branch `research/v30-progressive-xai-2026-11-22`, SHA `a5080d5a33df310e985f72f84a0f7f3fac07932f`.
Scope: read-only audit of the canonical Markdown manuscript. No scientific data, model, annotations, images, or manuscript source were modified.

## Executive decision
**NOT SUBMISSION-READY.** The manuscript contains a coherent, evidence-bounded image-level detection and perturbation-sensitivity study with quantitative results, but several material consistency and submission gates remain. No percentage-complete score is assigned because a percentage would conceal unresolved critical gates.

## What the manuscript actually studies
The manuscript's abstract, Introduction, Methods §§3.5–3.11, Results §§4.20–4.28, Discussion §§5.1–5.13 and Conclusion consistently support this bounded scope:
1. Current-reference image-level detection performance of the unchanged 17-class RF-DETR Small detector on 459 original-source Validation images.
2. Target-specific black-box perturbation response, including deletion/insertion and progressive grid occlusion at 8×8 and 4×4.
3. Descriptive spatial rank agreement between resolution-specific sensitivity maps.
4. Exploratory A5/A6 target-selection/routing behavior under matched explanation-call budgets, without a demonstrated policy winner or worker-review efficacy.

The manuscript explicitly does not measure worker-level PPE compliance, Person–PPE association accuracy, causal explanation faithfulness, independent-site generalization, actual human-review efficacy, physical energy consumption, or safety outcomes.

## Verified manuscript figures and outcomes (transcribed, not recomputed in this audit)
- 459 original-source Validation images; 3,471 annotated objects.
- TP=3,297; FP=806; FN=174.
- Micro precision=0.803558; recall=0.949870; F1=0.870610.
- M1/M2 sensitivity cohort F1 values=0.870064/0.868157.
- Ten frozen target instances from eight development-exposed images.
- Mean spatial Spearman rho=0.5416; Kendall tau-b=0.4239; mean top-four overlap=65%, with one target at zero overlap.
- The abstract reports A5/A6 deletion/insertion AUCs 0.4963/0.9442 and 0.3972/0.8714 respectively, and expressly notes that a deterministic random ordering frequently matched or exceeded saliency and no policy superiority is inferred.

These values were read from the canonical manuscript and are not independently recalculated here.

## Critical and major findings

### CRITICAL-01 — Ethics statement is not reconciled with the current author decision
Manuscript §6 still says that an institutional ethics determination and participant-consent basis must be confirmed before submission and implies that identifiable imagery may need exclusion/anonymization if clearance cannot be documented. The current project decision recorded in the continuation context is to close the manuscript ethics disclosure using the approach already agreed for the earlier Y-PPE paper, without asserting a formal approval, waiver or exemption that has not been documented.

**Required correction:** replace the stale "author confirmation required before submission" paragraph with the exact previously agreed ethics wording from the first paper and preserve truthful boundaries. Do not invent an IRB number, approval, waiver, or consent. The exact earlier paper statement must be located and copied/reconciled before editing; it is not reproduced in the current canonical manuscript.

### CRITICAL-02 — Stage12E findings must not be inserted as if they were a Y-PPE-only result
The verified Stage12E archive covers 3,094 records across Construction-PPE (1,316) and Y-PPE (1,778), whereas the SEER-PPE manuscript's corpus description refers to the 2,327-image original Y-PPE corpus and a 2,288-image Clean17 derivative. Stage12E's cross-domain candidates include Construction-PPE Test versus Y-PPE Train. Until the manuscript's frozen 2,327/2,288/459 image identities are joined to the Stage12E manifest by stable IDs and hashes, these cross-domain risk findings cannot be treated as findings about the manuscript's evaluated Y-PPE Validation cohort.

**Required correction:** keep Stage12E as a separate audit and do not change manuscript metrics or assert contamination. Add only a scoped limitation if the manifest crosswalk proves relevance to the evaluated cohort.

### MAJOR-01 — Claimed selective routing contribution exceeds the strength of the measured comparison
The Introduction describes selective A5/A6-style prioritization as a study contribution. Methods §3.7 and Discussion §§5.7/5.10 properly disclose shared targets, target-composition differences, and no superiority. The Abstract does not explain the actual scope/limits of A5/A6 routing as clearly as the Discussion.

**Required correction:** consistently frame A5/A6 as exploratory target-selection proposals / matched-call-budget routing analysis. Avoid claiming a validated selective explanation policy, improved safety, or routing superiority. Consider making perturbation-sensitivity characterization and resolution agreement the central contributions, with routing as exploratory.

### MAJOR-02 — Inconsistent use of the term "explanation"
The manuscript correctly warns that perturbation maps are model-response sensitivity rather than externally validated causal explanations, but several headings/phrases still use "explanation" without the qualifier.

**Required correction:** standardize terminology to "perturbation-based sensitivity map", "model-response map", or "candidate attribution" where the evidence does not establish explanation faithfulness. Retain "explainability/XAI" as the broad research context, not as a claim of validated explanation quality.

### MAJOR-03 — Statistical uncertainty and dependence
The manuscript reports aggregate metrics and descriptive target-level averages. The ten targets come from eight development-exposed images; two images contribute multiple targets, and grid cells within targets are spatially dependent. The limitations acknowledge this, but the Abstract could better signal the small, development-exposed XAI sample.

**Required correction:** retain descriptive statistics; do not calculate inferential p-values or confidence intervals by treating targets/cells as independent. Explicitly identify the XAI sample size and development exposure in the Abstract or Results summary.

### MAJOR-04 — Reference metadata unresolved
The manuscript itself flags the two eSmarTA 2026 author lists/orderings as transcribed from secondary indexes, not verified against final IEEE records or published PDFs.

**Required correction:** retrieve the exact final proceedings metadata or the author's published PDFs and reconcile author names, order, title, pages, DOI and year. Do not submit with the current caveat unresolved.

### MAJOR-05 — Supplementary material referenced but not verified as a final package
The manuscript states that source-lineage/Person–PPE contracts, audit appendices and ten target-specific maps are in a separate Supplementary Material file. This audit did not verify a single canonical, journal-ready supplementary package or cross-check its figure numbering/captions.

**Required correction:** build a manifest of all supplementary files; confirm S1–S10, Figure 1, tables, data/code availability and references all resolve and agree with the manuscript.

### MAJOR-06 — Reproducibility and output-version status
The latest start-here file references DOCX v0.27 as an export requested and says the CI job must be checked before use. It does not establish that v0.27 is the final journal-ready document. The canonical Markdown currently has extensive cumulative/historical material and needs a final journal-length structure review.

**Required correction:** generate a fresh DOCX/PDF only after source corrections, inspect rendered pages, equations, tables, figure placements, captions and references; verify the CI artifact and archive hashes.

## Editorial and disclosure gates
1. Confirm funding, competing interests, author contributions, acknowledgements, and data/code availability statements.
2. Confirm whether identifiable people appear in any main/supplementary figure and what image anonymization/publication permissions apply.
3. Separate rights to author's original photographs from third-party images, annotations, model weights and hosted platform terms. A self-attestation alone is not documentary evidence for third-party rights.
4. Verify the exact target-journal article type, word/figure/table limits, reference style, graphical abstract/highlights and declarations using the current official guide before packaging.
5. Confirm all author affiliations, corresponding author details and ORCID fields.

## Stage12E artifact recovery — separate evidence record
The Stage12E V02 archive has been directly downloaded and verified (2,893,802 bytes; 21 members; ZIP CRC pass; SHA-256 `e4b94571d47dafb2fb36aa8426210092bb0d045ea500a3a43493d6118ad93359`). The audit reports cross-domain source/scene candidates but does not prove leakage. It is not the historical ND bundle and must not be substituted for missing ND evidence. Full details: `V42_C2_ARTIFACT_RECOVERY_AUDIT_2026-12-10.md`.

## Recommended execution order for V36
1. Retrieve and reconcile the first paper's exact ethics statement; update §6 without inventing formal approvals.
2. Resolve the Stage12E-to-manuscript dataset crosswalk; only then decide whether any limitation text belongs in the manuscript.
3. Freeze the scientific claim boundary and revise Abstract/Introduction/Discussion consistently around measured perturbation sensitivity; describe A5/A6 as exploratory.
4. Complete exact bibliographic verification, especially the two eSmarTA records and recent 2026 references.
5. Verify and package all supplementary materials.
6. Resolve rights/privacy/platform terms and author declarations.
7. Produce and inspect the final Word/PDF against the current official Results in Engineering guide.
8. Run a final numerical, citation, figure, cross-reference, and file-integrity audit; issue GO/NO-GO.

## Current decision
**V36-A read-only manuscript audit: COMPLETE.**
**Manuscript editing: NOT STARTED in this audit.**
**Submission readiness: NO-GO pending Critical-01/02 and Major-01 through Major-06 plus disclosure/rights and journal-format checks.**
