# Stage 02 — reproducible Scopus and Web of Science search protocol

**Protocol ID:** SRAC-PPE-LIT-SEARCH-01  
**Prepared:** 29 December 2026  
**Purpose:** make the remaining database search reproducible before execution.  
**Execution status:** NOT RUN — no authenticated Scopus or Web of Science export was available in this audit. This file is a search plan, not a systematic-review result.

## 1. Review questions

1. What methods have been used for PPE detection and worker-level compliance assessment in construction/industrial environments?
2. How do published systems represent worker–PPE association, missed workers, uncertain visibility, policy context and human review?
3. Which studies use confidence calibration, selective prediction, abstention, risk–coverage analysis or finite-sample risk control?
4. What are the exact outcome denominators, sampling units, cluster structures and inference assumptions in safety-critical PPE decisions?
5. What evidence exists for cross-dataset, cross-site and temporal transfer, and what does each study actually validate?
6. Which prior outputs by Ezzaldeen Al-Tayar overlap with the detector, data, model, XAI, BIM and domain-shift elements of SRAC-PPE?

## 2. Eligibility criteria

### Include
- Peer-reviewed journal articles and full conference papers from 2018 through 29 December 2026; include online-first records published by the cut-off even if assigned to a 2027 issue.
- PPE detection, wearing-state classification, worker-level compliance, person–PPE association, construction/industrial safety monitoring.
- Methods directly relevant to calibration, uncertainty, selective prediction, human review, false-compliance/false-clearance risk, missed-person accounting, finite-sample risk control, group/cluster sampling, or domain shift.
- General statistical risk-control methods outside PPE when they are methodologically transferable to the registered estimands.
- Relevant systematic reviews and benchmark/dataset papers.
- Author-associated records with matching DOI, author identity, affiliation, ORCID, or an unambiguous publisher profile.

### Exclude or separately classify
- Purely non-visual PPE policy/ergonomics papers with no bearing on computer vision or risk estimation.
- Editorials, abstracts without full methods, posters, non-peer-reviewed marketing pages and duplicate versions. Keep preprints in a separate supplementary register if methodologically important.
- Papers where “PPE” is unrelated to personal protective equipment.
- Duplicate records; retain the version of record and link corrections/retractions explicitly.
- Author-name matches that cannot be disambiguated. Do not attribute papers solely from surname similarity.

## 3. Scopus search strings

Run each query in **Advanced Search**. Record the exact date, interface, filters and result count. Do not combine all topics into one narrow query; retain separate result sets for reproducibility.

### S1 — PPE computer vision and compliance (high-recall core)
```
TITLE-ABS-KEY(
  ("personal protective equipment" OR PPE OR hardhat* OR helmet* OR "safety vest*" OR "high-visibility clothing")
  AND
  (construction OR industrial OR workplace OR worker* OR manufactur*)
  AND
  (detect* OR monitor* OR recogn* OR classif* OR compliance OR noncompliance OR "wearing state")
)
AND PUBYEAR > 2017
```

### S2 — worker-level association, uncertainty and review
```
TITLE-ABS-KEY(
  ("personal protective equipment" OR PPE OR helmet* OR hardhat*)
  AND
  ("worker-level" OR "person-centric" OR "person centered" OR "person-centred"
   OR "human-object" OR "worker-object" OR association OR ownership OR "wearing relation"
   OR "scene graph" OR ontology OR "task-specific" OR "context-aware" OR "rule-based"
   OR uncertainty OR visibility OR occlusion OR "manual review" OR abstention
   OR "selective prediction" OR "selective classification")
)
AND PUBYEAR > 2017
```

### S3 — PPE calibration and operational risk
```
TITLE-ABS-KEY(
  ("personal protective equipment" OR PPE OR helmet* OR hardhat*)
  AND
  (calibrat* OR "expected calibration error" OR ECE OR Brier OR "negative log likelihood"
   OR "false compliance" OR "false clearance" OR "unsafe approval"
   OR "risk-coverage" OR "risk control" OR "selective risk")
)
AND PUBYEAR > 2017
```

### S4 — PPE domain shift and external validity
```
TITLE-ABS-KEY(
  ("personal protective equipment" OR PPE OR helmet* OR hardhat* OR "construction safety")
  AND
  ("domain shift" OR "domain adaptation" OR "cross-domain" OR "cross-site"
   OR "cross dataset" OR "external validation" OR generalizability OR generalisation
   OR robustness OR transfer learning)
)
AND PUBYEAR > 2017
```

### S5 — transferable finite-sample selective-risk methods (not PPE restricted)
```
TITLE-ABS-KEY(
  ("selective risk control" OR "risk-controlling prediction" OR
   "learn then test" OR "learn-then-test" OR "conformal risk control" OR
   "confidence interval calibration" OR "fixed-sequence" OR
   "Clopper-Pearson" OR "Clopper Pearson")
  AND
  (selective OR calibration OR "risk control" OR "finite sample" OR "finite-sample")
)
AND PUBYEAR > 2017
```

### S6 — author-publication census (identity resolution required)
```
AUTHLASTNAME(Al-Tayar) AND PUBYEAR > 2024 AND PUBYEAR < 2028
```
Run a separate author search for Al-Tayyar and any verified indexed name variants. Inspect each author profile and affiliation; merge records only after DOI/title/byline identity checks. If Scopus does not return a stable author ID, record that limitation rather than infer completeness.

## 4. Web of Science Core Collection search strings

