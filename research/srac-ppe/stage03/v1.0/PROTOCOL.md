# SRAC-PPE research protocol v1.0

**Single-site assessment of automated safety helmet decisions**

Stage 03, 28 December 2026. Prospective research protocol and statistical analysis plan for Shift-aware Risk-Adaptive Calibration for PPE Monitoring (SRAC-PPE). The versioned repository record fixes the design before target testing. It conveys no site permission, ethics determination or authorization to deploy.

## 1. Research question and decision

Can a frozen RF-DETR Small detector and a selective decision rule meet both prespecified error limits at one construction site while clearing some workers and referring at most 20% of person proposals for review? This study evaluates the decision process offline. No worker may be exposed to a hazard to generate examples.

| Question | Prespecified answer criterion |
|---|---|
| RQ1. Risk and utility | Require upper limits at or below 5% for false clearance (FC) and 15% for uncontained violations (UC), positive CLEAR coverage and the review cap in both partitions. |
| RQ2. Comparison | Test whether SRAC reduces FC or UC against a selective rule under comparable review demand. Report coverage and false alerts alongside the contrasts. |
| RQ3. Label demand | Estimate how often the calibration rule finds a feasible threshold as the violation budget changes. |
| RQ4. Failure mechanisms | Quantify missed people, incorrect exemptions, ambiguous visual evidence and policy errors. Component analyses are exploratory. |

### Contribution and prior exposure

The proposed contribution is a test of whether two worker-level risk limits and a nonzero clearance rate are jointly attainable in a specified population. A single clearance can meet the coverage rule, so report its magnitude before drawing conclusions about utility. The detector, exact bounds and multiple-testing methods are existing tools. The study makes no priority claim for those components.

The earlier 48-image exploratory probe and the 14 no-helmet annotations in 12 historical test images informed planning only.[^cp] Neither collection enters fitting, calibration or confirmation. No target test labels were accessed in preparing this protocol. No model-performance result is reported here.

## 2. Target population and independence

The target is a random worker encounter drawn by the procedure below at **one** authorized construction site. The inventory includes people without a visible head and those whose role or equipment is unclear. Inference about violations is restricted to workers with a confirmed role, an applicable helmet rule and an adjudicable wearing state.

### Site selection before sampling

Use the first site in the dated permission log that grants the required research access, has documented task and zone rules, allows independent review and clears source-overlap screening. Resolve tied dates by ascending preassigned site code. Freeze the site code, full period, shifts, work zones, camera roster, recording cadence and capture exclusions in a restricted intake record before sampling. Do not select footage for visible violations or detector activity.

Include all authorized recording windows in that frame. Exclude unavailable permission, corrupt or unreadable media and unmappable provenance before scoring. Log counts and reasons. Uncertain overlap enters quarantine. If exclusions undermine representativeness, limit reporting to the observed frame and withhold confirmation.

### Acquisition components

Link all records sharing a source video, camera session, continuous work episode, overlapping event across cameras, repeated worker or related scene family. Use transitive connected components. A new filename, camera angle or time gap alone cannot establish independence. Use source logs, exact hashes, perceptual screening and blind visual review. Keep linkage keys with the custodian. Where recurrence cannot be ruled out, merge plausible matches or withhold binomial inference.

Each eligible component has equal sampling weight. Select one frame uniformly among frames with a confirmed worker and then one confirmed worker uniformly in that frame. Freeze the inventory and identifiers before viewing mandate or wearing labels. Never redraw for a miss, ambiguity or an ineligible outcome.

**Scope.** This estimates risk for a group-weighted index worker. A worker in a dense scene can have less sampling weight than one in a sparse scene. Site-wide worker-hour prevalence and performance at other sites require different designs.

## 3. Partitioning and access control

An independent custodian assigns immutable ASCII identifiers before randomization. Rank by the ascending SHA-256 hex digest of the seed, domain and IDs joined by a vertical bar. Exclude that character from IDs. Use seed SRAC-PPE-v1.0-20261228. Break digest ties by identifier. Record the input manifest and the resulting ranks. Do not regenerate identifiers or seeds.

Use domain split with component ID, frame with component and frame IDs, and worker with component, frame and worker IDs. Take the first ranked eligible frame and worker. This reproducible pseudorandom ordering requires identifiers assigned independently of outcomes.

