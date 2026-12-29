# Prior work and closest comparisons • 29 December 2026

This addendum records verified changes since [CP-03](../../CHECKPOINT_CP-03_2026-12-28.md). It supplements the [earlier search log](../../LITERATURE_SCREENING_LOG_2026-12-28.md). Stage 01 is partial and Stage 02 remains a targeted draft.

## Author records

Each of the eight paper titles in the [dated register](../../AUTHOR_PUBLICATION_REGISTER_2026-12-28.csv) was queried separately through OpenAlex. The [check table](titles_and_dois.csv) preserves the exact queries and returned years. A match required the title after normalizing typographic apostrophes and the DOI after case folding and removing the resolver prefix. All eight pairs matched. This is a consistency check on a known list. It cannot establish completeness, final author order, page ranges, corrections, indexing or journal quartiles. The thesis TH01 is separate and still needs university evidence.

**P08.** The publisher proof lists Ezzaldeen Nabil Ghaleb Obadi Al-Tayar as the sole author, the expected title and [DOI 10.1016/j.rineng.2026.114954](https://doi.org/10.1016/j.rineng.2026.114954). The acceptance date is 23 December 2026. The DOI redirected to the Elsevier record for [PII S2590123026059566](https://www.sciencedirect.com/science/article/pii/S2590123026059566). The proof and publisher notices corroborate the article identity and online availability. They do not establish the precise date shown on the version of record. The final landing page and Crossref record could not be read in this check. The OpenAlex year is 2026. The earlier ScienceDirect snapshot places the article in volume 33, March 2027. Carry both fields separately until the publisher byline, publication dates and citation export are checked. Do not infer an online date from an email timestamp or the DOI string.

**Overlap decisions.** Credit P01 for the detector and dataset lineage, P02 and P05 for explainability and integration, P04 for detector comparison and P08 for cross-domain reliability. P03, P06 and P07 are contextual. Cite them only for directly relevant statements. Preserve the separation between old object-detection evaluations and future worker-level decisions at a single site.

## Three nearby methods, rechecked in the publisher text

| Source and locator | What overlaps | Consequence for SRAC-PPE |
|---|---|---|
| [Akhazhanov et al., Buildings, 10.3390/buildings16173536](https://www.mdpi.com/2075-5309/16/17/3536), methods and evaluation scope | Manually cropped workers, video-level partitions, repeated training and calibration. The crop evaluation excludes upstream worker misses and box errors. | Count missed index workers in the full pipeline. Compare crop-level calibration only at a common stage. |
| [Vaghani, Frontiers in Built Environment, 10.3389/fbuil.2026.1976288](https://www.frontiersin.org/journals/built-environment/articles/10.3389/fbuil.2026.1976288/full), sections 3–4 and 5.2 | Uncertain detections trigger a second machine verifier. Thresholds use validation data. The reported worker false-alarm fraction uses flagged workers as its denominator. | A second model invocation cannot be counted as a human referral. False alarms among alerts cannot be converted into FC among violations. Withhold numerical comparisons pending the correction. |
| [Zhang, Frontiers in Earth Science, 10.3389/feart.2026.1878141](https://www.frontiersin.org/journals/earth-science/articles/10.3389/feart.2026.1878141/full), dataset, evaluation and Table 2 | Worker and body-part labels, site or video grouping, validation thresholds, calibration measures and referral of uncertain workers. | Acknowledge worker-level uncertainty and manual review as prior art. Check the exact denominator and treatment of unmatched workers before comparing review rates. |

The [Sentry–Judge correction](https://doi.org/10.3389/fbuil.2026.2099389) is linked from the original article. A publisher search result retrieved on 30 December 2026 identifies Bhargav Vaghani as the sole author, labels it a correction in *Frontiers in Built Environment*, volume 12 (2026), and states that the final formatted version will be published soon; it records receipt on 16 December and acceptance on 18 December 2026. The accessible publisher page still does not expose the correction text or a change list. Therefore, do not quote revised numerical results or assume which statements changed; recheck the final formatted correction and original article before submission. [Publisher correction record](https://www.frontiersin.org/journals/built-environment/articles/10.3389/fbuil.2026.2099389/abstract).

**Proposed contribution under test.** The study asks whether an existing detector can meet simultaneous limits for false clearance and uncontained violations at one site, while accounting for missed workers and false exemptions and matching the human-review budget. The three papers constrain the novelty claim. This targeted check establishes neither priority nor superiority. B3 is a registered decision rule. It does not replicate TCSS-Net or Sentry–Judge. Any comparison to those complete systems requires reproducible implementations, equivalent data access and a documented protocol amendment if it changes the confirmatory design.

## Searches still outstanding

No authenticated Scopus or Web of Science results were obtained. These are proposed queries for the outstanding run, with no counts or screening decisions attributed to either service.

**Scopus**

```
TITLE-ABS-KEY(("personal protective equipment" OR "hard hat*" OR "safety helmet*" OR "PPE compliance") AND (worker* OR construction OR occupational) AND (detect* OR vision OR monitor*) AND (calibrat* OR uncertainty OR abstain* OR "selective prediction" OR "risk control" OR "manual review" OR "domain shift" OR "missed detection*"))
```

**Web of Science Core Collection**

```
TS=(("personal protective equipment" OR "hard hat*" OR "safety helmet*" OR "PPE compliance") AND (worker* OR construction OR occupational) AND (detect* OR vision OR monitor*) AND (calibrat* OR uncertainty OR abstain* OR "selective prediction" OR "risk control" OR "manual review" OR "domain shift" OR "missed detection*"))
```

Search from database inception through the execution date. Run a second methods search in the same fields for ("conformal risk control" OR "learn then test" OR "selective classification") AND (calibration OR "multiple testing" OR "distribution shift"). Record the database edition, date, exact executed syntax and filters, export totals and deduplication counts. Link versions by DOI, then check normalized title, first author and year manually. Retain corrections as linked records. Screen worker-level studies, upstream detection failures, abstention, risk guarantees and shift separately. Record exclusions with reasons and check citation chains. Keep full-text access and reviewer decisions explicit.
