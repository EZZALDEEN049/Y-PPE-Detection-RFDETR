# V36-C — Array journal fit and claim-boundary review
Date: 2026-12-21
Target: Array (Elsevier), eISSN 2590-0056
Canonical source reviewed: `research/seer-ppe/MANUSCRIPT_MASTER.md`

## Journal-fit evidence
The current Array journal landing-page search result identifies the journal as an open-access multidisciplinary computer-science journal and explicitly lists Artificial Intelligence, Machine Learning and Robotics; Computer Vision, Speech and Pattern Recognition; Data, Knowledge and Intelligent Systems; Industrial Engineering; and Scientific Computing among its subject areas. A journal-guide listing surfaced the journal's stated acceptance of regular papers and technical notes; the latter are limited to 10 pages in standard Elsevier format. It also describes review as single-blind with at least two external referees. The official ScienceDirect page could not be opened directly in this pass, so the current detailed Guide for Authors has not been independently downloaded/verified.

## Fit assessment
The manuscript's computer-vision detector evaluation and black-box perturbation sensitivity analysis fit Array's stated AI/ML and computer-vision subject areas. The applied PPE domain is a use case; the paper should foreground the computer-science contribution rather than imply a validated occupational-safety system.

Recommended submission category: **Regular Research Article**, not Technical Note. The manuscript contains a full empirical study, a methods protocol, results, limitations, and supplementary audit material; the technical-note 10-page ceiling would not match the present structure without substantial compression. Final article-type selection must follow the live Editorial Manager/Guide options.

## Required claim boundary
The defensible primary contribution is:
1. A fixed-detector, original-source Validation benchmark against current single-curator image-level boxes.
2. Target-specific black-box perturbation sensitivity characterization using deletion/insertion and progressive occlusion.
3. Descriptive spatial rank agreement between 8×8 and 4×4 perturbation maps, including target-level variability.

A5/A6 routing/selection is secondary and exploratory. Do not state that the manuscript validates an explanation policy, improves safety, establishes causal explanation faithfulness, measures worker-level compliance, or demonstrates human-review or energy benefits.

## Terminology actions for the next manuscript revision
- Replace unqualified phrases such as "perturbation explanations" with "perturbation-based sensitivity maps" where the text describes model-output changes under masking.
- Use "saliency ordering" only for the actual tested pixel/region ranking and distinguish it from validated attribution quality.
- Describe 8×8/4×4 comparisons as cross-resolution spatial rank agreement, not explanation consistency in a broad causal or semantic sense.
- Label A5/A6 as exploratory target-selection/routing configurations under the tested call budget; report the random baseline limitation and no superiority conclusion prominently.
- Preserve the ten targets from eight development-exposed images as the correct XAI sample description.

## Bibliographic verification
The two eSmarTA DOI/title matches were found in secondary proceedings-index records:
- DOI 10.1109/ESMARTA70636.2026.11652079 — title and author list shown as Al-Tayar, Al-Azazi, Ali, and Alawag.
- DOI 10.1109/ESMARTA70636.2026.11652190 — title and author list shown as Al-Tayar, Al-Azazi, Saeed, Ali, and Hassan.

These secondary records align with the current manuscript's author lists, but are not primary IEEE Xplore evidence. The bibliographic gate remains open until IEEE Xplore final metadata or the authors' final published PDFs confirm author order, title, proceedings name, pages/article number, year, and DOI.

## Submission-format gate
The current official detailed Array Guide for Authors was not directly retrievable in this pass. Do not infer word limits, figure limits, reference style, mandatory highlights, graphical abstract, declaration fields, or file formats from generic Elsevier guidance or secondary journal-guide mirrors. Before final packaging, retrieve the live official guide and record the date/version plus each applicable requirement.

## Decision
- Broad scope fit: **SUPPORTED** by the journal's listed AI/ML and computer-vision areas.
- Technical novelty/rigor acceptance: **NOT DETERMINED**; journal fit is not an acceptance prediction.
- Regular Research Article recommendation: **PROVISIONAL**.
- Detailed current Guide for Authors compliance: **NOT VERIFIED**.
- Canonical manuscript modified: **NO**.
