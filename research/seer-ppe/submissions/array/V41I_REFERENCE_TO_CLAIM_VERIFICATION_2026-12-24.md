# V41-I — Reference-to-Claim Verification (initial tranche)
Date: 2026-12-24
Repository: EZZALDEEN049/Y-PPE-Detection-RFDETR
Branch: research/v30-progressive-xai-2026-11-22
Status: IN PROGRESS — bibliographic checks performed for selected primary sources; full-text claim-level audit and archive DOI verification remain open.
Input manuscript: research/seer-ppe/submissions/array/ARRAY_MANUSCRIPT_V43_06A_NUMERIC_STYLE_WORKING_2026-12-15.md
Input audit: research/seer-ppe/submissions/array/V41H_MANUSCRIPT_SCIENTIFIC_EDITORIAL_AUDIT_2026-12-24.md

## 1. Verified publisher/primary-source records (initial checks)
- [1] IEEE Xplore result confirms title, authors, conference, DOI 10.1109/DASA68193.2025.11499131 and publication metadata. It supports the manuscript's description of the prior RF-DETR PPE decision-system study, but it does not establish the present paper's novelty or data rights.
- [2] DOI/title/authors for X-RF-DETR are corroborated by secondary indexing/search results, but an authoritative IEEE Xplore record was not retrieved in this tranche. Mark publisher-level verification PENDING.
- [3] DOI/title/authors for the eSmarTA BIM paper are corroborated by secondary indexing. IEEE primary record and final pagination remain PENDING, consistent with the manuscript note.
- [4] DOI/title/authors for the eSmarTA detector-comparison paper are corroborated by secondary indexing. IEEE primary record and final pagination remain PENDING, consistent with the manuscript note.
- [5] ICLR proceedings page confirms title, author list and 2026 venue for RF-DETR.
- [6] NeurIPS 2024 proceedings page confirms Selective Explanations, authors and DOI. Its scope is selective approximation of feature attributions, not a PPE-specific verification workflow; use only as general background for computational/quality trade-offs.
- [7] ScienceDirect confirms CA4PPE title, authors, journal, volume/article number and DOI. It is relevant to context-aware PPE assessment, not evidence that this study implements person–PPE association.
- [8] ScienceDirect confirms title, authors, journal, volume/article number and DOI. It is relevant to scene-graph PPE compliance research, not a direct comparator in this study.
- [9] Frontiers publisher PDF/full text confirms title, author, date and DOI. The paper describes a Sentry–Judge PPE absence-detection pipeline; cite only for the specific published architecture/results and do not imply replication or benchmarking in this manuscript.
- [10] MDPI publisher page confirms title, author group, journal, volume, issue, article number, DOI and publication date.
- [11] Fong & Vedaldi 2017 title, authors, ICCV proceedings and DOI corroborated by institutional publication record.
- [12] RISE: primary paper identity is established by BMVC/arXiv record in manuscript; full bibliographic fields should be cross-checked against proceedings before final export.
- [13] Adebayo et al. sanity-check paper is an established NeurIPS 2018 source; complete proceedings pagination not independently checked in this tranche.
- [14] D-RISE title/authors/venue/pages/DOI corroborated by CVPR-indexed scholarly source; full IEEE primary metadata not separately retrieved.
- [15] Results in Engineering record confirms title, authors, volume/article number, year and DOI.
- [16] ScienceDirect confirms BODEM method and hierarchical coarse-to-fine random masking. The manuscript's description of BODEM is substantively consistent with the source abstract.
- [17] D-CRISP primary paper/PDF confirms title, authors, ECAI 2025 proceedings and DOI.
- [18] ScienceDirect confirms title, authors, journal, volume/article number, DOI and core abstract claims concerning integrated heatmaps, concepts and Sobol sensitivity.
- [19] Springer page confirms title, authors, DOI and online publication date 18 November 2026. The cited proceedings volume is dated 2027; the 2027 bibliographic year is not automatically an error, but the final Springer citation export should govern.
- [20] NeurIPS proceedings page confirms title/authors/venue. **Bibliographic error found:** manuscript lists pages 9734–9745; NeurIPS/official indexing gives pages 9737–9748. Correct the page range in the working manuscript.
- [21] MDPI publisher page confirms title, authors, journal, volume/issue/article number, DOI and publication date.
- [22] Spearman 1904 title/author/volume/issue/pages/DOI are established bibliographic details; primary historical source not visually inspected in this tranche.
- [23] Kendall 1938 title/author/journal/volume/pages/DOI are established bibliographic details; primary historical source not visually inspected in this tranche.
- [24] Zenodo DOI 10.5281/zenodo.24489644 could not be independently resolved through the DOI URL or located by exact-title/DOI web search in this tranche. This is **not proof that the record does not exist**, but it is an unresolved release-critical check. The manuscript and author metadata must not state public availability as verified until the live Zenodo record, version, files, license and DOI metadata are checked directly.

## 2. Claim-level relevance findings (initial)
- Introduction citations [5]–[19] generally align with the broad topics assigned to them: detector architecture; selective explanations; PPE context reasoning; perturbation-based XAI; detector-specific explanation methods; and robustness/metric evaluation.
- [6] is not a direct PPE or object-detection method. Keep its use explicitly general and avoid suggesting it validates the current selective inspection concept.
- [20] is a general interpretability benchmark for deep neural networks/image classification, not an object-detection-specific benchmark. The manuscript currently uses it for the broad methodological point that quantitative benchmarking is preferable to visual plausibility; that is defensible if the limitation is made explicit.
- [21] is a systematic review of PPE computer-vision compliance monitoring and supports the broad field-level motivation/limitations, but any specific statement about independent validation or deployment must be checked against its review synthesis.
- [22] and [23] are the correct foundational rank-correlation sources for Spearman rho and Kendall tau-b.
- References [1]–[4] are prior-work disclosures and novelty-boundary sources. Their existence does not establish permission to reuse images/data, authorship clearance, or non-overlap of the current article; these remain separate evidence questions.
- No claim is made in this tranche that all 24 sources have been read in full or that every adjacent sentence is fully supported.

## 3. Required corrections/actions
1. Correct Ref. [20] pages to 9737–9748.
2. Retrieve authoritative IEEE records for [2]–[4] and reconcile exact author initials, conference details, page ranges and DOI metadata.
3. Resolve [24] against the live Zenodo landing page/API and compare the deposited version's file inventory, checksums, license and DOI with the tested archive candidate.
4. Complete sentence-by-sentence claim-to-source matrix for the introduction and related-work table, recording supporting passage/page/section and whether support is direct, partial or contextual.
5. Do not alter scientific results, target denominators, source cohorts or experimental records during bibliographic correction.

## 4. Disposition
V41-I remains IN PROGRESS. One definite bibliographic correction is identified (Ref. [20] pagination). Several source identities are corroborated, but the complete claim-level audit and Zenodo v1 live-record reconciliation are not closed. No manuscript file was modified in this tranche.
