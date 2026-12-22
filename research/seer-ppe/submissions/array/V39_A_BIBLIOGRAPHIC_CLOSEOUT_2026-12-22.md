# V39-A — Bibliographic closeout audit for the pinned Array manuscript
Date: 2026-12-22
Scope: References [1]–[24] in `review/2026-12-22-fb90e99f/04_Build/main.md`. No experimental data, inference outputs, target selections, manuscript claims or reference order were changed.

## 1. Source-of-truth and sequence
The pinned manuscript source contains 24 numbered references. The existing independent editorial record confirms that first-citation order is [1]–[24], each reference is cited, and there are 24 unique reference links. The current reference [24] is intentionally the already-published Zenodo v1 record, DOI `10.5281/zenodo.24489644`. It is not to be replaced by an unissued v2 DOI.

## 2. Additional publisher/primary-source checks completed in this pass
| Ref. | Check | Finding |
|---|---|---|
| [1] | IEEE Xplore record | Title, DASA 2025, DOI 10.1109/DASA68193.2025.11499131 and Manama conference metadata match. |
| [2] | IEEE Xplore record | Title, DASA 2025 and DOI 10.1109/DASA68193.2025.11498849 match. |
| [3]–[4] | IEEE author-profile PDF supplied in this project; earlier author-review record documents direct IEEE Xplore comparison | Author names/titles/conference identity are consistent. The public web extraction of the IEEE pages is currently bot-gated, so do not describe this new web pass as an independent reinspection of every IEEE field. |
| [5] | Official ICLR 2026 proceedings | Title and five-author order confirmed: Isaac Robinson, Peter Robicheaux, Matvei Popov, Deva Ramanan and Neehar Peri. |
| [6] | NeurIPS proceedings item and proceedings distributor | Title, three authors, DOI 10.52202/079017-1765 and pages 55562–55590 match. |
| [18] | ScienceDirect publisher record | Title, seven-author byline, Information Sciences, volume 738, 2026 and article 123133 match. The previous CSV's “final byline check advisable” qualification is closed; the evidence column is updated to publisher metadata. |
| [19] | Springer publisher chapter record | Six-author list, CCIS volume 3180, pages 191–206, first online 18 November 2026 and citation year 2027 are consistent. Keep 2027 as the proceedings citation year. |

## 3. DOI, dataset marker and journal abbreviations
- Twenty references carry DOI links in the current manuscript, including the v1 dataset DOI. Four references use official proceedings/paper URLs without a DOI in the citation source. No DOI has been invented or inferred from a missing field.
- The `[dataset]` marker is placed immediately before the author element of reference [24] (after the numeric reference label), consistent with Elsevier's data-reference instruction.
- The journal abbreviations in [7]–[10], [15]–[16], [18], [21]–[23] follow the abbreviated forms recorded in the prior Array review. The prior review explicitly notes that a live manual word-by-word LTWA lookup was not completed for every title. This remains a style-evidence limitation, not an identified incorrect abbreviation.
- The bibliography is already in numeric first-citation order and uses journal/proceedings metadata, volume/year, pages or article number and DOI/URL where evidenced. No reason was found to renumber references or alter scientific citations.

## 4. Reference [24] and local v2 candidate — strict release boundary
The local file `PPE_Cross_Resolution_v2.zip` (778,538 bytes; SHA-256 `0dc9d2e5703bd47b4fe47e72b54c090633429418483cea16349c78be087f8863`) and its draft Zenodo metadata describe a v2 candidate. They do not prove that v2 has been deposited or published. The live Zenodo v1 page could not be inspected through the available web interface in this pass. Therefore:
1. Keep manuscript [24], Data Availability and Code Availability tied to v1 for this rebuild.
2. Do not publish or cite v2 until the author confirms file permissions, privacy, licence scope and metadata, and the new Zenodo record is actually published.
3. After publication only, update [24], the data/code statements and S2.11 using the exact v2 DOI/version and deposited-file manifest, then rebuild all outputs again.

## 5. Decision
**Bibliographic content audit: CLOSED for the current v1-citing review snapshot, with one explicit release boundary.**
**Reference [24] v2 update: OPEN and deferred until actual Zenodo publication.**
**LTWA evidence: PARTIAL; no concrete wrong abbreviation identified, but complete live-table word-by-word verification is not claimed.**
**Formatting/build: proceed using the pinned sources and existing Array numeric reference style; rebuild DOCX/PDF and rerun the package QA.**
**Submission: NO-GO remains unchanged.**
