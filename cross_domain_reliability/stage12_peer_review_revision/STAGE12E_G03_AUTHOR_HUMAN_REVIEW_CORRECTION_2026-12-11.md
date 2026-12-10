# G03 correction — original author-performed human image review
Date: 2026-12-11. This addendum corrects the wording and interpretation of the 2026-12-10 G03 consolidation. It does not change the frozen data, original annotations, models, splits, metrics or manuscript.

## Corrected fact pattern
The author explicitly confirms that human image review was performed by the primary researcher before training, after training, and throughout annotation corrections and bounding-box/image-drawing iterations. The author states that every image was reviewed and checked as part of reaching the final dataset/annotation form. This is an author-performed, single-curator human review and must be recorded as COMPLETED (author-attested), not "no human review performed."

This statement is consistent with the repository's existing policy file on main:
`research/seer-ppe/AUTHOR_CURATOR_REFERENCE_POLICY_2026-11-21_V18.md`, which records the author's declaration that images were personally collected/selected, assessed, classified and checked before/during/after project work, and explicitly accepts existing author-curated annotations as a single-curator reference for narrowly scoped historical object-detection analysis. It states that a second reviewer is not an automatic prerequisite.

## Distinguish three different evidence categories
1. **Original author-curator review — COMPLETED (author-attested).** Image-level human review and iterative annotation/box correction were part of dataset creation and model-development work. Do not ask the author to repeat all 486 images or redo the original annotation process merely to satisfy an invented second-review requirement.
2. **Stage12E structured AI-assisted target-membership audit — 325/416 recorded memberships assessed.** The remaining 91 are not assessed in this *specific supplementary post-hoc target-membership table*. This count does not prove that the author never visually reviewed those images or their annotations during original curation. Preserve 325/416 as the structured-audit denominator and do not silently convert it to 416/416. The author-level full-image review is a separate provenance fact and must not be conflated with this later sampling table.
3. **Additional independent second-reviewer A/B exercise — NOT PERFORMED.** The later 99-image priority packet and blank forms were an optional additional independent review handoff; zero returned ratings were found in the inspected locations. This means no independent second-rater results or inter-rater agreement are available. It does NOT mean no human review was ever performed. No reviewer instruction currently verified requires two independent human raters; do not represent this as a mandatory reviewer requirement.

## Scientific claims boundary
- The existing author review supports a single-curator human-checked annotation provenance statement for the images/labels the author reviewed.
- It does not create independent inter-rater reliability, blinding, a second-person gold standard, or an estimate of reviewer agreement.
- It does not by itself authenticate video/site/session/person source independence, eliminate possible curator/confirmation bias, or establish workplace PPE mandates and worker-level compliance.
- The 31 textually absent image-class candidate labels remain candidates requiring policy/context interpretation; textual absence is not by itself proof that an annotation is erroneous.
- The 91 unassessed entries in the supplementary structured audit remain explicitly unassessed *within that audit*, but must not be described as 91 images that received no human review during dataset creation.

## Corrected G03 status
| Work item | Correct status |
|---|---|
| Original human review by primary researcher across dataset creation and iterative annotation correction | COMPLETED — author-attested single-curator review |
| Independent second reviewer / blinded A-B ratings | NOT PERFORMED; optional additional evidence, not an established reviewer-mandated gate |
| Inter-rater agreement | NOT AVAILABLE; do not claim |
| Structured Stage12E target-membership audit | 325/416 completed; 91 not assessed in this supplementary audit |
| Image-level completeness screen | 180/180 completed |
| Source/video/session/site independence | UNRESOLVED |
| G03 numerical consolidation | COMPLETE |
| G03 scientific closure | May be administratively closed with explicit limitations; do not claim independent source validation or causal isolation |

## Impact on reviewer responses
For R1.2 and R2.3, the response may accurately state that the original dataset annotations underwent author-performed human inspection and iterative correction throughout dataset preparation and model development. Describe this as single-curator quality control. The supplemental Stage12E AI-assisted review provides additional structured diagnostics, not a substitute for nor a negation of the original human review. Explicitly disclose that independent inter-rater agreement was not measured. Do not claim the reviewers demanded a second annotator unless the original decision letter expressly says so.

For R1.4/R2.6, the human inspection is contextual evidence about annotation and visibility, but does not by itself establish a causal explanation of detector failure. Source independence remains a separate unresolved issue.

No images, labels, model outputs or manuscript were modified. No retraining, inference or repeated manual image review was performed.