| Partition | Allocation and allowed information |
|---|---|
| Historical sources | Exclude detector training, previous probes, related scenes and development records from all three target partitions. |
| F. Score fitting | First 500 ranked components. Fit the score on eligible index workers only. Freeze coefficients and software before opening C. |
| C. Risk calibration | Assign the first four components of every subsequent complete seven-component block. Use the first 400 qualifying index violations. Use the first 400 components regardless of outcome for utility. |
| T. Independent test | Assign the other three components in each block. Use the first 300 qualifying index violations and the first 300 components for utility. Seal T until the entire C decision is locked. |
| Reserve | Log the last incomplete block. Never use it for replacement, fitting or threshold selection. |

### Stopping rule

The frame closes on its precommitted date. Count only index violations in rank order, blind to model decisions. A utility prefix is the specified initial sequence of groups before any filtering by outcome. A prefix worker can inform both risk and utility within one partition. No other index worker from the same component can enter the analysis. Never pool C and T. No repeated testing, error-dependent extensions, substitution of another worker or reassignment of spare records is allowed.

A quota shortfall produces **insufficient support**. Preserve all counts. Withhold the confirmatory claim and keep automatic clearance disabled. Any revised study needs a prospective version and fresh protected test data.

## 4. Reference standard and exclusions

Two trained readers independently enumerate people and draw visible-person boxes on selected frames. They receive no algorithm output or runtime decisions. Include missed, occluded and partially visible workers. Resolve inventory disagreements before the index draw. Do not select the worker using a prediction or a helmet label.

On the sampled frame, readers independently code the work role, task, location, head visibility, equipment identity, wearing and applicable mandate. A third qualified reviewer adjudicates disagreements from authorized evidence. Preserve initial labels, adjudicated values, reasons, reviewer codes and timestamps. Unresolved evidence stays unresolved.

| Offline state | Required evidence |
|---|---|
| Violation | Confirmed worker, helmet required by independent task or zone evidence, and reliably observed absence of a worn helmet. |
| Compliant | Confirmed worker, helmet required and helmet worn on that worker’s head. A carried helmet is insufficient. |
| Not required | Evidence establishes that the rule does not apply. Keep the person in the inventory. |
| Indeterminate | Unknown mandate or a worker under a mandate whose wearing state cannot be established. Occlusion by itself cannot establish absence. |

### Quality checks

Head visibility is visible, partial, not visible or unresolved. Wearing is worn, not worn or uncertain. Record association as matched, conflict, multiple, unmatched or not assessable. Incorrect fit and fastening are outside this binary endpoint. Log unresolved roles separately and exclude them from the confirmed-worker draw. Unresolved inventory completeness blocks confirmation.

Before adjudication, report unmatched reader boxes, raw agreement, category marginals and unweighted Cohen’s kappa for role, requirement, wearing and final state on paired records. Use the matching rule in Section 5. Report undefined kappa when expected agreement is one. Retain counts for each reader and adjudication rate.

No imputation enters the primary analysis. If more than 10% of index states in either fixed utility prefix are indeterminate, report the findings descriptively. This research quality rule cannot establish that missingness is random.

## 5. Detector, association and fitted score

Freeze the original 17-class RF-DETR Small model altayyar-0oflt-lafos-qqauz/2. The three relevant outputs are Persons, Hard Hat and No Hard Hat.[^probe] Preserve the full native class map. Use confidence 0.25 and overlap 0.50, original input dimensions and orientation-corrected coordinates. No augmentation, extra suppression, retraining or tuning on C or T is permitted.

Archive raw responses, the authorized model version, preprocessing, provider parameters, request times and checksums. An unverified version, failed inference, class mismatch or unapproved upload blocks the primary run. A valid response with no persons constitutes a real detection miss for every reference worker in that frame.

### Runtime visual evidence

For each person, take the top 40% of the box. A helmet or no-helmet box is a candidate if its centre lies inside that region, including the boundary. Accept only one candidate linked to exactly one person. Ambiguous or conflicting candidates invalidate evidence for every affected person. A person box must be at least 64 pixels high and the equipment box at least 8 pixels on its shorter side. Reject upper regions touching any image boundary. These are research proxies for visibility. Never read a human visibility code at runtime.

### Worker score

Let x equal the equipment confidence for No Hard Hat and its negative for Hard Hat. On F, use detected, evidence-valid index workers with a known required outcome. Code violation as 1 and compliance as 0. Fit logistic regression with an intercept and one slope by minimizing summed binary log loss plus half the squared slope. Use natural logs, no class weights and an unpenalized intercept. Set p to the logistic transform of the fitted linear predictor. Require at least 20 cases of each class, a positive slope, finite coefficients and a maximum absolute gradient below 0.000001. Otherwise stop.

