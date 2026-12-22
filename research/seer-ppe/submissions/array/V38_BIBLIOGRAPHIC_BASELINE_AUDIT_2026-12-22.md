# V38 — Bibliographic Finalization: Baseline Audit
Date: 2026-12-22
Target journal: Array (Elsevier)
Author-confirmed target manuscript title: *Cross-Resolution Consistency of Target-Matched Perturbation Sensitivity Maps for Personal Protective Equipment Detection*
Repository: EZZALDEEN049/Y-PPE-Detection-RFDETR
Branch inspected: `research/v30-progressive-xai-2026-11-22`

## 1. Scope and method
Read-only inspection of the current `research/seer-ppe/MANUSCRIPT_MASTER.md` and prior reference audit `V36_F_PRIMARY_REFERENCE_AND_IMAGE_RIGHTS_GATE_2026-12-21.md`. No DOI or bibliographic field has been invented. No experiment, model inference, training, dataset edit or archive publication was performed.

## 2. Critical source-of-truth discrepancy
The current file `research/seer-ppe/MANUSCRIPT_MASTER.md` does **not** carry the author-confirmed Array title. It is headed:
`SEER-PPE: Perturbation-Based Sensitivity and Cross-Resolution Analysis of a Fixed RF-DETR PPE Detector`.
It also contains 17 numbered/reference-list entries in its References section, not the previously reported 24-reference bibliography. Its current abstract and content describe the SEER-PPE fixed RF-DETR study, which appears scientifically related, but title identity and version lineage must be reconciled before this file is treated as the submission master.

A targeted repository code search for the exact author-confirmed title and for a V38/Zenodo [24] bibliography did not return a separate indexed manuscript file. This is not proof no such file exists in other branches, commits, unindexed assets, or archive folders; it means the currently inspected master cannot be assumed to be that exact title/version.

**Decision:** Do not rename the current master or overwrite its content. First locate the exact Array submission version and prove its lineage to the 24-reference audit and S1/S2 files.

## 3. Bibliographic items visible in current master
The current master contains these author/publication entries and methodological sources:
- Al-Tayar et al. (2025a), DASA, DOI 10.1109/DASA68193.2025.11499131.
- Al-Tayar et al. (2025b), DASA, DOI 10.1109/DASA68193.2025.11498849.
- Al-Tayar et al. (2026a), eSmarTA, DOI 10.1109/ESMARTA70636.2026.11652079.
- Al-Tayar et al. (2026b), eSmarTA, DOI 10.1109/ESMARTA70636.2026.11652190.
- Other entries include Adebayo et al. (2018), Barlybayev et al. (2026), Bouguessa et al. (2026), Di Renzo et al. (2026), Fong & Vedaldi (2017), Hooker et al. (2019), Kendall (1938), Paes et al. (2024), Petsiuk et al. (2018), Robinson et al. (2026), Spearman (1904), Vaghani (2026), Yi et al. (2026).

The visible list is 17 entries. It does not contain a Zenodo [24] entry in this file, so the previously discussed reference [24] must belong to another manuscript/version or another bibliography file. Do not insert a guessed Zenodo citation into this master.

## 4. IEEE primary-source verification status
The prior V36-F audit records that exact IEEE Xplore records/final PDFs for:
- DOI 10.1109/ESMARTA70636.2026.11652079
- DOI 10.1109/ESMARTA70636.2026.11652190
were not retrieved in that pass. Secondary metadata corroboration was found, but it is not a substitute for IEEE's primary record. The current master includes complete-looking author lists and conference names but omits page spans for these two eSmarTA entries. Keep these fields flagged pending primary confirmation; do not claim IEEE verification.

## 5. Zenodo reference [24]
The current inspected master does not contain a reference numbered [24] or a Zenodo citation. A prior conversation identifies Zenodo record 24489644 and a proposed v2 draft, but this does not establish a published v2 DOI or prove that the exact Array manuscript bibliography cites it as [24].

Status:
- Existing record identity: previously supplied as https://zenodo.org/records/24489644.
- v2 publication state: not verified in this audit.
- New version DOI: not verified.
- Reference [24] mapping: not present in the inspected master.
- Required action: verify the exact submission manuscript and live Zenodo record/version before editing a reference entry.

## 6. Reference-level issues to resolve after exact master is identified
1. Retrieve the exact target manuscript and its 24-reference list, if that is the intended version.
2. Match every in-text citation to one reference-list entry and vice versa.
3. Verify DOI resolution, title, author order, venue, year, volume/issue/pages/article number from primary publisher/proceedings records where available.
4. For the two eSmarTA records, obtain final IEEE Xplore metadata or the author's final published PDFs; secondary indexes alone remain insufficient for definitive pagination/metadata.
5. Resolve whether Zenodo record 24489644 is the correct dataset/software record for this manuscript, whether v2 was actually published, and which DOI is citable. Do not cite a draft DOI as a published version.
6. Check the author dataset reference: current master describes Clean17 (2,288 images) and the ALTAYYAR public project (2,327 images), but the exact frozen export/version correspondence requires manifest mapping. Keep the dataset citation version-specific.
7. Convert reference formatting only after the exact Array author guide/version and article type are confirmed.

## 7. V38 status
| Item | Status |
|---|---|
| Current repository master located and read | **DONE** |
| Actual reference count in current master | **17, not 24** |
| Exact author-confirmed title match | **NOT FOUND IN CURRENT MASTER** |
| eSmarTA [3]/[4] primary IEEE verification | **OPEN** |
| Zenodo [24] in current master | **NOT PRESENT** |
| Zenodo v2 publication/DOI | **NOT VERIFIED** |
| Full reference cross-check for intended submission master | **BLOCKED until exact master located** |
| Final Array reference formatting | **NOT STARTED; requires exact master and current guide** |

## 8. Decision
**V38 is IN PROGRESS; bibliographic finalization is not closed.** The immediate priority is source-of-truth manuscript identification, not cosmetic bibliography editing. Preserve the current master unchanged and do not invent missing [24] or claim all 24 references are verified.
