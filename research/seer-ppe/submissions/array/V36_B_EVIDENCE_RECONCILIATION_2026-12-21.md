# V36-B — Evidence reconciliation checkpoint
Date: 2026-12-21
Branch: `research/v30-progressive-xai-2026-11-22`
Canonical manuscript: `research/seer-ppe/MANUSCRIPT_MASTER.md`
Manuscript blob SHA observed: `a5080d5a33df310e985f72f84a0f7f3fac07932f`

## Scope and integrity
This is an evidence-reconciliation checkpoint. The canonical manuscript was read but not modified. The supplied Stage12E archive and split review packet were inspected locally. No model inference, retraining, image relabeling, split modification, or new scientific scoring was performed.

## Gate 1 — Ethics wording from the first paper
**Status: BLOCKED — exact earlier-paper statement not located in the accessible repository evidence.**

The current SEER-PPE manuscript §6 explicitly states that the repository has no institutional approval/exemption identifier and no documented participant-consent statement for identifiable worker imagery. It therefore does not claim approval, waiver, or informed consent and requires the author to confirm the applicable Taiz University ethics determination and consent/privacy basis before submission.

The current project instruction says to use the ethics wording already agreed for the first Y-PPE paper. That exact wording, and the underlying institutional/participant facts it describes, were not present in the inspected canonical manuscript or accessible project repository search results. It would be scientifically and ethically improper to replace the current disclosure with an asserted approval, exemption, waiver, or consent statement based only on an earlier conversational decision without retrieving its exact text and supporting basis.

**Action required:** retrieve the first paper's final published/submitted ethics declaration or the exact previously approved text and reconcile it against the actual status of institutional determination, consent, anonymization, and publication permissions. Until then, retain a truthful no-claim disclosure and do not mark this gate closed.

## Gate 2 — Stage12E to manuscript image crosswalk
**Status: NOT MATCHED; archive integrity verified, relevance to the manuscript cohort unproven.**

The supplied archive `Stage12E_PRIVATE_full_dataset_split_similarity_2026-12-09_v02.zip` was opened and its report/status/aggregate records inspected. Its report says it covers 3,094 images across:
- Construction-PPE-h9-v2: 1,316 images (1,046 train / 132 val / 138 test)
- Y-PPE-h9-v2: 1,778 images (1,236 train / 356 val / 186 test)

Its private status reports 3,094 image and 3,094 label file hashes verified; nine cross-domain candidate components containing 32 images; 37 cross-domain pHash≤6 edges; and no byte-identical cross-domain pair. The audit itself explicitly describes these as candidate overlaps and says source provenance and independent human confirmation are absent. It also identifies a Construction-PPE test ↔ Y-PPE train high-similarity candidate and a rooftop sequence candidate; neither establishes leakage by itself.

The SEER-PPE manuscript instead describes the historical original Y-PPE corpus as 2,327 images and 16,520 annotations, a Clean17 derivative of 2,288 images / 16,300 annotations, and a 459-image original-source Validation cohort. These cohort counts and manifest lineage are not the Stage12E Y-PPE-h9-v2 counts. No stable-ID/hash crosswalk connecting Stage12E's 1,778 Y-PPE images to the manuscript's 2,327/2,288/459 image sets was found in the inspected artifacts.

**Conclusion:** Stage12E is a separate full-dataset split-similarity audit. Do not import its cross-domain candidate findings into the SEER-PPE manuscript, do not assert that the 459 evaluated Validation images are affected, and do not change the manuscript's reported metrics. The manuscript's existing within-Y-PPE source-risk disclosures remain as already documented. A future crosswalk must use stable original IDs and cryptographic image hashes, not filename resemblance or dataset labels alone.

## Gate 3 — Claim boundary / abstract consistency
**Status: REVIEW REQUIRED; no source edit made.**

The current abstract already reports the actual measured endpoints and disclaims causal explanation faithfulness, worker-level compliance, Person–PPE association accuracy, human-review efficacy, external generalization, and energy savings. It also states that deterministic random ordering frequently matched or exceeded saliency and that no policy superiority is inferred.

The current title/abstract use the phrase "perturbation explanations" and "saliency" in places while the Results/Limitations carefully constrain interpretation to perturbation response/sensitivity. The safe editorial direction is to use "perturbation-based sensitivity maps" consistently and describe A5/A6 as exploratory matched-call-budget comparisons, not validated selective explanation policies. This is an editorial recommendation, not a completed manuscript change.

## Gate 4 — References
**Status: OPEN.**

The manuscript itself flags the two eSmarTA 2026 author lists/orderings as copied from secondary proceedings-index records and requiring confirmation against final IEEE Xplore records or published PDFs. No source-verified bibliographic reconciliation was performed in this checkpoint. Do not mark these references verified based only on the DOI strings.

## Gate 5 — Supplementary package
**Status: OPEN.**

The canonical manuscript refers to separate historical source-lineage and Person–PPE engineering contracts, detailed audit appendices, and ten target-specific maps. This checkpoint did not locate and verify a complete, final, journal-ready supplementary package with an authoritative manifest and cross-reference check. No supplementary completion claim is made.

## Required next actions
1. Retrieve the exact first-paper ethics statement and supporting status; reconcile rather than infer.
2. Locate the original-source ID/hash ledger for the 2,327-image corpus and compare it to Stage12E only if a stable common key exists. Until then, preserve the separation above.
3. Freeze the revised contribution wording: detector evaluation plus target-specific perturbation sensitivity and cross-resolution spatial rank agreement; A5/A6 remains exploratory.
4. Verify the two eSmarTA records against primary IEEE metadata or published PDFs; audit every DOI and bibliographic field.
5. Inventory and validate the complete supplementary package and all manuscript references to it.
6. After all evidence is reconciled, edit a new manuscript revision and perform a rendered DOCX/PDF QA pass against the target journal's current author guide.

## Decision
- V36-B evidence inspection: **PARTIALLY COMPLETE**.
- Ethics gate: **BLOCKED**.
- Stage12E relevance to evaluated manuscript cohort: **NOT ESTABLISHED**.
- Bibliographic and supplementary gates: **OPEN**.
- Canonical manuscript edited: **NO**.
- Submission decision: **NO-GO** pending evidence closure and final journal-specific compliance review.
