# SRAC-PPE — Canonical project status

**Current audit:** [CP-05 cross-repository closure audit, 30 December 2026](AUDIT_CP-05_2026-12-30.md). Stage 00 and Stage 03 are closed for their defined deliverables; Stages 01, 02, 06 and 10 remain partial; Stages 04–05 are blocked; 07–09 and 11–12 are planned; Stage 13 is not started. The CP-05 search found no canonical SRAC-PPE manuscript in Drive; after that audit, a new private protocol-stage working master v0.1 was created on 30 December 2026. It is a newly integrated derivative, not a recovered historical v3 file. The separate SEER-PPE manuscript remains excluded. Project remains **NOT SUBMISSION-READY**.


**Historical checkpoint [CP-04](CHECKPOINT_CP-04_2026-12-29.md), 29 December 2026. Current controlling audit: [CP-05](AUDIT_CP-05_2026-12-30.md).** The [provenance audit](stage01/2026-12-29/README.md) confirms a shared train–test record in the historical RF v2 export. Exclude historical data from every target split. The one-site [protocol v1.0](stage03/v1.0/PROTOCOL.md) remains frozen at CP-03. Stages 01 and 06 are partial. Stage 02 awaits full verification. Stage 04 needs a permissioned site and a feasible independent sample. Historical entries below retain their original scope.

**Last checked:** 2026-12-29 (Asia/Aden)  
**Lifecycle:** experimental validation preparation; **NOT submission-ready**  
**Research owner:** Ezzaldeen Nabil Ghaleb Obadi Al-Tayar, Taiz University  
**Research title:** *Trustworthy and Risk-Aware Vision Transformers for PPE Compliance Monitoring Under Domain Shift and Limited Data*.

## 1. Research objective
Develop and independently evaluate a worker-level, selective PPE decision policy built on an existing frozen RF-DETR Small detector. Candidate decisions: **CLEAR (visual evidence supports compliance), ALERT, REVIEW**, with **UNDETECTED** accounted for during ground-truth-based evaluation. The key endpoint is wrongly clearing a worker who is actually noncompliant in a context where the PPE is required.

Do not conflate (a) no visible hard hat with (b) an adjudicated occupational-safety violation. A no-helmet label alone does not prove a site-level helmet mandate.

## 2. What is verified as of this update

| Item | Evidence and scope | State |
|---|---|---|
| Proposal and v3 English manuscript | A draft v3 DOCX was inspected locally in the project session: Introduction, Related Work, formal risk objective, proposed methodology, experimental plan, structured *empty* Results section, limitations and references. | Draft prepared; **not** empirical paper |
| Frozen detector | Roboflow model ID `altayyar-0oflt-lafos-qqauz/2`; RF-DETR Small, 17 original classes; 48-image public cross-dataset hosted-inference probe completed. | Inference pathway verified; worker-level and site-level risk evaluation still pending |
| SRAC-PPE prototype | Python risk module, Roboflow parsing/association bridge, CLI and tests exist in the project starter package (v2). | Software prototype |
| Prototype tests | On 2026-10-29, the package's `python -m unittest discover -s tests -v` ran **14 tests, all passing**. | Verified on synthetic/unit scenarios, **not model accuracy** |
| Y-PPE harmonized archive | ZIP inspected locally on 2026-10-29: **1,236 train, 356 validation, 186 test** images, each matched by a label file; total **1,778 images**. | Archive accessible; structural counts confirmed |
| No-helmet support | 113 train, 40 validation, **14 test** `no_helmet` object annotations. | Verified *object* annotations; not independent, adjudicated worker violations |
| Existing related baseline | The prior project repository documents earlier YOLO11m and harmonized cross-domain studies. | Prior work; not new SRAC-PPE evidence |

The 14 test no-helmet annotations are insufficient for a strong 5% worker-level false-clearance risk claim, even ignoring within-image dependence and the need for context-specific ground truth.