### Offline matching

Keep only person pairs with intersection over union at least 0.50. Maximize one-to-one match count, then total overlap, then choose the lexicographically first sorted list of identifier pairs. Match against the entire inventory before evaluating index workers. Retain excess proposals in the workload calculation.

## 6. Decision order and estimands

Runtime inputs consist solely of a prospectively documented policy source and the observed proposal features. Resolve conflicting, missing or undated policy evidence to UNKNOWN. A separate evaluator joins the frozen decisions to the sealed reference inventory.

| Priority | Applied rule |
|---|---|
| Offline miss | No matched person proposal gives UNDETECTED even if a zone policy would grant an exemption. This state exists only in evaluation. |
| 1. Policy | UNKNOWN gives REVIEW. A documented exemption gives NOT_REQUIRED. Continue only when the rule is REQUIRED. |
| 2. Evidence | Failed visual evidence or absent fitted score gives REVIEW. A malformed numerical score invalidates the run. |
| 3. Decision | A score of at least 0.80 gives ALERT. A score at or below the active clearance threshold gives CLEAR. All remaining cases give REVIEW. |

Let V denote an adjudicated violation and D the worker outcome at the active threshold. Let U be the event that the worker receives CLEAR, UNDETECTED or NOT_REQUIRED. Count each violating worker once per policy in the risk sample.

$$R_{FC}=P(D=\mathrm{CLEAR}\mid V)$$

$$R_{UC}=P(U\mid V)$$

$$R_{AC}=P(V\mid D=\mathrm{CLEAR})$$

**False clearance.** FC is the probability of CLEAR given V. Its numerator counts confirmed violations that the system cleared.

**Uncontained violation.** UC is the probability of CLEAR, UNDETECTED or NOT_REQUIRED given V. Its numerator equals FC errors plus missed violators plus erroneous exemptions. The events are disjoint. A valid ledger always has FC at most UC.

**Violation recall.** Count ALERT among all V. REVIEW indicates referral only. Recall plus the referral fraction among V plus UC must equal one. A referral provides no evidence of completed intervention or prevented injury.

**Risk among cleared workers.** AC is the probability of V given CLEAR. Estimate AC only on the representative T utility prefix with complete worker inventory, resolved outcomes for every cleared index worker and at least one such clearance. The denominator includes all cleared index workers, even those with a verified exemption. Otherwise report AC as not estimable. An FC bound alone cannot establish AC.

## 7. Calibration and independent confirmation

The two co-primary null hypotheses state that FC is at least 0.05 and UC is at least 0.15, respectively. Each alternative is strictly below its limit. These are research tolerances. They have no regulatory status.

### Exact limits and multiplicity

For k errors among n independent violations, compute the one-sided Clopper–Pearson upper limit at tail probability d.[^exact] For k below n, use the beta quantile with probability 1 − d and shape parameters k + 1 and n − k. At k = n > 0 the limit is one. At n = 0 the risk is undefined and the rule fails. Compare unrounded limits. Equivalently, the binomial lower-tail probability at the risk limit must be at most d.

| Stage | Family of bounds | Tail per bound | Maximum FC and UC counts |
|---|---|---|---|
| C, 400 violations | Two risks across nine thresholds | 0.05 / 18 | 8 and 40 |
| T, 300 violations | Two risks for one locked policy | 0.05 / 2 | 7 and 32 |

Each row has separate 95% simultaneous coverage under its sampling assumptions. No joint 95% confidence statement covers both rows. The error counts must separately satisfy their respective limits. The calibration grid is 0.02, 0.05, 0.10, 0.15, 0.20, 0.30, 0.40, 0.50 and 0.60.

### Selection and failure

On C, retain thresholds meeting both bounds, the quality rule, positive coverage and the 20% review cap. Maximize the number of known required workers cleared on the fixed prefix. Break ties by fewer reviews, then the smaller threshold. Undefined utility fails. Store all nine rows and the selected rule before T access.

If no threshold qualifies, record **NO FEASIBLE THRESHOLD** and keep T sealed. Suppress CLEAR, send its candidates to REVIEW and preserve other routes. Misses and false exemptions can still produce UC. On T, apply the locked rule once. Report both bounds even if one fails. An unmet limit, failed quality rule, zero coverage or excessive demand precludes the combined success claim. Do not choose another threshold from T.

