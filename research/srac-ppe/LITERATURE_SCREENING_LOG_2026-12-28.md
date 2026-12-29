# SRAC-PPE targeted literature screening log — 28 December 2026

**Purpose:** update the closest-work and novelty boundary for the SRAC-PPE manuscript.  
**Search cut-off:** 28 December 2026.  
**Review type:** targeted, source-led screening; **not PRISMA**, not an exhaustive Scopus/Web of Science search, and not a global novelty certification.

## Search concepts and representative queries
1. “2026 PPE worker-level compliance uncertainty selective verification risk calibration construction site domain shift Sentry Judge”
2. “2026 PPE detection domain generalization cross-site construction object detection multi-seed calibration worker-level evaluation”
3. “conformal risk control selective classification distribution shift finite sample risk guarantees abstention limited calibration labels computer vision”
4. Exact-title/DOI searches for Sentry–Judge, TCSS-Net, Akhazhanov et al., Seong et al., CA4PPE, regulation-aligned scene-graph PPE, detector calibration, and weighted Learn-Then-Test.

## Primary sources inspected and relevance

| Work | Primary source | Evidence inspected | Relevance and limitation |
|---|---|---|---|
| Barlybayev et al. (2026), PPE computer-vision systematic review | https://www.mdpi.com/2073-431x/15/6/388 | Publisher full text/metadata, publication date, review scope and risk-of-bias results | Broad PPE literature baseline; not a direct risk-control method. |
| Akhazhanov et al. (2026), person-crop calibration and operational robustness | https://www.mdpi.com/2075-5309/16/17/3536 | Publisher full text, abstract, methods, data split, calibration and limitations | Direct overlap in repeated training, temperature scaling, video-level splits and operational-condition evaluation; quantitative evaluation excludes upstream worker-detector errors. |
| Vaghani (2026), Sentry–Judge PPE absence detection | https://www.frontiersin.org/journals/built-environment/articles/10.3389/fbuil.2026.1976288/full | Publisher full text, methods, results and limitations | Very close selective worker-level PPE verification competitor. Original article page links to a correction notice accepted 18 Dec 2026; corrected text was not exposed in the inspected correction page. |
| Vaghani correction notice (2026) | https://doi.org/10.3389/fbuil.2026.2099389 | Publisher correction page and acceptance date | Final corrected article must be checked before relying on exact numerical values. |
| Zhang (2026), TCSS-Net worker-level underground PPE safety | https://www.frontiersin.org/journals/earth-science/articles/10.3389/feart.2026.1878141/full | Publisher full text, methods, uncertainty module, worker-level results and limitations | Very close worker-level uncertainty/risk/review competitor; paper reports empirical calibration and decision metrics, not the SRAC-specific simultaneous FC/UC certification protocol identified here. |
| Seong et al. (2026), cross-site construction object detection | https://www.sciencedirect.com/science/article/pii/S0926580526000026 | Publisher/indexed abstract and institutional publication record | Establishes cross-site detection across 11 sites and five unseen test sites; not worker-level PPE risk control. |
| Wang et al. (2026), multi-category PPE non-compliance detection | https://www.nature.com/articles/s41598-026-53052-y | Publisher/search-indexed abstract and external-test description | Establishes PPE detection and external-site evaluation on two unseen construction sites; detection metrics are not worker-level risk guarantees. |
| Bouguessa et al. (2026), CA4PPE | https://www.sciencedirect.com/science/article/pii/S0952197626020099 | Publisher abstract and bibliographic record | Context-aware perception, scene recognition and symbolic PPE rules. |
| Yi et al. (2026), regulation-aligned scene graphs | https://www.sciencedirect.com/science/article/pii/S1474034626003046 | Publisher abstract and institutional bibliographic record | Worker/PPE relations, rule-graph alignment and structured compliance outputs. |
| Huseljic et al. (2025), object-detector uncertainty calibration | https://link.springer.com/article/10.1007/s11263-024-02219-z | Publisher abstract and bibliographic metadata | Calibration under distribution changes and treatment of missing object predictions. |
| Angelopoulos et al. (2024), Conformal Risk Control | https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html | Official ICLR paper record and abstract | General risk-control theory; not PPE-specific. |
| Angelopoulos et al. (2025), Learn-Then-Test | https://doi.org/10.1214/24-AOAS1998 | Publisher/institution bibliographic record and abstract | Established finite-sample risk calibration and multiple-testing framing. |
| Almeida et al. (2025), high-probability risk control under covariate shift | https://proceedings.mlr.press/v266/almeida25a.html | Official PMLR full record and abstract | Weighted LTT under covariate shift; general ML applications, not PPE-specific. |
| Author's previous PPE publications | IEEE DOI records listed in AUTHOR_PUBLICATION_AUDIT_2026-12-28.md | Prior project bibliography and publisher records | Required overlap controls; cannot be reused as new SRAC results. |

## Inclusion logic
Included when a work directly addresses one or more of: PPE detection/non-compliance, worker-level compliance, worker–PPE association, uncertainty/calibration, selective review, construction-site domain generalization, task/policy context, or finite-sample risk control.

