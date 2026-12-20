# V36-F — Bibliography Conversion Log
Date: 2026-12-21
Branch: `research/v30-progressive-xai-2026-11-22`

## Work completed
Updated only the References section in:
`research/seer-ppe/submissions/array/ARRAY_MANUSCRIPT_V43_06A_NUMERIC_STYLE_WORKING_2026-12-15.md`

Previous blob: `824fe8e5b3d95a48cc25550cccf5dc21635c6f31`
New blob: `ede14ea8697f40d8ae9ca36606b428e12593ec4a`
Commit: `dc379a278b8a5f28da940f8adbf80c86de8e0f22`

No main-text citation markers, data, results, tables, figures, S1 or S2 content were changed in this commit.

## Structural validation after conversion
- 24 reference entries remain.
- Entry labels remain exactly [1]–[24].
- In-text first-citation order remains [1] through [24].
- All 24 references remain cited.
- Dataset entry [24] now uses the literal `[dataset]` marker.
- The old author–year/APA-style reference pattern is no longer present in the list.
- No new software DOI or reference was invented. The archive DOI may identify a combined dataset/software deposit, but Zenodo deposit contents, exact version, software identity and license scope are reserved for the final Zenodo stage.

## Reference [3] and [4] evidence status
The manuscript entries retain:
- [3] DOI `10.1109/ESMARTA70636.2026.11652079`
- [4] DOI `10.1109/ESMARTA70636.2026.11652190`

Available corroboration:
- EurekMag indexed records show title, author list, conference and DOI for both records.
- Aegean University library catalogue records pages 1–9 for [3] and 1–8 for [4], and supplies expanded author names.
- eSmarTA 2026 proceedings are listed by the Yemen Research publication gateway.

Primary-source limitation:
- Exact DOI queries restricted to IEEE Xplore returned no indexed result in the web search.
- Direct DOI resolver page opens were inaccessible to the current web reader.
- No final IEEE Xplore article page or publisher PDF was retrieved.
Therefore the publisher-level metadata check is **OPEN**. No claim of direct IEEE Xplore verification is made. Pagination for [3]/[4] was deliberately not inserted into the reference list even though the secondary library catalogue reports it; add pages only after final publisher confirmation or inspection of the published PDF.

## Style limitations still to close
The list has been converted to a numbered Elsevier/Array-oriented format (initials before surnames; source-specific proceedings/journal patterns; article numbers; DOIs). This is a **working conversion**, not yet a final proof of complete Array compliance:
- Verify each journal abbreviation against the current LTWA, rather than relying only on common abbreviations.
- Verify proceedings title abbreviations and all conference metadata against primary proceedings pages.
- Verify all volume/issue/article-number and DOI metadata against primary sources.
- Confirm exact Array punctuation/typography against the current guide examples.
- Remove editorial bracketed verification notes from [3]/[4] only after the primary checks close.

## eSmarTA sources consulted
- EurekMag [3]: https://eurekamag.com/research/110/329/110329262.php
- EurekMag [4]: https://eurekamag.com/research/110/329/110329220.php
- Aegean University library catalogue: https://vufind2.lib.aegean.gr/EDS/Search?dfApplied=1&filter%5B%5D=EXPAND%3A%22fulltext%22&filter%5B%5D=EXPAND%3A%22relatedsubjects%22&lookfor=%22Al-Tayar%2C+Ezzaldeen%22&type=AllFields
- eSmarTA proceedings gateway: https://www.yostr.org/en/publications

## Next actions
1. Retrieve final IEEE Xplore metadata or the publisher PDFs for [3] and [4]; confirm author order, full proceedings title, year, pages and DOI.
2. Run a per-reference metadata audit for all 24 entries and verify LTWA abbreviations.
3. Only after that, freeze the final bibliography and rebuild the editable Word package.
4. Keep S1's explicit author/publication-rights sign-off pending. Do not delete it or other release gates before the corresponding evidence exists.
5. Keep the current V43-06A source and its build manifest distinct; a bibliography edit invalidates the previous build output and requires a fresh DOCX/PDF build and visual proof.

## Release status
**NO-GO.** This commit is bibliography correction work only. It does not close image rights, consent, minors/privacy, final author proof, visual proof, publisher declarations or Zenodo verification.