## 8. Sample size and single-site feasibility

These calculations use hypothetical risks and contain no field observations.

### Conditional minima by observed count

| Errors in that endpoint | C for FC | C for UC | T for FC | T for UC |
|---|---|---|---|---|
| 0 | 115 | 37 | 72 | 23 |
| 1 | 159 | 51 | 110 | 35 |
| 2 | 196 | 63 | 142 | 46 |
| 3 | 231 | 74 | 173 | 56 |
| 5 | 296 | 95 | 230 | 75 |
| 10 | 443 | 144 | 364 | 119 |

These minima cannot be used as stopping rules. The 400 and 300 targets are rounded design choices that give at least 95% joint passage in each split under the first hypothetical scenario below. No scenario is a prevalence estimate or a forecast.

| Assumed FC | Assumed UC | C passes both | T passes both |
|---|---|---|---|
| 1% | 7.5% | 95.51% | 97.19% |
| 2% | 10% | 39.08% | 57.05% |
| 3% | 12% | 4.75% | 14.88% |

For a fixed rule with risks f and u, the FC count is binomial with n trials and probability f. Given j FC errors, the additional UC count is binomial with n − j trials and probability (u − f) / (1 − f). Sum over passing j and additional counts. The calculation excludes threshold selection, operational constraints and comparative power.

### Acquisition demand

Let q be the chance that an independent component yields an adjudicated index violation. For b complete blocks, multiply the probabilities of at least 400 successes in 4b trials and at least 300 in 3b trials, each with probability q. At 90% joint quota probability, the minimum totals including F are **15,725** groups at 5%, **8,095** at 10% and **4,280** at 20%. These counts assume independent draws and exclude fit failures. If the site cannot support the design, report a feasibility study or preregister a different study before testing.

## 9. Comparators and review demand

Use the same raw detections, eligibility checks, prospective mandates, evidence rules, reference matching and sample order for every policy. Replace only the final score decision. For a valid required proposal, the raw class rule gives ALERT for No Hard Hat and CLEAR for Hard Hat. Common mandatory gates take precedence. B0, B1 and B3 do not use p.

| Policy | Frozen procedure |
|---|---|
| B0. Raw decision | Apply the raw class rule without optional review. |
| B1. Fixed confidence | Apply the raw class rule when equipment confidence is at least 0.80. Otherwise refer. |
| B2. Fitted score | Clear at p ≤ 0.20, alert at p ≥ 0.80 and refer the middle band. |
| B3. Selective review | Rank certainty by the lower of person and equipment confidence. Use the raw class rule at or above a cutoff, otherwise refer. Match the cutoff on C. This is the primary comparator. |
| B4. SRAC-PPE | Use Section 7. Never switch to another policy after an unfavorable outcome. |
| B5. Learn then Test | Use the fixed-sequence rule below on both losses. Report its native operating point.[^ltt] |
| B6. Conformal risk control | Use the FC-only expected-loss rule below. Record UC at the resulting threshold.[^crc] |

**B5.** In ascending grid order, take the larger of the two exact lower-tail binomial probabilities evaluated at the corresponding null boundaries. Continue while this value is at most 0.05. Stop at the first failure and keep the last passing threshold. The maximum tests the union of the nulls. The order is prespecified.

**B6.** Take the largest threshold satisfying (FC errors + 1) / (n + 1) ≤ 0.05, with a no-clear endpoint. FC loss is nested as clearance becomes stricter. This comparator targets expected FC. The UC loss can remain positive with no clearance. Neither comparator can borrow B4’s test bounds. If a rule has no passing threshold, disable its clearances and label it infeasible.

## 10. Utility and paired comparisons

Calculate utility on the fixed, unenriched prefixes. Give numerators, denominators and missing counts. An empty denominator yields an undefined estimate.

| Measure | Denominator and numerator |
|---|---|
| CLEAR coverage | Among index workers with a known required outcome, count CLEAR. Missed workers remain in the denominator. |
| REVIEW demand | Among all person proposals in prefix frames, count REVIEW, including unmatched and duplicate proposals. Also report reviews per frame and the fraction referred among detected index workers. |
| Missed workers | Among all confirmed index workers, count UNDETECTED. Report the same proportion separately among violations. |
| False alerts | Among known required compliant index workers, count ALERT. Report exemptions and policy disagreements separately. |