## Exclusion / caution logic
- Generic object detection papers without construction/PPE or risk-control relevance were not added to the core matrix.
- Secondary indexes were used for discovery/cross-checking, not as substitutes for primary publisher records.
- Abstract-only sources are not used to make claims about methods/results beyond the accessible abstract.
- Reported metrics are attributed to their authors and are not independently reproduced.
- The search does not establish that no other directly relevant work exists.

## Reproducibility and next search gate
For a journal submission, repeat the search in Scopus and Web of Science with documented databases, exact query strings, date range, filters, duplicate removal, screening decisions, and DOI verification. Expand the search through citation chaining from TCSS-Net, Sentry–Judge, CA4PPE, Akhazhanov et al., and the risk-control papers. Do not call the current screening a systematic review.


## 29 December 2026 — new direct competitor and publisher supplement audit

| Work | Primary source | Evidence inspected | Relevance and limitation |
|---|---|---|---|
| Feng, Wang & Chen (2026), worker-centered PPE compliance and safety-constrained selective review | https://www.mdpi.com/2076-3417/16/22/11324 ; DOI https://doi.org/10.3390/app162211324 | Full publisher HTML, abstract, introduction, related work, methods, risk-selection description, results, discussion, tables and version notes. Publisher notes show an updated HTML/PDF/XML uploaded 23 November 2026 and supplementary file uploaded 15 November 2026. | Direct competitor: independent worker/ownership annotations, one-owner association, missed-person coverage, correctness ranking, fixed 20% review quota, safety-constrained selective relation review, and external Construction-PPE evaluation. Its reported SC-SRR target is false-compliance fraction among automatic decisions; its image-cluster-robust SE bound is described as an internal selection criterion rather than a post-selection 95% or cross-site guarantee. It is not numerically comparable with SRAC FC/UC. |
 
### Estimand and inferential comparison (main article only)

Feng et al. describe false compliance among automatic decisions and a cluster-robust standard-error upper-bound criterion used during joint search over risk-priority weights and thresholds. The article explicitly limits the interpretation: the bound is not a post-selection 95% guarantee and not a distribution-free or cross-site guarantee. The publisher article separately reports missed people and worker-detection coverage, so missed-person accounting itself is not novel.

SRAC v1.0 defines conditional risks among true required-helmet violations: FC=P(CLEAR|V), UC=P(CLEAR or UNDETECTED or NOT_REQUIRED|V), with erroneous NOT_REQUIRED included as an uncontained outcome. The denominators differ from a false-compliance fraction among all automatic decisions. SRAC's proposed fixed finite threshold family, independent acquisition-component violation sampling and exact one-sided Clopper–Pearson/Bonferroni bounds are also a different inferential construction. This distinction is potentially meaningful only if SRAC's independence, exchangeability, policy provenance, complete worker inventory and independent mandate adjudication are actually satisfied. It does not establish superiority or broad novelty.

### Supplementary file access status

The current publisher article page visibly lists a ZIP supplementary document of 10,679 KB, and the article's figure caption directs paired image-cluster intervals to Supplementary S4. The article's supplementary section and version notes confirm the file exists. However, the accessible page extraction does not expose a direct download anchor/URL and attempts to open/download the apparent publisher endpoints were unsuccessful. The ZIP contents and S4 intervals were therefore **not inspected**. Keep this item OPEN; do not describe the supplement as reviewed.

### Required manuscript changes

- Update the claim-evidence matrix: worker-level decisions, ownership, missed-worker accounting and selective review are established prior contributions.
- Compare the exact denominators, selection procedure, inferential unit, multiplicity treatment and post-selection validity before asserting a distinct risk-control contribution.
- Remove any broad claim that existing PPE work lacks safety-constrained selective decisions or risk bounds.
- If no defensible contribution remains after full supplement review and source-database search, reposition SRAC-PPE as a prespecified target-site evaluation/replication study or stop the novelty claim.


## 29 December 2026 — supplementary access re-attempt and exact status

A fresh inspection of the live MDPI article page confirms that the publisher currently exposes a “ZIP-Document (ZIP, 10679 KB)” under Supplementary Material (article page lines 202–205 in the web inspection record). The article version-notes page records the supplementary upload on 15 November 2026. The page's visible supplementary reference and in-text S4 reference resolve back to the article anchor rather than exposing a downloadable URL in the accessible page representation. The publisher's conventional /s1 route was inaccessible, and a candidate mdpi-res.com/d_attachment/.../applsci-16-11324-s001.zip endpoint could not be opened. No archive was downloaded; no S1–S4 content has been inspected. The candidate URL is not treated as verified.

This re-attempt does not change the competitor analysis or the novelty decision. The full main article remains reviewed; the paired image-cluster intervals and any supplementary details remain an open evidence item. To close it, obtain the ZIP through the publisher's actual download control in a browser or provide the downloaded ZIP directly; then inspect the archive manifest and every S-file, with priority to S4.
