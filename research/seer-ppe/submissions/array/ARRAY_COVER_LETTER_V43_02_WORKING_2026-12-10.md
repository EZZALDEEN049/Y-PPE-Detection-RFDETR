# Cover letter — V43 Array working draft (NOT FOR SUBMISSION YET)

**To:** Handling Editor, *Array* (Elsevier)  
**From:** Ezzaldeen Al-Tayar — Taiz University, Yemen  
**Subject:** Original research manuscript — Cross-Resolution Consistency of Target-Matched Perturbation Sensitivity Maps for Personal Protective Equipment Detection

Dear Editor-in-Chief,

I am submitting for consideration, through the Elsevier manuscript transfer process, the manuscript entitled **“Cross-Resolution Consistency of Target-Matched Perturbation Sensitivity Maps for Personal Protective Equipment Detection.”** The work examines a bounded engineering question: how consistently a fixed object detector's **target-matched perturbation sensitivity maps** rank image regions when the occlusion grid changes between 8×8 and 4×4, and how that consistency depends on the occlusion replacement operator.

Using an unchanged 17-class RF-DETR Small checkpoint, I evaluated class-exact detection outcomes on **459 original-source Validation images**, obtaining micro-F1 **0.8706** against the current single-curator annotated reference. The original exploratory spatial study contained ten target detections in eight development-exposed images. A subsequent **separately frozen diagnostic extension** evaluated **48 preselected, eligible and correctly matched detections in 24 development-exposed Validation images**, with 4,984 hosted model requests logged through a pre-request call ledger. Of these 48 targets, **45** yielded estimable grid-pair coefficients; mean Spearman rho was **0.6490**, mean Kendall tau-b **0.5197**, and mean top-four region overlap **66.7%**. Three maps retained undefined coefficients because of ambiguous same-class target matching.

The larger experiment also compared neutral gray occlusion with Gaussian-blur fill. Across **14 valid paired operator comparisons**, the mean Spearman coefficient was **0.6943** for gray fill and **0.4811** for blur fill. A frozen subset of eleven scorable targets yielded **264 valid deletion/insertion curves**, with favorable saliency-ranking AUCs relative to ten-seed random-order averages; the ranking was computed and assessed using related detector perturbations, so the contrast is an internal, non-independent diagnostic and not evidence of independent explanation fidelity or method superiority. A retrospective audit further showed discrete deletion-AUC floor saturation for ten of eleven evaluable targets at both grid resolutions, limiting discrimination among early-loss rankings. The selection excludes missed objects, lower-confidence or undersized detections, and unmatched false positives; the results are not representative of all PPE detection outcomes. The older and newer samples were **not pooled**, because of differences in selected targets and image transport encoding.

I consider these measured constraints on XAI-map resolution and operator dependence relevant to careful use of object detectors in engineering inspection and image-based diagnostic workflows. I explicitly distinguish the study's focus from published detector explanations such as D-MFPP (Andres et al., 2024, *Results in Engineering*, 24, 103498). Neither D-RISE nor D-MFPP was executed as a direct experimental comparator. This manuscript does **not** present a new detector architecture, architecture-independent robustness, independently acquired field-site validation, worker-level PPE compliance measurement or verified safety outcome.

The original Y-PPE source corpus and detector are reused research resources described in earlier publications, including the 2025 decision-system study and the 2026 detector comparison. The historical detector evaluation and the present current-reference perturbation diagnostic address distinct endpoints. The present article reports different empirical endpoints. As the sole author, I confirm that the current cross-grid XAI results have not previously been published as a research article. A derived reproducibility archive has been deposited in Zenodo. The manuscript was previously submitted to Results in Engineering (RINENG-D-26-27147) and transferred to Array. Exclusive consideration will be confirmed by the author at submission.

Thank you for considering the manuscript.

Sincerely,

**Ezzaldeen Al-Tayar**  
Faculty of Engineering and Information Technology  
Taiz University, Taiz, Yemen  


---

The author has deposited a reproducibility archive in Zenodo (version v1, https://doi.org/10.5281/zenodo.24489644). The intended archive supports offline numerical recomputation and figure regeneration from derived data; full hosted inference reproducibility is not asserted. Deposited-file correspondence and license scope are being verified before submission.

**Internal release gate — remove before submission:** Author-confirmed funding, competing interests, contribution roles, author's account of photography agreement and organizational non-objection and AI-disclosure authorization are recorded in the manuscript. Author now confirms sole-author eligibility, prior-resource reuse rights, no additional related publications or prior dissemination of current results, and the provider's no-role statement. Institutional ethics determination (including absent guardian permissions where applicable), research-use consent applicability and documented permission scope, approved archive/license checks, figure reuse review, final AI-assisted content review, postal/portal verification and final author approval remain pending. No submission authorization granted.