### Prior audit caveat
Earlier project-session visual inspection reported some cross-split related scenes and contextually ambiguous no-helmet images. Those observations should be independently reproduced, logged by acquisition group, and adjudicated before accepting this archive as an independent evaluation benchmark. Hash-unique images can still depict the same scene.

## 2A. Newly verified audit and methodological readiness (2026-10-29)
- [Dataset evidence audit](DATA_AUDIT_2026-10-29.md): full ZIP/manifest integrity checks passed for **1,778** image–label records; no exact-byte cross-split duplicates, **one within-training exact duplicate**, and two *unadjudicated* dHash<=4 train–validation candidate pairs. These checks do **not** prove source-scene independence.
- Nine-class Y-PPE test has **14 no-helmet object annotations in 12 images**; this is not an independent-worker violation sample.
- [Experimental protocol v0.2](EXPERIMENT_PROTOCOL.md): frozen decision ontology, independent sampling, fair matched-review baselines and risk endpoints are drafted **but not preregistered or empirically validated**.
- [Annotation codebook v0.1](ANNOTATION_CODEBOOK.md): specifies context-verified worker/helmet-required labels, blind double annotation and explicit indeterminate states; **no independent human labels have been completed**.
- [Finite-sample planning](tools/risk_budget.py): exact one-sided Clopper–Pearson / 2M Bonferroni feasibility requires **115** independent violations for zero FC errors at 5%, or **159** for one error, under the candidate protocol.
- [Prototype software audit](CODE_AUDIT_2026-10-29.md): corrected a reproduced CLEAR-coverage denominator error in a **local working copy** and passed **15/15** tests; originally distributed ZIP is **not yet patched**.
- [Related-work collision audit](NOVELTY_AUDIT.md): identified direct 2024–2026 overlaps in uncertainty-aware PPE worker review, context-sensitive rules, detection calibration, cross-site generalization and general risk-control theory. Novelty requires strong empirical proof, not naming components.

## 2B. New independently checked gates (2026-10-29, second-pass)
- [Cross-split pHash + visual audit](SCENE_LEAKAGE_AUDIT_2026-10-29.md): 4 related train–test pairs, **3 unique test images**; 2 related train–valid pairs, **2 unique validation images**. The test/validation files are now listed in [quarantine candidate manifest](QUARANTINE_CANDIDATES_2026-10-29.csv) pending source-family adjudication; original ZIP must remain immutable. Candidate pHash pairs alone are not proof; these six were visually reviewed. This **reopens** the independence gate for the 1,778-image nine-class ZIP, without retroactively invalidating a separately frozen cleaned corpus.
- [Group independence gate](tools/group_independence_gate.py) rejects cross-split acquisition group overlap, SHA-256 overlap and unknown provenance; **8 local synthetic tests passed**. A [GitHub Actions quality-gate workflow](../../.github/workflows/srac-ppe-static-checks.yml) was added (the actual remote run result has not yet been verified).
- [Local risk code regression](CODE_AUDIT_2026-10-29.md): the corrected local v2 package now passes **19/19** unit tests. An [applyable patch](software/patches/0001-fix-coverage-denominator.patch) is committed, **but the original distributed ZIP remains unchanged**.
- A synthetic end-to-end v3 CLI smoke test also succeeded (120 fabricated calibration violations and one fabricated test policy disagreement); the revised UC measure captured the erroneous NOT_REQUIRED. **No target worker-level labels, frozen RF-DETR inference or empirical risk-control results have been produced.**

