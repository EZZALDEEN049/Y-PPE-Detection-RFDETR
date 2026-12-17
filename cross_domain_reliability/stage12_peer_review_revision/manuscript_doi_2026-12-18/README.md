# RINENG-D-26-23702 | V12 availability update | 18 December 2026

This checkpoint records a manuscript revision for author review. No journal submission, Zenodo upload or record edit was made. The original six clean candidate files and their historical digests are preserved. The source register is [the 17 December release record](../zenodo_audit_2026-12-17/ZENODO_V12_PUBLISHED_RELEASE_REGISTER_2026-12-17.md) at 8fc5dce69010127309222f982cd93cd635104872.

## Citation targets

| Resource | Version-specific link | Placement |
|---|---|---|
| Numerical results and benchmark metadata | [Dataset v4](https://doi.org/10.5281/zenodo.25349411) | G06 V12 p. 30, lines 759–766 |
| Research software | [Software v3](https://doi.org/10.5281/zenodo.25345636) | G06 V12 p. 30, lines 767–770 |

Both links also appear in Supplementary Methods V08.1 §S10 (p. 12), replacing the provisional archiving statement, and in the G07 V08.1 response (p. 1). The two releases share concept DOI 10.5281/zenodo.23550611. The checks below concern the revised documents. No fresh binary comparison with public Zenodo downloads is claimed.

## Document checks

- The manuscript, supplement and response PDFs contain 32, 15 and 12 pages respectively. Each PDF has one link to each specified DOI, checked against its URI target.
- The manuscript body text outside the availability statement was preserved. Layout changes include font fallback corrections, suppression of the extra footer number and a page break before Table 9. The previous PDF displayed only the first data row of Table 9. All four rows and 28 numerical cells now appear on p. 24.
- All 11 manuscript tables and 9 supplement tables matched the source Word table XML. Embedded media were unchanged. No experimental results were recomputed.
- The response was updated for the revised pagination and the archive links. Internal draft labels and revision-control wording were removed. The 13 reviewer items remain. The CSV records the page of each endpoint for 53 explicit ranges against all 863 manuscript line labels. Paragraph indexes are zero-based in the response DOCX. This test verifies locations and does not determine whether a scientific request is fulfilled.
- SHA256SUMS_V12_DOI.txt covers the six documents. Package.sha256 covers the ZIP containing these documents and the checksum list. The ZIP passed CRC and byte-level extraction checks. All six documents were downloaded again from the project Drive folder and matched the local SHA-256 digests. The downloaded checksum list matched byte for byte.

## Scope of author review

This checkpoint does not certify full reviewer closure. The response identifies outstanding experimental limitations. The scope of this revision did not include changing the research declarations.
