# V36-G — Bibliographic audit of references [1]–[24]
Date: 2026-12-22
Branch: `research/v30-progressive-xai-2026-11-22`
Source manuscript blob: `d5ecdf27df6aed2222715d2596c4dd799bcd64b1`
Disposition: **PARTIAL AUDIT — DO NOT FREEZE REFERENCES OR BUILD SUBMISSION FILES YET**

## 1. Audit method and limits
- Extracted the 24 entries directly from the current Array manuscript source.
- Queried OpenAlex individually by DOI for the 20 DOI-bearing references. This establishes that an indexed work exists under the DOI and that its indexed title/year can be compared; it does **not** independently certify the complete author list, issue, pages, article number, or publisher's final metadata.
- Searched the two eSmarTA records independently. The results found matching conference records, titles, author lists and DOI at EurekaMag, a secondary index. IEEE Xplore pages could not be opened by the available web interface. Accordingly, refs [3] and [4] are not marked as publisher-verified.
- No changes to manuscript references were made in this audit. No bibliographic field was silently corrected.

## 2. DOI-to-title checks
| Ref. | DOI | Indexed title matches manuscript title? | Current finding |
|---|---|---|---|
| [1] | 10.1109/DASA68193.2025.11499131 | Yes | DOI resolves in OpenAlex to matching title, 2025. Full IEEE proceedings metadata not independently inspected. |
| [2] | 10.1109/DASA68193.2025.11498849 | Yes | DOI resolves to matching title, 2025. Full IEEE proceedings metadata not independently inspected. |
| [3] | 10.1109/ESMARTA70636.2026.11652079 | Yes | Secondary index confirms title, listed authors, conference and DOI. Primary IEEE record/pagination not verified. |
| [4] | 10.1109/ESMARTA70636.2026.11652190 | Yes | Secondary index confirms title, listed authors, conference and DOI. Primary IEEE record/pagination not verified. |
| [6] | 10.52202/079017-1765 | Yes | DOI indexed to “Selective Explanations”, 2024. Proceedings/book-series metadata not fully checked. |
| [7] | 10.1016/j.engappai.2026.115725 | Yes | DOI indexed to matching title, 2026. |
| [8] | 10.1016/j.aei.2026.104612 | Yes | DOI indexed to matching title, 2026. |
| [9] | 10.3389/fbuil.2026.1976288 | Yes | DOI indexed to matching title, 2026. |
| [10] | 10.3390/jimaging12050195 | Yes | DOI indexed to matching title, 2026. |
| [11] | 10.1109/ICCV.2017.371 | Yes | DOI indexed to matching title, 2017. |
| [14] | 10.1109/CVPR46437.2021.01128 | Yes | DOI indexed to matching title, 2021. |
| [15] | 10.1016/j.rineng.2024.103498 | Yes | DOI indexed to matching title, 2024. |
| [16] | 10.1016/j.engappai.2024.109183 | Yes | DOI indexed to matching title, 2024. |
| [17] | 10.3233/FAIA250809 | Yes | DOI indexed to matching title, 2025. |
| [18] | 10.1016/j.ins.2026.123133 | Yes | DOI indexed to matching title, 2026. |
| [19] | 10.1007/978-3-032-45476-8_10 | Yes | DOI indexed to matching title; OpenAlex reports 2026, while the manuscript cites the proceedings as 2027. Publication-year/online-first vs volume-year needs publisher verification. |
| [21] | 10.3390/computers15060388 | Yes | DOI indexed to matching title, 2026. |
| [22] | 10.2307/1412159 | Yes | DOI indexed to matching title, 1904. |
| [23] | 10.1093/biomet/30.1-2.81 | Yes | DOI indexed to matching title, 1938. |
| [24] | 10.5281/zenodo.24489644 | **NO — discrepancy** | OpenAlex search for the supplied DOI returned “PPE Cross-Resolution Reproducibility Archive” with DOI **10.5281/zenodo.24489643**, not 24489644. The live Zenodo records could not be opened. This is a critical identifier discrepancy; do not amend the manuscript to .24489643 without inspecting the actual record and deposited archive. |

## 3. Entries without DOI
- [5] RF-DETR / ICLR 2026: currently cited with an ICLR proceedings URL. Verify exact proceedings title, author order, publication year and whether a formal proceedings page exists. Do not assume the arXiv preprint and conference proceedings metadata are interchangeable.
- [12] RISE: cited to BMVC 2018, Paper 151, with arXiv URL. Verify official BMVC proceedings entry, full author names/order and page/article identifier. The arXiv URL alone is not the publisher record.
- [13] Adebayo et al.: NeurIPS 2018. Verify official proceedings metadata and page range 9525–9536.
- [20] Hooker et al.: NeurIPS 2019. Verify official proceedings metadata and page range 9734–9745.

## 4. Critical and major corrections / follow-up
1. **CRITICAL — Ref. [24] Zenodo DOI mismatch:** resolve the 24489644 vs 24489643 discrepancy against the actual Zenodo record, DOI resolver and archive manifest. Verify record title, creators, version, publication date, files, licenses and whether the cited version is the deposited candidate. Do not infer that the one-character difference is a typo.
2. **MAJOR — Refs. [3] and [4] eSmarTA:** secondary index corroboration is not enough for final approval. Obtain/inspect IEEE Xplore records or publisher-exported BibTeX/RIS/PDF first pages. Confirm authors, conference title, dates, ISBN, page range or article number and DOI.
3. **MAJOR — Ref. [19] year:** resolve 2026 vs 2027 against SpringerLink/volume metadata. Use the bibliographic year required by the published proceedings record, not a search-index year.
4. **MAJOR — Refs. [5], [12], [13], [20]:** complete publisher proceedings verification and normalize venue metadata.
5. **STYLE — all 24 entries:** perform the Array Guide's exact numeric reference formatting, including initials/surnames, title capitalization, LTWA journal abbreviations, proceedings/book-series conventions, volume/issue/pages or article number, and DOI format. This audit has not yet established every field in the complete list.
6. **DATASET/SOFTWARE:** correct the [dataset] marker to the guide's exact convention only after DOI resolution; add a software citation only if a distinct citable software artifact and its metadata are evidenced. Do not fabricate a second DOI.

## 5. Build and output status
- No DOCX, PDF, S1 or S2 rebuild was executed in this audit.
- The currently stored V43-06A build manifest is stale relative to current manuscript/S2 source blobs.
- The current S2 source includes S2.13, but its figure/table/page inventory must be regenerated after final content freeze.
- A clean Word/PDF rebuild requires a document-generation toolchain that preserves editable tables/equations and embedded artwork. GitHub text-file operations alone do not create or validate those binaries.
- Visual page proof, PDF font checks, equation editability and final cross-reference inspection remain pending.

## 6. Decision
- DOI-to-title identity: **19/20 DOI-bearing entries match in OpenAlex; ref. [24] has a DOI discrepancy**. (Refs [3] and [4] have secondary-index corroboration but remain publisher-unverified.)
- Full bibliographic metadata: **NOT FULLY VERIFIED**.
- References frozen: **NO**.
- DOCX/PDF/S1/S2 rebuild: **DEFERRED pending reference and document-toolchain closure**.
- Submission: **NO-GO**.