### Matching the review budget

B4 sets the reference C review fraction. For B3, search cutoffs from 0.00 to 1.00 in steps of 0.01. Keep rates at most 20% within two absolute percentage points of B4. Minimize the absolute gap, then the review rate, then the cutoff. Lock before T. If no match exists, report an unmatched comparison without a superiority claim.

Report native B0, B1, B2, B5 and B6 results. For descriptive matched variants of B1 vary its confidence cutoff on the B3 grid. For B2 refer when the absolute distance from 0.50 is below a width from 0.00 to 0.49 by 0.01, alert at or above 0.50 outside the band and clear below it outside the band. Apply the same matching rule. Use only native B5 and B6 points to preserve their definitions.

On T require both review fractions at most 20% and a gap no larger than two points for a matched claim. Show actual gaps even if matching fails. Never retune using T. Report alerts, coverage, referral counts and correctly cleared compliant index workers per prefix frame beside the risks. Measure workload in proposals. A matched rate cannot establish equal review times or human effectiveness.

## 11. Statistical analysis and robustness

### Confirmatory family

For FC and UC separately, compare B4 with B3 on the same 300 T violations. The null for each risk difference, B4 minus B3, is zero or higher. Let a count B4-only errors and b B3-only errors. Report the difference (a − b) / 300 and the exact lower-tail probability of at most a successes in a + b fair Bernoulli trials. Set the probability to one if there are no discordant pairs. The conditional test can be conservative.[^paired]

Test the two secondary hypotheses only if both T primary nulls are rejected and the operational and matching criteria hold. Apply Holm at 0.05 to both, testing the smaller probability at 0.025 before the other at 0.05.[^holm] If the family cannot open, show descriptive differences only. Restrict any claim to the specific endpoint and comparator. No minimum power for superiority is assumed. Do not claim overall dominance.

### Uncertainty and sensitivity

Report descriptive two-sided 95% exact intervals for individual index proportions. For paired differences give a conservative 95% interval by subtracting opposing endpoints of two 97.5% exact intervals on the two discordant cell probabilities. For proposal ratios and descriptive all-worker summaries resample whole components in pairs across methods, 10,000 times. Use percentile limits at 2.5% and 97.5%, linear interpolation. Flag undefined replicates and withhold bootstrap limits if any are undefined. Never use bootstrap limits to replace the primary bounds.

For fitted probabilities in valid, matched, known required T prefix workers, report squared-error mean, a reliability table and count-weighted absolute calibration error in ten equal-width bins, left-closed with 1 in the final bin. Show empty bins, sample support and missing scores.

Report risk counts by camera, visibility, worker count (one or multiple), height below or at least 128 pixels and shift. Suppress percentages below 20 observations and restrict small cells to the private audit where needed. These strata cannot modify the primary decision.

## 12. Sensitivity analyses and interpretation

### Label demand and ablations

On C only, draw 1,000 independent random permutations of its 400 positive units. Take nested prefixes of 25, 50, 75, 100, 115, 159, 200, 300 and 400. Recompute both bounds and the decision at each size, holding the utility prefix fixed. Report the feasible fraction, median coverage and review among feasible runs, and reasons for infeasibility. Report the separate cost of the unchanged utility labels. Permutations describe one sample’s sensitivity. They cannot create new independent evidence.

Use NumPy PCG64 with seed 20261228 for budget permutations and seed 20261229 for component bootstrap. Sort by recorded rank first. Resample indices jointly for all compared methods. Keep a record of seeds and ordered inputs.

For ablations on C, vary one component at a time. Use the selected rule or, if none qualified, report diagnostic curves on the grid. Assign a shared candidate to the nearest upper-region centre by pixel distance, referring ties. Separately drop the size and border filters, replace fitted scoring by B1, or calibrate only t = 0.10 with two bounds. Keep the primary analysis intact. Report the effect of removing misses or exemptions from UC as arithmetic undercounting. Do not implement those omissions as safety policies.

For FC and UC on the fixed T prefix, treat all indeterminate cases first as violations and then as nonviolations. Give worst-case fractions by adding only uncertain errors to the numerator and denominator, and best-case fractions by adding only uncertain nonerrors to the denominator. Do not import these cases into the quota sample.

### Distributional limits

