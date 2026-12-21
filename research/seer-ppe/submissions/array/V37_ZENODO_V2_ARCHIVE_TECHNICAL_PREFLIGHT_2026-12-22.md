# V37 — Zenodo v2 archive technical preflight
Date: 2026-12-22
Input: user-uploaded `PPE_Cross_Resolution_v2.zip` and `Zenodo_v2_Metadata.txt`
Disposition: **TECHNICAL PREFLIGHT PASS; DRAFT NOT CREATED; PUBLIC RELEASE HOLD**

## File identity
- ZIP size: 778,538 bytes
- MD5: `192b56d3c3f439e77a58fe90e3d3898b`
- SHA-256: `0dc9d2e5703bd47b4fe47e72b54c090633429418483cea16349c78be087f8863`
- ZIP entries: 44 regular files, 0 directories
- ZIP integrity test: PASS (no corrupt member reported)
- No path traversal entries observed.
- SHA256SUMS.txt contains 43 file digests, matching the other 43 archive files; the manifest does not hash itself. All 43 listed hashes recomputed and matched; only SHA256SUMS.txt is intentionally not self-listed.

## Contents
- Four main figure PDFs and ten supplementary figure PDFs (14 vector PDFs).
- One additional Figure_4.svg conceptual schematic.
- S2.12 deletion-floor diagnostics and S2.13 raw-score non-additivity data.
- CSV/JSON/JSONL tables, data dictionary, README, analysis scripts, requirements and component license texts.
- No original photographs or detector weights present in the file inventory.
- Target/image identifiers are pseudonymous aliases (I01–I24, T01–T48, etc.) according to the data dictionary; pseudonymization is not a guarantee of anonymity.

## Executed offline reproduction
Extracted to a temporary directory and executed the two documented commands without any model/API calls:
1. `python -B analysis/reproduce.py` — exit 0, output status PASS.
   - TP 3297, FP 806, FN 174
   - Precision 0.8035583719; Recall 0.9498703544; micro-F1 0.8706099815
   - Target mean 0.6489788815; image mean 0.6507583876
   - Paired gray mean 0.6942587985; blur mean 0.4810924370
   - AUC count 264; successful calls recorded 4984
2. `python -B analysis/check_diagnostics.py` — exit 0.
   - Historical checks passed (99 computed AUCs, one undefined; A5/A6 means verified).
   - S2.12 passed: 11 curves / 264 AUCs / deletion floor results.
   - S2.13 passed: 960 regions and four summary groups; paired image bootstrap reproduced.

The Python startup emitted a non-fatal spreadsheet-runtime warmup traceback from the ambient execution environment; both target scripts nevertheless returned exit code 0 and their own explicit PASS messages. This environment warning is recorded and is not represented as a failure of the archive scripts.

## Metadata and licensing review
- Metadata text identifies resource type Dataset, title, v2, creator, affiliation, ORCID, abstract and eight keywords.
- The ZIP LICENSE.md explicitly scopes CC BY 4.0 to eligible derived numerical CSV/JSON/JSONL records and MIT to original Python analysis code.
- LICENSE.md explicitly grants no separate reuse license for figures or accompanying prose and excludes third-party photographs/assets, model weights, hosted services and identifying records.
- Therefore do **not** select a single blanket CC BY 4.0 license for the entire ZIP. Zenodo's license guidance explicitly supports declaring multiple licenses for mixed-license uploads; enter both CC BY 4.0 and MIT and describe their component scope in the record description. Do not imply that figures/prose have been separately licensed unless rights are documented.
- Author's rights to all derived data and figures have not been independently verified. This technical preflight is not a legal rights clearance.
- No source photographs or detector weights were found in the archive. Privacy review is still needed for residual risk from pseudonymous data and metadata.

## Zenodo action status
- No Zenodo UI/API action was performed; no draft was created and nothing was published.
- The Zenodo record URL could not be inspected through the available web reader, so the current version number and New version availability were not independently confirmed.
- User must open the existing record, confirm v1 is the latest published version, choose New version, upload this ZIP only, enter metadata and both component licenses, and Save draft.
- Do not publish until rights, privacy and institutional release checks are approved.
- After publication, use the specific-version DOI in reference [24] and the data availability statement; keep the concept DOI only if the manuscript intends to cite the evolving record.

## Decision
**Technical ZIP integrity: PASS. Offline reproduction: PASS.**
**Metadata/license-scope clarification: REQUIRED. Rights/privacy clearance: OPEN. Zenodo draft: NOT CREATED. Public publication: HOLD.**
