# SRAC-PPE | Research progress hub

**Updated:** 2026-12-29  
**Status:** exploratory cross-dataset image-level inference completed / independent worker-level risk evaluation pending  
**Repository visibility:** PUBLIC — publishable research status only

## Research paper
**Title:** Trustworthy and Risk-Aware Vision Transformers for PPE Compliance Monitoring Under Domain Shift and Limited Data

**Working method:** Shift-aware Risk-Adaptive Calibration for PPE Monitoring (SRAC-PPE).

The paper is a **draft**, not an accepted/published article. Scientific novelty, final statistical claims, and journal suitability remain subject to comparative experimental evaluation.

## Project documents
- [PROJECT.md](PROJECT.md) — canonical status, verified facts, limitations, next gates.
- [PROGRESS_UPDATE_2026-11-15.md](PROGRESS_UPDATE_2026-11-15.md) — public-safe record of the 48-image cross-dataset inference probe, failure review, estimands and remaining gates.
- [EXTERNAL_IMAGE_LEVEL_PROBE_SUMMARY_2026-11-15.csv](EXTERNAL_IMAGE_LEVEL_PROBE_SUMMARY_2026-11-15.csv) — aggregate, image-level counts by analysis cutoff; no image IDs.
- [MANUSCRIPT_PROGRESS.md](MANUSCRIPT_PROGRESS.md) — current paper sections and submission-readiness gaps.
- [RESEARCH_LOG.md](RESEARCH_LOG.md) — dated, evidence-qualified progress journal.
- [SYNC_PROTOCOL.md](SYNC_PROTOCOL.md) — rules for future GitHub updates and safe publication.
- [EXPERIMENT_PROTOCOL.md](EXPERIMENT_PROTOCOL.md) — historical draft, superseded by [v1.0](stage03/v1.0/PROTOCOL.md).
- [ANNOTATION_CODEBOOK.md](ANNOTATION_CODEBOOK.md) — worker/helmet mandate and independent ground-truth adjudication codebook.
- [DATA_AUDIT_2026-10-29.md](DATA_AUDIT_2026-10-29.md) — verified image/annotation integrity summary and limitations.
- [SCENE_LEAKAGE_AUDIT_2026-10-29.md](SCENE_LEAKAGE_AUDIT_2026-10-29.md) — additional pHash + visually confirmed split-overlap audit.
- [QUARANTINE_CANDIDATES_2026-10-29.csv](QUARANTINE_CANDIDATES_2026-10-29.csv) — reproducible candidate pairs for immutable split-quarantine.
- [tools/phash_overlap_audit.py](tools/phash_overlap_audit.py) — candidate perceptual-duplicate screening.
- [tools/group_independence_gate.py](tools/group_independence_gate.py) — fail-closed source/session grouping integrity gate, with unit tests.
- [NOVELTY_AUDIT.md](NOVELTY_AUDIT.md) — closest prior work and novelty collision points.
- [CODE_AUDIT_2026-10-29.md](CODE_AUDIT_2026-10-29.md) — software metric bug, policy/GT leakage, and tested research corrections.
- [software/README.md](software/README.md) — sequential patch application, breaking schema change and revised uncontained-risk definition.
- [tools/risk_budget.py](tools/risk_budget.py) — exact finite-sample planning calculator (not empirical performance).

## Frozen starting model
- Roboflow workspace/project: `softyyemen/altayyar-0oflt-lafos-qqauz`
- Model ID: `altayyar-0oflt-lafos-qqauz/2`
- Architecture: RF-DETR Small; original model has 17 classes.
- Model home: https://universe.roboflow.com/softyyemen/altayyar-0oflt-lafos-qqauz

**Do not** treat historical Roboflow metrics or the author's earlier cross-domain YOLO11m results as SRAC-PPE results. A separate harmonized nine-class dataset does not change the frozen model's original 17-class identity.

## Publication/sensitivity policy
This public folder intentionally contains a status snapshot **rather than the full unpublished manuscript or field imagery**. No credentials, private datasets, detailed unpublished manuscript tables, image-level identities, or model weights are mirrored here.

> Research synchronization means explicit verified updates to these files, not automatic streaming of ChatGPT conversation data. See [SYNC_PROTOCOL.md](SYNC_PROTOCOL.md).