## 2C. Open deployment-knowledge issue
- The originally distributed v2 prototype uses a shared `ppe_required` Boolean for runtime decisions and offline risk truth. This is **potential leakage if derived from retrospective GT**. The study requires [strict policy/GT separation](EXPERIMENT_PROTOCOL.md#b2-strict-anti-leakage-interface-contract-critical-prerequisite). A [research-only patch](software/patches/0002-separate-runtime-policy-and-ground-truth.patch) and revised local tests now demonstrate this separation; **24 local unit tests pass, but archived v2 ZIP and data producers have not been migrated**, so the end-to-end gate remains OPEN.
- Unknown policy requirement routes to REVIEW for detected workers, not silently to `False`. Erroneous `NOT_REQUIRED` on a true violation contributes to revised UC risk. The interface is locally prototyped and tested; full provenance and downstream compatibility remain **OPEN**.

## 2D. Public cross-dataset image-level inference probe (2026-11-15; exploratory only)

- The frozen 17-class RF-DETR Small model was run through hosted inference on **48 images** from the test split of the public [Construction-PPE dataset](https://universe.roboflow.com/disitech-0pg5l/construction-ppe-unha4-5njlk): 1,416 total images (1,132 train / 143 validation / 141 test).
- Sample construction: all 24 test images with GT metadata `Person + no_helmet`; plus 24 of 103 `Person + helmet` images without a `no_helmet` tag, selected by ascending FNV-1a 32-bit hash of `SRAC20261110:` plus provider image ID. All 48 inference requests returned results.
- Model `altayyar-0oflt-lafos-qqauz/2`; hosted inference confidence 0.25, overlap 0.50. GT `no_helmet` was compared with predicted `No Hard Hat` at image level.
- At the 0.25 cutoff, 22/24 positive-stratum images contained at least one predicted `No Hard Hat` box (91.7%; nominal two-sided exact 95% CI 73.0–99.0%). One of 24 comparison images also contained a predicted `No Hard Hat` box (4.2%; nominal exact CI 0.1–21.1%). This is **label discordance**, not a validated false-positive rate.
- Post-hoc filtering of the original 0.25 predictions at 0.50 and 0.75 retained 20/24 and 15/24 positive-stratum images, respectively; the comparison stratum remained 1/24 at both. These are descriptive sensitivity checks, not prospective threshold selection.
- Machine-assisted visual review suggested two positive-stratum images were non-construction scenes (soccer child; stage performer with casual cap), while the discordant comparison image appeared to include a second bareheaded person omitted from the absence-class labels. This is not qualified human adjudication.
- A three-image predicted-box geometry screen examined 10 head-equipment boxes: 9 had a unique predicted-person candidate, 1 was ambiguous between two candidates, and none was unmatched using a top-40%-of-person-box containment heuristic. This is not validated worker association.
- This is **cross-dataset image-level feasibility only**. Model training-source overlap, true site independence, worker identity, helmet mandate, all-worker GT, and source-cluster independence are unresolved. No calibration, FC/UC risk estimation, R_AC estimation, baseline comparison, or cross-site claim follows.

See [the full public-safe progress report](PROGRESS_UPDATE_2026-11-15.md) and [aggregate probe summary](EXTERNAL_IMAGE_LEVEL_PROBE_SUMMARY_2026-11-15.csv).

## 3. Scientific definitions and guardrails
- **FC risk:** `P(CLEAR | true violation requiring PPE)`.
- **Accepted-CLEAR violation proportion (R_AC):** `P(true violation requiring PPE | decision = CLEAR)`. This is not controlled by an FC bound and requires a representative all-worker test sample; a stratified case-control image sample cannot estimate it.
- **UC risk (revised after policy/GT separation):** `P(CLEAR or UNDETECTED or erroneous NOT_REQUIRED | true violation requiring PPE)`.
- **Risk-controlled decision:** fixed detector, score mapper, evidence gate and a pre-specified finite threshold grid; conservative upper confidence bounds on a separate target-domain risk-calibration set.
- **Assumptions:** suitable independent acquisition units, accurate worker-level labels, correct PPE-required context, no calibration/test reuse and well-defined target population.
- **No guarantee across sites** from a bound calibrated at one site. Two dataset sources do not automatically constitute verified independent construction sites.
- **Risk targets in the draft are illustrative research parameters**, not validated legal safety thresholds.

## 4. Current critical path

Apply the [single-site protocol](stage03/v1.0/PROTOCOL.md) and its [sampling rules](stage03/v1.0/DATA_DICTIONARY.md). Confirm that an authorized, time-bounded site frame can yield 500 fit groups and the two independent quotas of 400 and 300 positive index workers. Do not count repeat scenes as fresh trials. Stop if support or provenance is inadequate.

1. **Freeze the genuine target evaluation population:** identify independent construction-site/camera/acquisition groups and permission to use field images.
2. **Freeze inference provenance and audit source overlap:** preserve the authorized hosted-inference path for the frozen 17-class RF-DETR, verify detector training-source overlap against the external test images, and never publish secret API tokens.
3. **Create worker-level ground truth:** complete worker inventory (including people not detected), helmet present/worn status, visual observability, person–helmet association and whether a helmet is required.
4. **Check leakage and sample support** before assigning target score-calibration, risk-calibration and final-test groups.
5. **Run frozen inference** and retain prediction provenance, class map and thresholds; separately map 17-class outputs to the intended worker-level task.
6. **Evaluate baselines before the proposed method:** detector-only, fixed-confidence, score calibration, selective human review and ablations.
7. **Calibrate site-specific risk**, report when no feasible threshold can be supported; do not hide abstention or missed workers.
8. **Independent final test:** report FC/UC risk, violation recall, automation coverage/review burden, ECE/Brier as appropriate, risk–coverage, latency, uncertainty intervals, failure cases and site-specific breakdowns.
9. **Novelty audit vs related published risk/calibration/PPE systems**; update manuscript only when grounded results exist.

## 5. Items expressly NOT completed
- A 48-image public cross-dataset image-level probe is now available; it is not an independent worker-level, risk-calibration, or verified cross-site evaluation.
- No finalized worker-level regulatory/context ground truth.
- No actual target-site risk-calibration results or validated 5% guarantee.
- No SRAC-PPE improvement established vs competitive baselines.
- No independent multi-site test established.
- No submission-ready Q1 manuscript.

## 6. Requests that would unblock the critical path
- A permissioned independent construction-site collection with site/camera/acquisition-group provenance and a documented overlap audit against the detector's training sources.
- A reproducible independent image dataset with documented collection/site groups and true worker-level safety context.
- Expert adjudication of helmet requirement and ambiguous/occluded workers.

**Update policy:** change this file only when a new step is actually verified; include date, source, method, and limitations. See [SYNC_PROTOCOL.md](SYNC_PROTOCOL.md). The 15 November public-safe evidence snapshot is [here](PROGRESS_UPDATE_2026-11-15.md).


## 2026-12-28 update — author publication audit
- Initial author-publication audit completed; see [audit report](AUTHOR_PUBLICATION_AUDIT_2026-12-28.md), [CSV register](AUTHOR_PUBLICATION_REGISTER_2026-12-28.csv), and [SRAC overlap matrix](AUTHOR_OVERLAP_MATRIX_2026-12-28.md).
- Eight author-associated conference/journal outputs identified in accessible 2025–2027 records; the 2026 master's thesis is listed separately. Seven DOI records have accessible publisher/institution/index corroboration; the Results in Engineering record is confirmed from the author's ScienceDirect screenshot, while DOI resolver/Crossref, complete byline and online-first year remain to be checked.
- Core prior-work citations: RF-DETR decision system (2025), X-RF-DETR (2025), YOLOv11m vs RF-DETRs (2026), BIM-integrated explainable PPE (2026), and cross-domain YOLO11m reliability (issue dated March 2027). BIM/digital-twin risk papers are contextual, not PPE algorithm evidence.
- SRAC-PPE's novelty boundary has been narrowed: no first-claim for PPE detection, RF-DETR/YOLO comparison on Y-PPE, detector-XAI integration, BIM-XAI PPE integration, multi-seed PPE evaluation, or cross-domain PPE evaluation.
- Conference proceedings have no journal quartile. No Results in Engineering Q1 status is asserted; verify Scopus/SJR/JCR by year and category before target-journal claims.
- Existing empirical gates remain open: independent source/site provenance, worker-level ground truth, source overlap, real risk calibration, final independent test and matched baselines. This bibliographic audit does not change empirical readiness.


## 2026-12-28 update — Related Work and Research Gap v1.0
- Added [Related Work and Research Gap draft](RELATED_WORK_AND_RESEARCH_GAP_v1.0_2026-12-28.md) and [claim-to-evidence matrix](CLAIM_EVIDENCE_MATRIX_v1.0_2026-12-28.csv).
- The targeted 2026 literature update identifies direct overlap from Sentry–Judge (worker-level absence detection and uncertainty-gated SAM 3 verification), TCSS-Net (worker-level topology, multiple uncertainty sources, counterfactual robustness and manual review), and Akhazhanov et al. (video-group splits, three seeds, temperature scaling and operational-condition analysis). Cross-site construction/PPE detection and context/rule-based compliance are also established in Seong et al., Wang et al., CA4PPE and Yi et al.
- Revised candidate gap: PPE-specific finite-sample certification/feasibility of conditional false-clearance and uncontained-violation risks, with missed-worker and erroneous NOT_REQUIRED accounting, runtime-policy/GT separation, independent target-domain violation sampling, and an explicit NO FEASIBLE THRESHOLD outcome. This is not a new general-purpose risk-control theorem.
- Added protocol clarification: standard CP/Bonferroni bounds require the independent sampling model and target calibration/test exchangeability. They do not guarantee arbitrary unseen-site risk. Weighted LTT/risk control is an established comparator if covariate-shift assumptions can be justified.
- No new worker-level annotations, target-site inference, risk calibration, or SRAC-PPE empirical result was generated. Existing evidence gates remain OPEN; project is NOT submission-ready.

 
## 2026-12-28 — master execution roadmap and checkpoint CP-02
- Added [ROADMAP_MASTER_2026-12-28.md](ROADMAP_MASTER_2026-12-28.md), the canonical numbered execution sequence from Stage 00 to Stage 13, with deliverables, dependencies and evidence-based exit criteria.
- Added [CHECKPOINT_CP-02_2026-12-28.md](CHECKPOINT_CP-02_2026-12-28.md), a frozen snapshot of the project state before the next stage.
- Created [GitHub tracking issue #20](https://github.com/EZZALDEEN049/Y-PPE-Detection-RFDETR/issues/20) to track stages and blockers.
- Current stage position: Stage 00 governance verified; Stage 01 provenance audit partial; Stage 02 Related Work/Research Gap draft complete but final verification pending; Stage 03 protocol freeze and preregistration is next; Stages 04–05 remain blocked by independent target data and worker-level adjudication.
- This planning update does not create empirical evidence or close any validation gate. Lifecycle remains **EXPERIMENTAL VALIDATION PREPARATION — NOT SUBMISSION-READY**.


## 2026-12-28 update — [CP-03](CHECKPOINT_CP-03_2026-12-28.md) and Stage 03 registration

Protocol, data dictionary, split plan, change history, reference code and reproducibility checks are available in the [record and checks](stage03/v1.0/). Registration commit [9bb8a2e70eb6eb30fe4b0cc4659cece25971807d](https://github.com/EZZALDEEN049/Y-PPE-Detection-RFDETR/commit/9bb8a2e70eb6eb30fe4b0cc4659cece25971807d). The 23 local tests cover statistical and synthetic cases only. They do not close the canonical software, target data or external verification gates. The one-site design supersedes any prior broader inference language. The study remains **NOT submission-ready**.

## 2026-12-29 update — [CP-04](CHECKPOINT_CP-04_2026-12-29.md) and historical evidence

The [provenance audit](stage01/2026-12-29/README.md) separates source images, generated variants, object counts and index-worker violations. Three historical reports were rechecked against their archived digests. One exact overlap pair is sufficient to reject a claim of exact split separation for that export. The target site remains unassessed. See the [publication and competitor checks](stage01/2026-12-29/sources.md) for the P08 year distinction and unresolved publisher checks.

The [decision module](stage01/2026-12-29/policy_bridge.py) is a tested research component for preprocessed proposals. Its 18 software tests and the 23 registered tests passed separately. No independent data, field run, fitted threshold, benchmark or human adjudication was obtained. The public evidence commit is [826c48c8778f28d00c0af429f92c8006043c106f](https://github.com/EZZALDEEN049/Y-PPE-Detection-RFDETR/commit/826c48c8778f28d00c0af429f92c8006043c106f).


## 2026-12-30 — Stage 04 readiness preparation

Stage 03 is already registered and frozen at v1.0; no duplicate protocol work was performed. Added the [Stage 04 site access and feasibility gate](stage04/README.md) and [intake schema](stage04/INTAKE_SCHEMA.csv). These documents prepare the evidence needed but do not close Stage 04. No authorized site, ethics determination, source inventory, independence map or sample-yield evidence has been supplied. The registered F/C/T quotas remain fixed unless a prospective amendment is approved before confirmatory access. Automatic CLEAR remains disabled; the project is NOT submission-ready.

## 2026-12-30 — live Roboflow metadata cross-check

The connected Roboflow project metadata was read without changing the project. It confirms that the exact frozen model ID `altayyar-0oflt-lafos-qqauz/2` remains a finished RF-DETR Small model trained from dataset version 2. The project now also lists versions 3 and 4; these are not substituted into the registered study. Version 2 reports 5,577 generated images (4,875 train, 468 validation, 234 test), while the current project source inventory reports 2,327 images (1,625/468/234); augmentation-expanded export counts must not be confused with source-image counts. Seventeen class names are returned, including Persons, Hard Hat and No Hard Hat, but no authoritative numeric ID mapping or prediction-response payload was obtained. Platform model-card metrics are historical metadata, not SRAC-PPE evidence. See [live provenance cross-check](stage01/2026-12-30/ROBOFLOW_LIVE_PROVENANCE_CROSSCHECK.md). Stage 01 remains PARTIAL; Stage 04 remains BLOCKED; no inference or training was run.


## 2026-12-30 — Private Drive manuscript synchronization (post-CP-05)

A private Drive workspace was created in the authorized university account. A new editable protocol-stage main manuscript, v0.1, and a private synchronization register were created and read back. The full manuscript and private Drive identifiers remain restricted; no private URL or unpublished manuscript text is committed here. The v0.1 document is a newly integrated derivative of the verified SRAC-PPE protocol, research-gap, provenance and progress records; it is not a recovered or byte-identical copy of the historical local v3 DOCX. See the public-safe [Drive synchronization addendum](DRIVE_SYNC_ADDENDUM_2026-12-30.md).

The working title is narrowed to *Worker-Level Risk Calibration for Selective Safety-Helmet Decisions with a Frozen RF-DETR Small Detector: A Single-Site Evaluation Protocol*. This reflects the registered one-site design and one frozen detector. The manuscript Results remain intentionally unpopulated. The storage/synchronization task does not close Stage 10 or any experimental gate. CP-05 readiness states remain unchanged; the project is **NOT SUBMISSION-READY**.


## 2026-12-30 — Alternative C selected: public image-level calibration feasibility

The researcher selected the public-dataset alternative after confirming that no authorized construction site is available. A separate feasibility audit is now recorded in [Alternative C feasibility and data audit](stage04/ALTERNATIVE_C_FEASIBILITY_2026-12-30.md).

**Scope boundary:** the alternative is an image/object-level study of confidence calibration and detection-level selective prediction under cross-dataset shift. It is not the registered worker-level, site-policy, false-clearance study. Stage 03 v1.0 and the original site-access gate remain preserved and unchanged; no F/C/T data are created under that protocol.

**Evidence added:** the complete Y-PPE-h9-v2 Drive archive was inspected and its SHA-256 matched the Drive metadata; 1,778 image/label pairs and 9,471 retained instances were verified. The audit also reconciled the existing Construction-PPE-h9-v2 derivative, prior G06 YOLO11m cross-domain study, Stage 11A sensitivity subsets, and the 48-image RF-DETR exploratory probe.

**Data decision:** Y-PPE-h9-v2 is not an independent target test set for the frozen Y-PPE-trained RF-DETR model. Construction-PPE-h9-v2 is prior-work/development-exposed and is not a clean new confirmatory benchmark. Two new Roboflow public candidates were identified (Construction Site Safety v30 and APD v2); their export metadata is ready, but their raw archives have not yet been downloaded and audited. SH17 remains optional secondary data pending archive and license verification.

**Current state:** conditional GO for external data acquisition and protocol design; NO-GO for confirmatory inference. No new inference, calibration, selective-prediction experiment, or empirical performance claim was produced. The next gate is **Stage 04-R — Public Dataset Acquisition, Provenance, and Annotation Feasibility**.

## 2026-12-31 — Stage 04-R import attempt and capacity blocker

The researcher authorized import of Construction Site Safety v30 and APD PPE v2 into the connected Roboflow workspace. Live project/version metadata was rechecked and both YOLOv8 exports were marked ready (82.155119 MB and 161.227758 MB, respectively). The public-project fork operation was attempted, but Roboflow rejected it with the hard workspace limit of 10,000 images. A fresh workspace listing confirmed that the same six pre-existing projects remained and that neither candidate was imported. No partial import was observed; no existing project or data were deleted or modified.

The detailed gate record is [Stage 04-R Roboflow import and metadata gate](stage04/2026-12-31_ROBOFLOW_IMPORT_AND_METADATA_GATE.md). The workspace contains multiple ALTAYYAR-named projects, but their provenance and dependencies have not been mapped; no deletion or archival was attempted.

**Annotation-count correction:** the earlier provisional statement that Construction Site Safety had 193 unannotated images is withdrawn. The current project-level metadata returned unannotated=0 for both candidates, but this does not establish version-specific completeness. Public Universe image searches returned project-wide records across versions (3,033 Construction Site Safety records; 1,161 APD records), and sampled records included empty annotation arrays. The exact version-30 and version-2 annotation completeness remains unresolved until the exact exports are inspected.

**Current state:** source/version/license/split metadata and export readiness are verified; import, archive transfer, SHA-256, label-file audit, image-level duplicate audit, and version-specific annotation completeness remain blocked. No confirmatory inference, calibration, or threshold selection is authorized. Next action is to obtain increased Roboflow image capacity or connect a separate workspace with sufficient quota. Do not delete existing projects to force the import without a separate explicit authorization. Project remains **NOT SUBMISSION-READY**.


## 2026-12-31 — CP-06 workspace capacity and duplicate-candidate audit

The [CP-06 audit](AUDIT_CP-06_2026-12-31.md) and [Roboflow workspace capacity audit](stage04/WORKSPACE_CAPACITY_AUDIT_2026-12-31.md) record a new non-destructive inventory of the connected `softyyemen` workspace. Workspace-wide search returned 11,461 Source records across six projects, with one project membership per Source. The sum of project image counts is 11,462 because the Y-PPE research project reports one additional project image not returned in its Dataset search.

Two 2,327-image ALTAYYAR copies have complete filename–dimension signature-set agreement with the model-bearing original (2,303 unique signatures each), but distinct Source IDs and small split-assignment differences. The 2,390-image older variant contains all original unique signatures plus 63 additional signatures. These are metadata-level duplicate candidates only; no image-byte SHA-256 or perceptual-hash verification was possible. The main ALTAYYAR project remains the only one with the frozen RF-DETR version-2 model and other model/version records. No project or image was deleted or modified; Trash was empty.

The two external candidate exports remain ready (Construction Site Safety v30: 717 images; APD v2: 670 images), but Roboflow refuses the fork because of its 10,000-image workspace limit. No candidate import or archive transfer was completed. The preferred next action is a separate Roboflow workspace with sufficient quota; do not delete existing projects without content-level verification, dependency review and explicit authorization.

The original Stage 03 worker-level protocol v1.0 remains frozen and unchanged. Alternative C remains a separate image/object-level track. Stage 04-R is still BLOCKED; no training, inference, calibration, threshold selection or empirical performance result was produced. Project remains **NOT SUBMISSION-READY**.
