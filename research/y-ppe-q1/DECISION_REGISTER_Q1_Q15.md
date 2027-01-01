# Y-PPE Q1 research decision register — Q1 to Q15

[Live execution and review register — opened 1 January 2027](EXECUTION_REGISTER.md) · **E1 HOLD · E2 HOLD · E3 HOLD · Submission NO-GO**

**Last synchronized:** 30 December 2026 (the original researcher choices are preserved; a dated evidence/status overlay is appended below)  
**Canonical proposal:** v3.5.0  
**Scope:** decisions made in the researcher–assistant dialogue and recorded in the project workspace. Approval of a protocol is not evidence that its experiment has been executed.

| Question | Researcher choice | Recorded decision / interpretation | Status |
|---|---|---|---|
| Q1 | E initially | Researcher requested clarification before deciding; subsequent delegated resolution should be checked against the earliest archived decision record before reproducing its full wording. | Initial response recorded; full final wording not reconstructed in this checkpoint |
| Q2 | D | Decision was delegated to the assistant after the researcher requested the scientifically appropriate choice. The exact option text is not reproduced here because it is not present in the current authoritative summary. | Code recorded; exact wording requires archive reconciliation |
| Q3 | C | Combine historical assessment with a newly audited partition where admissible. Historical results remain historical; a new split is conditional on provenance evidence. | Approved |
| Q4 | C | Dual evaluation of reliability/errors: class-wise FNR and pooled missing-PPE FPPI as separate primary descriptive domains; conventional mAP/precision/recall/F1 as supporting metrics. | Approved |
| Q5 | D | A base operating rule selected from Validation, plus a separate sensitivity analysis. Thresholds must not be selected from Test. | Approved; no new admissible threshold values selected |
| Q6 | D | Require the strongest level of independence that can actually be demonstrated: image/file, scene/session, site, or external. Do not overstate the level. | L1 finite-cohort image-nonidentity scope subsequently ratified on 7 December; acquisition/session/site independence remains unverified; formal E1 release pending |
| Q7 | C | Statistical plan conditional on proven independence; paired/group bootstrap, 2,000 draws, seed 20261106, 95% pointwise intervals, explicit rare-class and valid-draw reporting. | Approved; real paired inference not completed |
| Q8 | D | Staged experimental design E0–E6, with acceptance gates before advancing. | E1 V4.4 technical candidate built; independent release pending. E2 not passed; E3 not started |
| Q9 | C | Staged repeated training with a documented resource budget; planned three independent full runs per model (seeds 11, 29, 47) where resources and data eligibility permit. | Prospective plan retained; GPU allocation/resource ceiling not approved; no new training runs |
| Q10 | C | Evidence-integrated originality criteria and Go/No-Go publication gates; a new model comparison alone is insufficient unless it produces defensible new inference. | Approved; Q1 publication gate not met |
| Q11 | D | Structured literature review with two novelty matrices: prior author publications and external literature. | Approved; exploratory corpus, not comprehensive systematic/PRISMA review |
| Q12 | A | Use existing labels without additional human annotation review at this stage. No new human visual tags or inter-rater agreement claims. | Approved; label validity remains a limitation |
| Q13 | E (delegation) | Assistant selected conservative C: keep unweighted class-wise FNR and pooled FPPI separate; do not assign unsupported safety weights. | Approved; no empirical safety weights |
| Q14 | D | Conditional within-Y-PPE subgroup robustness only when existing verified metadata or mechanically derived fields support a predeclared analysis. Primary candidate: apparent GT-box scale. | Conditional design approval; only retrospective RF-only exploratory diagnostic exists |
| Q15 | C | Retrieve both model tracks and verify checkpoint, training exposure, dataset identity, split membership and evaluation eligibility before deciding reuse versus retraining. | Historical archives audited; generic initialization fingerprints recorded; V4.4 candidate built. Native compatibility and E2 remain unresolved; no training |


## Evidence/status overlay — 30 December 2026

This overlay updates execution status without changing the researcher's recorded choices Q1–Q15.