## Author publications and citation audit (28 December 2026)
- [Author publication audit](AUTHOR_PUBLICATION_AUDIT_2026-12-28.md) — initial public/project-record audit of 2025–2027 author-associated outputs, source strength and unresolved metadata.
- [Publication register CSV](AUTHOR_PUBLICATION_REGISTER_2026-12-28.csv) — machine-readable bibliographic inventory.
- [Author overlap matrix](AUTHOR_OVERLAP_MATRIX_2026-12-28.md) — prior contributions that must be acknowledged and excluded from SRAC-PPE novelty claims.

The audit is targeted, not a guaranteed exhaustive ORCID/Scopus/WoS census. P08 is supported by the CP-04 publisher proof, DOI redirect and OpenAlex title/DOI match; the exact online-first date and final ScienceDirect/Crossref metadata remain pending. No quartile or Q1 claim is made.

- [Copy-ready IEEE and APA references](AUTHOR_PUBLICATION_REFERENCES_2026-12-28.md) — formatted citation drafts with explicit provisional metadata flags.


## Related Work and Research Gap — updated 29 December 2026
- [Related Work and Research Gap v1.0](RELATED_WORK_AND_RESEARCH_GAP_v1.0_2026-12-28.md) — critical 2024–2026 literature synthesis, manuscript-ready English section, narrowed gap, risk estimands, shift assumptions, and empirical requirements.
- [Claim-to-evidence matrix](CLAIM_EVIDENCE_MATRIX_v1.0_2026-12-28.csv) — claim-by-claim overlap, prohibited novelty claims, required evidence, and status.

The review is targeted, not systematic. The 29 December update adds domain-adaptive non-PPE detection, task-specific/ontology PPE monitoring, rule-aligned scene graphs, context-aware fusion, multi-site harness compliance, multi-category violations and helmet edge benchmarks. The candidate gap is narrowed to the registered dual conditional FC/UC risk estimands and valid acquisition-component inference; novelty remains provisional. No new SRAC-PPE empirical risk results were produced by this review.

- [Literature screening log](LITERATURE_SCREENING_LOG_2026-12-28.md) — dated queries, source ledger, evidence-access limitations, and reproducibility requirements for a future systematic/structured search.

 
## Master execution control — CP-04
- [Master roadmap, Stages 00–13](ROADMAP_MASTER_2026-12-28.md) — sequential gated plan from current state to final submission readiness.
- [Saved checkpoint CP-02](CHECKPOINT_CP-02_2026-12-28.md) — dated snapshot of completed work, current blockers and next action.
- [Master GitHub tracking issue #20](https://github.com/EZZALDEEN049/Y-PPE-Detection-RFDETR/issues/20) — stage tracker and blocker list.
- [CP-03](CHECKPOINT_CP-03_2026-12-28.md) — single-site research design frozen.
- [registered protocol v1.0](stage03/v1.0/PROTOCOL.md) and [record and checks](stage03/v1.0/).

- [CP-04](CHECKPOINT_CP-04_2026-12-29.md) — [provenance audit](stage01/2026-12-29/README.md) and [publication and competitor checks](stage01/2026-12-29/sources.md). The exact historical train–test overlap precludes an independence claim for that export. All target partitions remain separate from historical data.

**Current position.** Stage 03 is complete for the time-stamped repository plan. Stage 01–02 checks remain open. Stage 04 awaits a viable permissioned site. Lifecycle remains **NOT SUBMISSION-READY**.


## Latest execution update — 29 December 2026

- [Cumulative execution register](CUMULATIVE_EXECUTION_REGISTER_2026-12-29.md) — append-only stage ledger and evidence-backed execution history.
- [CP-04 execution audit](EXECUTION_AUDIT_AFTER_CP-04_2026-12-29.md) — detailed technical audit, unresolved model/data/field gates and publisher correction status.
- [Stage 02 Scopus/WoS search protocol](STAGE02_DATABASE_SEARCH_PROTOCOL_2026-12-29.md) — reproducible database queries and screening rules. Prepared but NOT RUN; authenticated database exports are still required.
- [Stage 01 sources](stage01/2026-12-29/sources.md) and [title/DOI check table](stage01/2026-12-29/titles_and_dois.csv) — author-publication evidence and explicit limits.
- [Stage 03 registered protocol v1.0](stage03/v1.0/PROTOCOL.md) — frozen statistical design; do not amend after seeing test outcomes.

**Current checkpoint:** CP-04 / PARTIAL. The expanded GitHub Actions workflow has passed on the latest tested code/evidence branch head; this verifies the registered software tests and file digests only. Site permission, independent target frame, data overlap clearance, full detector/worker integration, annotation, calibration and confirmatory evaluation remain OPEN or BLOCKED. The PR is draft/unmerged. **NOT SUBMISSION-READY.**
