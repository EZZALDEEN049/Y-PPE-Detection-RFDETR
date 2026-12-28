# SRAC-PPE checkpoint CP-03

**28 December 2026. Stage 03 design frozen by the repository route. No field validation.**

Previous checkpoint [CP-02](CHECKPOINT_CP-02_2026-12-28.md). The protocol was registered in commit [9bb8a2e70eb6eb30fe4b0cc4659cece25971807d](https://github.com/EZZALDEEN049/Y-PPE-Detection-RFDETR/commit/9bb8a2e70eb6eb30fe4b0cc4659cece25971807d) at 2026-12-28 01:51:32 UTC, before any independent target test labels were accessed for this work. This is a prospective GitHub record under [Stage 03](ROADMAP_MASTER_2026-12-28.md). It does not imply an external registry entry, third-party endorsement, site permission or ethics approval.

## Evidence for the design freeze

| Requirement | Record |
|---|---|
| Questions, scope, known historical exposure | [Protocol](stage03/v1.0/PROTOCOL.md), sections 1–2 |
| Independent components, split, quota, blinding | Sections 2–4 and [data dictionary](stage03/v1.0/DATA_DICTIONARY.md) |
| Fixed 17-class model, evidence, triage and scoring | Sections 5–6 and [design](stage03/v1.0/design.json) |
| Hypotheses, exact bounds, multiplicity and stopping | Sections 7–8 and [planning output](stage03/v1.0/planning.json) |
| Comparative policies, robustness and inference | Sections 9–12 and [reference procedures](stage03/v1.0/selection.py) |
| Single release, amendments and reproducibility | Section 13, [change log](stage03/v1.0/CHANGELOG.md), [checksums](stage03/v1.0/SHA256SUMS) and [tests](stage03/v1.0/test_plan.py) |

The SHA-256 of the protocol Markdown is 9e2a5d3f9b7265ad2769c64fa9918901e4c704c10ed0e7604c65fa7d5b76a020. The statistical reference passed 23 local mathematical and synthetic tests. The 24 sample minima were checked against the earlier calculator. All 1,404 boundary decisions agreed between the binomial and beta implementations. None of these checks measured detector accuracy.

## Decisions and limitations

- Primary scope is one site. Draw one index worker in one frame per independent component. Assign 500 fit groups, then blocks of four calibration and three test components. Use the first 400 calibration and first 300 test index violations. Utility uses the first 400 and 300 components without filtering on outcomes.
- The maximum accepted counts are 8 FC and 40 UC in calibration, then 7 FC and 32 UC for the separately locked test. Both criteria, nonzero coverage, the 20% review budget and quality requirements must hold. FC is included in UC. All counts are prospective design criteria.
- **Feasibility remains unverified.** At a hypothetical 10% index-violation yield, 8,095 independent components including fitting would be needed for a 90% probability of meeting both quotas under the model. Repeated frames and recurring workers cannot supply this support. Stop or prospectively redesign if the site cannot meet the design.
- The detector remains the existing RF-DETR Small model altayyar-0oflt-lafos-qqauz/2. No site, training-overlap clearance, data release, worker labels, fitted score, end-to-end inference, trial or performance result is recorded here.

## Next work

Stage 03 is VERIFIED for the protocol and timestamped plan only. Stage 01 remains PARTIAL. Stage 02 remains a targeted draft pending final verification. Stage 04 is BLOCKED pending site permission, source audit and a credible independence and feasibility record. Stage 05 and the confirmatory test remain blocked. Resolve 01 and 02 while checking site feasibility. Do not unseal test data, tune from historical probes or make cross-site claims. All later stages retain their prior statuses.

**Lifecycle remains EXPERIMENTAL VALIDATION PREPARATION. NOT SUBMISSION-READY.**