Use **Advanced Search** in Web of Science Core Collection. Save the exact database indexes selected (e.g., SCI-EXPANDED, ESCI, CPCI-S), timespan (2018–2027, then screen by actual online-first/publication date through 29 December 2026) and search date.

### W1 — PPE computer vision and compliance
```
TS=(
  ("personal protective equipment" OR PPE OR hardhat* OR helmet* OR "safety vest*" OR "high-visibility clothing")
  AND
  (construction OR industrial OR workplace OR worker* OR manufactur*)
  AND
  (detect* OR monitor* OR recogn* OR classif* OR compliance OR noncompliance OR "wearing state")
)
```

### W2 — worker-centric association and review
```
TS=(
  ("personal protective equipment" OR PPE OR helmet* OR hardhat*)
  AND
  ("worker-level" OR "person-centric" OR "person-centred" OR "human-object"
   OR association OR ownership OR "wearing relation" OR "scene graph" OR ontology
   OR "task-specific" OR "context-aware" OR "rule-based" OR uncertainty OR visibility
   OR occlusion OR "manual review" OR abstention OR "selective prediction" OR "selective classification")
)
```

### W3 — calibration and safety risk
```
TS=(
  ("personal protective equipment" OR PPE OR helmet* OR hardhat*)
  AND
  (calibrat* OR "expected calibration error" OR ECE OR Brier
   OR "false compliance" OR "false clearance" OR "unsafe approval"
   OR "risk-coverage" OR "risk control" OR "selective risk")
)
```

### W4 — domain shift and external validation
```
TS=(
  ("personal protective equipment" OR PPE OR helmet* OR hardhat* OR "construction safety")
  AND
  ("domain shift" OR "domain adaptation" OR "cross-domain" OR "cross-site"
   OR "cross dataset" OR "external validation" OR generalizability OR generalisation
   OR robustness OR transfer learning)
)
```

### W5 — transferable risk-control methodology
```
TS=(
  ("selective risk control" OR "risk-controlling prediction" OR "learn then test"
   OR "learn-then-test" OR "conformal risk control" OR
   "confidence interval calibration" OR "fixed-sequence" OR
   "Clopper-Pearson" OR "Clopper Pearson")
  AND
  (selective OR calibration OR "risk control" OR "finite sample" OR "finite-sample")
)
```

### W6 — author-publication census
Use **Author Search** rather than relying only on a single TS query. Search the verified variants of the full and abbreviated name; inspect ResearcherID/ORCID and affiliation where available. Record ambiguous matches separately.

## 5. Screening and extraction procedure

1. Export complete records with abstracts, author list, DOI, year, source title, affiliations, keywords, document type and cited references. Prefer CSV and RIS/BibTeX exports; retain the untouched original exports.
2. Combine exports without deleting source provenance. Deduplicate by DOI first, then normalized title plus first author/year. Keep correction notices, retractions and conference-to-journal extensions linked, not silently collapsed.
3. Screen title/abstract against Section 2. Retain an exclusion reason for every excluded full-text candidate.
4. Retrieve full texts for all potentially relevant records. Record inaccessible supplements separately; do not mark them reviewed.
5. Extract at least: task and PPE classes; data source/site; image/video and worker counts; split unit; duplicate/leakage controls; worker–PPE association; annotation/adjudication; missed-worker handling; uncertainty/calibration; review policy; risk numerator/denominator; sampling unit; cluster handling; confidence-bound method; threshold selection/multiplicity; target shift; baseline and review-budget matching; code/data availability; limitations.
6. Two reviewers should independently screen and extract. Resolve disagreements by documented adjudication. If only one reviewer is available, report this as a limitation and use a second reviewer for critical studies and all borderline inclusion decisions.
7. Produce a PRISMA-style flow only from actual export and screening counts. Do not invent counts or infer search completeness from Google Scholar results.

## 6. Mandatory risk-estimand coding

For every close competitor, explicitly classify whether its primary safety metric is:
- (P(\mathrm{CLEAR}\mid V)): false-clearance conditional on true violation;
- (P(\mathrm{CLEAR}\cup\mathrm{UNDETECTED}\cup\mathrm{NOT\_REQUIRED}\mid V)): uncontained-violation risk;
- false-compliance fraction among all automatic decisions;
- (P(V\mid\mathrm{CLEAR})): violation prevalence among cleared workers;
- false-alarm rate among compliant workers;
- recall/detection coverage among all workers;
- a calibration metric (ECE/Brier/NLL);
- or a different estimand.

Do not compare percentages with different denominators as if they were the same outcome. Record whether missed people are included in the denominator and/or numerator, and whether the sample is enriched, representative, worker-weighted or acquisition-component-weighted.

## 7. Required audit trail

Create one immutable search log row per query with:
- database and index/collection;
- exact query string;
- date/time and timezone;
- filters and timespan;
- returned record count;
- export filename and SHA-256;
- deduplication and screening counts;
- reviewer names/roles and adjudication date;
- inaccessible full texts/supplements;
- deviations from this protocol.

Store raw exports only in an authorized private project location. Do not commit personal identifiers, private annotations or licensed full-text files to the public repository.

## 8. Current limitations and next action

- This protocol has been prepared but **no authenticated Scopus or Web of Science search has been executed**.
- The current review remains a targeted publisher-led search. It must not be described as systematic until the database exports, screening counts and audit trail exist.
- Priority unresolved records remain the final Sentry–Judge correction text and Feng et al. Supplementary S1–S4.
- The next input required to execute the database stage is the Scopus and Web of Science export (or authorized database access through the user's institution). Once supplied, the exports can be deduplicated, screened and mapped to the claim–evidence matrix.