The detector’s source may differ from the target site. Exact inference requires independent, identically distributed target components and the same conditional violation law for C and T. Exchangeability alone does not imply independent Bernoulli trials. Audit changes in camera, mandate, work phase and collection scheme. Document unexplained differences. If common sampling or independence is untenable, withhold confirmation. No weighted correction is planned. Such an extension would require new support, density-ratio and uncertainty assumptions.[^shift]

## 13. Registration, audit trail and release

### Prospective record

The first commit containing this protocol, design configuration, dictionary and statistical checks is the Stage 03 repository registration under the project roadmap.[^road] Identify the version by its full commit and file hashes. Preserve the prior CP-02 snapshot. The registration covers the analysis design. A site, permission record, human assessments and field results are still outstanding.

| Before proceeding to | Evidence required |
|---|---|
| Acquisition | Restricted site record, applicable ethics determination, permission, retention and deletion plan, viable independent sampling frame, camera and policy provenance. |
| Fitting | Source audit, component and partition manifest, complete inventory, blind adjudication, immutable labels, tested class mapping and model access. |
| Calibration | Model, code and dependency versions, test log, fitted coefficients, verified isolation of retrospective fields and reproducible prediction manifest. |
| Test release | Sealed T record, C grid and all comparator settings, decision and timestamp. The custodian permits a single evaluation. Hash predictions before joining T labels. |
| Reporting | Versioned counts, uncertainty, model and run identifiers, failure log, deviations, signed review of evidence and controlled data availability statement. |

### Change control

Record the previous and new identifiers, UTC time, responsible person, reason, affected analyses, data already viewed and impact of every amendment. Preserve failures. Any change to eligibility, endpoints, split, thresholds, matching or inference is a new version. If T information has been revealed, revised claims need a fresh independent test.

Store only public-safe method records, code and aggregate results in the public repository. Protect site and worker keys, source media, individual labels and access records. The analysis cannot authorize live decisions. Publish null results, failed thresholds and inadequate support with the same prominence as favorable findings.

[^cp]: SRAC-PPE project, [Checkpoint CP-02](https://github.com/EZZALDEEN049/Y-PPE-Detection-RFDETR/blob/8615dae256b63262f193a1fc1c1a279e466704db/research/srac-ppe/CHECKPOINT_CP-02_2026-12-28.md), December 28, 2026, section 2.
[^probe]: SRAC-PPE project, [External image-level probe](https://github.com/EZZALDEEN049/Y-PPE-Detection-RFDETR/blob/8615dae256b63262f193a1fc1c1a279e466704db/research/srac-ppe/PROGRESS_UPDATE_2026-11-15.md), November 15, 2026, inference settings and class map.
[^exact]: C. J. Clopper and E. S. Pearson, [The Use of Confidence or Fiducial Limits Illustrated in the Case of the Binomial](https://doi.org/10.1093/biomet/26.4.404), Biometrika 26, no. 4 (1934), 404–13.
[^ltt]: A. N. Angelopoulos et al., [Learn then Test: Calibrating Predictive Algorithms to Achieve Risk Control](https://doi.org/10.1214/24-AOAS1998), Annals of Applied Statistics 19, no. 2 (2025), 1641–62.
[^crc]: A. N. Angelopoulos et al., [Conformal Risk Control](https://arxiv.org/abs/2208.02814), ICLR 2024, theorem 1.
[^paired]: M. W. Fagerland, S. Lydersen and P. Laake, [The McNemar Test for Binary Matched-Pairs Data: Mid-p and Asymptotic Are Better than Exact Conditional](https://pubmed.ncbi.nlm.nih.gov/23848987/), BMC Medical Research Methodology 13 (2013), 91, equations 3–4.
[^holm]: S. Holm, [A Simple Sequentially Rejective Multiple Test Procedure](https://www.jstor.org/stable/4615733), Scandinavian Journal of Statistics 6, no. 2 (1979), 65–70.
[^shift]: D. C. Almeida et al., [High Probability Risk Control Under Covariate Shift](https://proceedings.mlr.press/v266/almeida25a.html), Proceedings of Machine Learning Research 266 (2025), 133–52.
[^road]: SRAC-PPE project, [Master execution roadmap](https://github.com/EZZALDEEN049/Y-PPE-Detection-RFDETR/blob/8615dae256b63262f193a1fc1c1a279e466704db/research/srac-ppe/ROADMAP_MASTER_2026-12-28.md), December 28, 2026, Stage 03.