- **L1 amendment:** `E1_L1_RATIFICATION_2026-12-07.md` ratified a bounded finite-cohort L1 scope. L1 means audited image nonidentity under the specified signatures and bounded perceptual screen; it does not establish acquisition/session/site independence or external generalization.
- **V4.4 technical evidence:** workflow run [47729039417](https://github.com/EZZALDEEN049/Y-PPE-Detection-RFDETR/actions/runs/47729039417) completed successfully in two runner jobs. Artifact readback confirmed identical metadata members across replicas and an exact 42-image / 741-annotation V4.3-to-V4.4 exclusion reconciliation, with unchanged retained rows and Test membership.
- **E1 release:** still HOLD because the ratified independent human review record remains blank. Replicated CI jobs and internal review are not an independent scientific attestation.
- **E2:** 25/25 synthetic data/matching contract checks and 14/14 synthetic COCO AP checks passed. The actual V4.4 COCO structural preflight [52644267325](https://github.com/EZZALDEEN049/Y-PPE-Detection-RFDETR/actions/runs/52644267325) completed with zero blockers; all Train/Validation images decoded, Test image bytes were not opened, and the frozen COCO hashes/counts matched. It identified cross-split ID reuse (655 image IDs, 4,239 annotation IDs), requiring split-wise evaluation. Two native adapter runs [52649767755](https://github.com/EZZALDEEN049/Y-PPE-Detection-RFDETR/actions/runs/52649767755) and [52649791765](https://github.com/EZZALDEEN049/Y-PPE-Detection-RFDETR/actions/runs/52649791765) passed actual Train/Validation YOLO and RF-DETR loaders, all 17 class mappings/counts, and per-image box round-trips. Architecture-only head audit [52651540427](https://github.com/EZZALDEEN049/Y-PPE-Detection-RFDETR/actions/runs/52651540427) passed: YOLO11m has 17 class outputs; RF-DETR Small has 17 foreground plus no-object output. Actual V4.4 bbox AP and FNR/FPPI metric-contract fixtures passed in two identical replicas [52652696857](https://github.com/EZZALDEEN049/Y-PPE-Detection-RFDETR/actions/runs/52652696857) and [52652740093](https://github.com/EZZALDEEN049/Y-PPE-Detection-RFDETR/actions/runs/52652740093); these use GT-derived fixtures, not model predictions or performance results. E2 remains NOT PASSED / HOLD pending real prediction integration/serialization (native output fixtures passed in run 52654956644), safe checkpoint compatibility review, actual GPU/runtime/resource qualification, and independent technical review.
- **E3:** no new training, inference, paired predictions, validation thresholds or Test results. Seeds 11, 29, 47 remain planned.
- **Publication:** NO-GO pending E1 release, E2 pass, E3 results, statistical review, manuscript revision and fresh internal review.

For artifact hashes, data-source lineage, manuscript availability and remaining actions, see `GITHUB_REPOSITORY_AUDIT_2026-12-30.md` and `STATUS_CHECKPOINT_2026-12-30.md`.


## Binding cross-question constraints

1. The source data and test annotations remain immutable under Q12 A.
2. Q5 thresholds are model-specific and must be selected from eligible Validation data only.
3. Q6 independence levels are evidence-based; matching image counts or split counts do not prove membership or source independence.
4. Q7 uncertainty resampling must use authenticated acquisition groups when available; image-only resampling is conditional/descriptive if source groups are unknown.
5. Q13 forbids unsupported numeric safety weights and blended risk scores.
6. Q14 subgroup analysis does not establish cross-site or external-domain generalization.
7. Historical thesis, conference, Roboflow, and SEER-PPE outputs must be labeled as historical/reused evidence, not new experiments.
8. Q15 retrieval or export readiness does not equal successful archive download, checkpoint access, matched inference, or a passed E1/E2 gate.

## Decision status

Q14 is the latest fully ratified methodological question. Q15 Option C is now ratified as the execution route, but the retrieval and eligibility work is incomplete. No Q16 should be asked until the current Q15 retrieval and data-identity gate has been advanced enough to identify a genuine unresolved decision.
