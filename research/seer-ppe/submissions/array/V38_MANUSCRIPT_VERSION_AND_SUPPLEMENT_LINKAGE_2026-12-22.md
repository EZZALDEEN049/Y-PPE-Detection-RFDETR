# V38 — Author-confirmed Array manuscript: version identification and supplement linkage
Date: 2026-12-22
Target journal: Array (Elsevier)
Author-confirmed title: *Cross-Resolution Consistency of Target-Matched Perturbation Sensitivity Maps for Personal Protective Equipment Detection*
Repository: `EZZALDEEN049/Y-PPE-Detection-RFDETR`
Branch: `research/v30-progressive-xai-2026-11-22`

## 1. Result — exact submission-review snapshot located
The exact author-confirmed manuscript was located in:
`research/seer-ppe/submissions/array/review/2026-12-22-fb90e99f/`

The folder README explicitly identifies it as the continuation after V36-G and labels it an **author-review snapshot; submission remains on hold**. It contains the exact author-confirmed title and the corresponding manuscript, S1 and S2 sources and outputs. This is the correct version lineage for the Array cross-resolution manuscript. It is distinct from the generic project file `research/seer-ppe/MANUSCRIPT_MASTER.md`, which was not the Array submission master and must not be substituted for this package.

## 2. Source-of-truth mapping
| Role | Exact path |
|---|---|
| Editable manuscript source | `review/2026-12-22-fb90e99f/04_Build/main.md` |
| Editable Supplement S1 source | `review/2026-12-22-fb90e99f/04_Build/s1.md` |
| Editable Supplement S2 source | `review/2026-12-22-fb90e99f/04_Build/s2.md` |
| Reference evidence for [1]–[24] | `review/2026-12-22-fb90e99f/03_Internal/References_24.csv` |
| Source lineage | `review/2026-12-22-fb90e99f/03_Internal/Source_versions.txt` |
| Document QA record | `review/2026-12-22-fb90e99f/03_Internal/QA.json` |
| Export repeatability record | `review/2026-12-22-fb90e99f/03_Internal/Export_repeatability.txt` |
| Build and QA scripts | `review/2026-12-22-fb90e99f/04_Build/build.py`, `qa.py` |
| Submission review decision | `review/2026-12-22-fb90e99f/Review_AR.md` |
| Package checksum manifest | `review/2026-12-22-fb90e99f/SHA256SUMS.txt` |

## 3. Identity and content checks performed
- Exact title in `main.md` matches the author-confirmed Array title.
- S1 explicitly names the same associated manuscript title and contains the historical ten-target experiment and paired maps S1–S10.
- S2 explicitly names the same article and contains the separate 48-target extension, 14 paired fill-operator controls, 11-target randomized-curve comparison, S2.12 deletion-floor audit and S2.13 V42-C1 non-additivity residual analysis.
- Main source contains 24 consecutively numbered references [1]–[24].
- `References_24.csv` contains 24 evidence rows. Reference [24] is explicitly the original Zenodo v1 record, DOI `10.5281/zenodo.24489644`; it is not a citation to a v2 deposit.
- `Source_versions.txt` pins the research source branch and original source commit `fb90e99fdd0f8ea8d08653baffff104bd2e96299`, with original Git blob identifiers for the manuscript, S1, S2 and V42-C residual archive.
- The snapshot includes the four requested Word/PDF outputs: Manuscript.docx, Manuscript.pdf, Supplementary_S1.docx and Supplementary_S2.docx; and 14 separate vector artwork PDFs (four main, ten supplementary).
- The README records 20 pages for the manuscript, 8 pages for S1 and 7 pages for S2. `QA.json` records 6/3/9 editable tables, 7/0/1 display equations, and 4/10/0 embedded pictures respectively, with no unmatched body paragraphs or table cells in the recorded QA.
- `Export_repeatability.txt` records a second LibreOffice export matching the 20-page manuscript PDF pixel-for-pixel at 144 dpi in that environment. It explicitly does not claim Microsoft Word cross-platform rendering verification.
- The package SHA-256 manifest lists the 32 original package members. The README and checksum file are outside that checksum list.

## 4. S2.13 linkage
S2.13 in the exact S2 source is headed **“Exploratory raw-score non-additivity residual analysis (V42-C1)”**. It defines the raw-score residual, reports the gray/blur summaries and the paired 14-target comparison, states the bootstrap interval includes zero, and links to `V42_C_RESPONSE_RESIDUAL_RESULTS_2026-11-30.json`. It explicitly says the analysis is post hoc and does not identify causal or semantic feature interactions. The manuscript discussion and supplementary-material description refer to S2.13. The package README also identifies S2.13 as included. The recorded `QA.json` reports 960 archived region identities checked, 48 target rows, no new inferences and no bootstrap rerun. This is a linkage/record review, not a fresh execution of the numerical QA script in this session.

## 5. Zenodo [24] resolution
The intended manuscript's [24] is **Zenodo v1, DOI 10.5281/zenodo.24489644**. This resolves the source-of-truth question about which identifier the 22 December manuscript snapshot actually cites. It does **not** verify a v2 publication or deposited bytes; the package README explicitly says to keep [24] tied to v1 until a new deposit exists. The earlier V36-G discrepancy note comparing .24489644 with .24489643 remains a historical audit item; do not silently substitute .24489643. Before any citation update, verify the live Zenodo record itself and match the deposited files.

## 6. Important editorial state — preserve, do not erase
The package README and `Review_AR.md` both say **author review only / NO-GO for submission**. The review identifies remaining author sign-off, declarations, image permissions/privacy assessment, Roboflow processing/retention terms, live Array portal inventory, and Zenodo v2 checks. It states that no new inference/experiment was run during package preparation and no files were uploaded to Array or Zenodo.
The present V38 action identifies and links the correct version; it does not convert those open gates into closed items.

## 7. What must be treated as the authoritative package
Use only the pinned snapshot directory above as the source of truth for this Array manuscript:
- `04_Build/main.md` + `01_Manuscript_and_supplements/Manuscript.docx/.pdf`
- `04_Build/s1.md` + `01_Manuscript_and_supplements/Supplementary_S1.docx`
- `04_Build/s2.md` + `01_Manuscript_and_supplements/Supplementary_S2.docx`
- `03_Internal/References_24.csv` for bibliographic evidence
- `02_Artwork/` for the 14 artwork files

Do not use `research/seer-ppe/MANUSCRIPT_MASTER.md` as the Array submission manuscript. Do not mix this package with other project manuscript paths, older V43 working copies, or the cross-domain branch artifacts.

## 8. V38 status
| Task | Status |
|---|---|
| Locate exact title-matching manuscript | **DONE** |
| Link main source to S1 and S2 | **DONE** |
| Link reference list [1]–[24] | **DONE** |
| Identify Zenodo [24] as v1 DOI .24489644 in this snapshot | **DONE** |
| Confirm S2.13 inclusion and manuscript cross-reference | **DONE** |
| Confirm existence of Word/PDF and 14 artwork files in snapshot | **DONE** |
| Independently rerun binary/checksum and DOCX/PDF QA in this session | **NOT RUN** |
| Verify live Zenodo v2 and deposited bytes | **OPEN** |
| Final author approval, disclosures and live Array portal verification | **OPEN** |

**V38 version-identification subtask: CLOSED.** Bibliographic finalization and submission readiness remain in progress; this record does not authorize submission.
