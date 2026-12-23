# Cover letter — Array

**To:** Handling Editor, *Array* (Elsevier)  
**From:** Ezzaldeen Al-Tayar — Taiz University, Yemen  
**Subject:** Transferred research manuscript — Cross-Resolution Consistency of Target-Matched Perturbation Sensitivity Maps for Personal Protective Equipment Detection

Dear Handling Editor,

I am completing the existing transfer record for the manuscript entitled **“Cross-Resolution Consistency of Target-Matched Perturbation Sensitivity Maps for Personal Protective Equipment Detection.”** The study examines a focused question in perturbation-based explainable object detection: whether signed, target-matched image-region rankings remain consistent when the regular occlusion grid changes from 8×8 to 4×4, and whether that agreement depends on the replacement operator.

The detector and source annotations were held fixed. A current-reference audit covered 459 development-exposed Validation images and yielded an object-level micro-F1 of 0.8706 against the single-curator reference. A separately frozen diagnostic extension selected 48 eligible target detections from 24 development-exposed Validation images; 45 produced estimable cross-resolution coefficients. Their mean Spearman correlation was 0.6490, mean Kendall tau-b was 0.5197, and mean top-four overlap was 66.7%. Three target maps remained undefined because of ambiguous same-class matching.

In 14 valid paired operator comparisons, mean Spearman correlation was 0.6943 with neutral-gray fill and 0.4811 with Gaussian-blur fill. The deletion/insertion analysis yielded 264 valid curves for 11 targets, but a retrospective audit found deletion-AUC floor saturation in 10 of 11 targets. Accordingly, these curves are reported as within-protocol perturbation diagnostics, not independent evidence of explanation faithfulness.

The manuscript is positioned alongside D-RISE, D-MFPP, BODEM, D-CRISP and recent detection-explanation approaches, including semantic-concept and detection-loss-based methods. It does not introduce a new detector or explanation algorithm and does not claim superiority over these methods: no direct implementation benchmark was conducted. Its contribution is the target-matched, spatially registered comparison of signed response rankings across two fixed grid resolutions and fill operators. The results are conditional on one detector and selected, development-exposed images; they do not establish external-site generalization, worker-level PPE compliance, or safety outcomes.

The source detector and corpus are reused research resources described in the cited prior publications. The present article reports a distinct cross-resolution perturbation endpoint. The manuscript was previously submitted to *Results in Engineering* (RINENG-D-26-27147) and transferred to *Array*. I am completing the existing transferred submission rather than initiating a parallel submission.

Thank you for considering the manuscript.

Sincerely,

**Ezzaldeen Al-Tayar**  
Faculty of Engineering and Information Technology  
Taiz University, P.O. Box 6169, Taiz, Republic of Yemen