# E1-L1 independent scientific review package — 30 December 2026

**Decision requested:** independent scientific review of the frozen V4.4 bounded L1 candidate.  
**Current gate:** HOLD — no independent reviewer decision has been received.  
**Training/inference authorization:** NOT GRANTED.

## 1. Review scope

The reviewer is asked to assess whether V4.4 is defensible for a **finite-cohort, paired descriptive study under the ratified L1 image-nonidentity scope**. L1 is not statistical independence, acquisition-session independence, site independence, or evidence of external generalization. The reviewer must not infer those stronger properties from the technical audit.

The independent reviewer must be separate from the study's data curation, audit implementation, analysis, and manuscript decision-making. The reviewer must disclose relevant conflicts and confirm what evidence was actually inspected.

## 2. Frozen evidence

1. Protocol: `E1_COMMON_CLEAN_DATASET_PROTOCOL_v1.2_L1.md`.
2. Researcher ratification: `E1_L1_RATIFICATION_2026-12-07.md`.
3. Risk policy: `E1_V44_RISK_DISPOSITION_POLICY_2026-12-07.md`.
4. Executed audit report: `E1_V44_L1_EXECUTED_AUDIT_2026-12-07.json`.
5. V4.4 builder: `tools/e1_l1_rebuild_v4_4.py`.
6. Workflow run: [47729039417](https://github.com/EZZALDEEN049/Y-PPE-Detection-RFDETR/actions/runs/47729039417).
7. V4.3 parent workflow: [47718754124](https://github.com/EZZALDEEN049/Y-PPE-Detection-RFDETR/actions/runs/47718754124).
8. Artifact preservation record: `E1_EVIDENCE_ARCHIVE_REGISTER_2026-12-30.md`.
9. Current status and full repository audit: `STATUS_CHECKPOINT_2026-12-30.md` and `GITHUB_REPOSITORY_AUDIT_2026-12-30.md`.

The two V4.4 runner replicas completed successfully. The 30 December readback verified ZIP CRCs, exact manifest/ledger reconciliation, 42 exclusions and 741 annotations between V4.3 and V4.4, no additions, identical retained manifest rows, and unchanged Test membership. Four JSON evidence members were byte-identical across the two V4.4 replicas. The original raw V4.4 dataset ZIP itself is not included in those CI artifacts; its archival remains open.

## 3. Required independent checks

The reviewer should independently inspect the evidence, not merely accept this summary.

### A. Protocol and estimand
- Is the L1 scope accurately defined and consistent with the proposed finite-cohort estimand?
- Are claims explicitly limited to image nonidentity under the specified signatures and perceptual screen?
- Are claims of statistical independence, site/session independence, external validity, and population superiority excluded?

### B. Reproducibility and data integrity
- Are the source/version lineage, builder commit, workflow, expected counts, and SHA-256 chain sufficiently traceable?
- Are the V4.3-to-V4.4 exclusions reconciled exactly to the exclusion ledger?
- Are all retained rows unchanged and is Test membership/bytes preserved?
- Is the absence of a retained raw V4.4 ZIP appropriately disclosed?

### C. Exclusion policy and residual risks
- Are the 42 additional V4.4 exclusions proportionate to the documented risk rules?
- Are the cumulative exclusions and 1,145-label reduction disclosed, including possible representativeness effects?
- Are 173 ordinary source-candidate rows retaining both sides and 11 priority Validation images described as unresolved rather than certified independent or confirmed leakage?
- Is the TimePhoto filename-collision policy described as conservative ambiguity containment, not proof of a common session?

### D. Taxonomy and measurement
- Is “No Safety Attire” treated strictly as the legacy reference category, without semantic relabelling as a verified occupational-safety judgment?
- Are the 17 used classes and six target measurement classes consistently mapped?
- Are class support and the effect of exclusions transparently reported?

### E. Test exposure and inference
- Is historical Test exposure disclosed?
- Are Test data excluded from tuning, threshold selection, checkpoint selection, and model development?
- Are the proposed analyses descriptive and paired at the image level, without unsupported acquisition-level inference or p-values?

## 4. Known limitations that must remain visible

- L1 does not establish acquisition/session/site independence.
- No new raw-image visual adjudication was performed in the V4.4 round.
- Filename-based candidate relationships are incomplete and are not proof of pixel identity or source lineage.
- The Test split is historically exposed, although its V4.4 membership and bytes were preserved.
- The conservative exclusions may remove genuinely distinct images and alter class/split representativeness.
- “No Safety Attire” is a literal legacy class, not a semantically validated PPE-compliance label.
- The raw V4.4 ZIP is not yet in the controlled archive.

## 5. Reviewer independence and decision record

The reviewer must complete every field below. The researcher or assistant must not fill reviewer fields on the reviewer's behalf.

- Reviewer full name:
- Role, affiliation, and relevant expertise:
- Independence statement (not involved in curation, implementation, analysis, or manuscript decisions):
- Conflict-of-interest declaration:
- Date:
- Evidence files and artifact replicas actually inspected:
- Review method (including whether the reviewer independently recomputed any hashes/counts):
- Decision: **ACCEPT RESTRICTED L1 / REVISE / REJECT**
- Blocking findings:
- Required corrections and evidence:
- Scope of any conditional acceptance:
- Signature or authenticated institutional approval reference:

A blank or unsigned form is not a review. An internal assistant review, two CI replicas, or a researcher ratification is not a substitute for an independent human scientific decision.

## 6. Gate consequences

- **ACCEPT RESTRICTED L1:** record the signed decision, close E1-L1 only for the defined finite-cohort scope, and proceed to E2 eligibility testing. This does not authorize training.
- **REVISE:** resolve all blocking findings, version the protocol/data derivative if membership or policy changes, repeat affected audits, and request reviewer re-check.
- **REJECT:** do not use V4.4 for the proposed primary comparison; redesign the data and estimand before E2.

## 7. Current disposition

`E1-L1 = HOLD`; `E2 = HOLD`; `E3 = HOLD`. No training or inference is authorized.