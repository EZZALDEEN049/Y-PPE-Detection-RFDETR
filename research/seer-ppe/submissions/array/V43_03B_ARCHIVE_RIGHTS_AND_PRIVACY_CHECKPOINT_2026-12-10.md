# V43-03B — Archive, rights and source-level privacy checkpoint
Date: 2026-12-10. SEER-PPE → Array only. Partial progress; G02/G03 remain open.
Baseline manuscript blob 93eb1e7e2114ff855bf2770775facf09c56209ad. Prior V43-03A evidence remains adopted.

## New retrieval checks
Zenodo record https://zenodo.org/records/24489644, API https://zenodo.org/api/records/24489644 and DOI https://doi.org/10.5281/zenodo.24489644 not accessible via web retrieval. Direct ZIP URL https://zenodo.org/records/24489644/files/PPE_Cross_Resolution.zip?download=1 attempted using curl: DNS failure, HTTP 000, zero bytes. Local upload directory has no ZIP. Gmail exact archive filename/inner filename, DOI and scoped SEER-PPE permission/licence queries each returned zero results. Prior V43-03A Drive searches and empty Actions artifact listing retained, not repeated. These results do not prove absence of a backup or that the DOI is invalid. No new archive created or deposited.
Expected historical outer size 702711 bytes, MD5 436bd230824bf4e7b1f61f3efe72d24b; expected inner size 709334 bytes, SHA-256 869e9a227ad33bd942f6d4cae56f6161bf0c91f3cde148ca29844d0f872bad0c. Inspect received actual bytes, CRC, member paths, internal licenses, privacy and compare with these values before claiming equality.

## Rights distinction verified against publisher policy
Official Elsevier permissions https://www.elsevier.com/about/policies-and-standards/copyright/permissions distinguishes newly created data-derived figures from reused third-party figures. Official human research policy https://www.elsevier.com/about/policies-and-standards/research-ethics and publishing ethics https://www.elsevier.com/about/policies-and-standards/publishing-ethics still apply to underlying research use where applicable. Adopt author attestations and L1 narrative, without inferring institutional exemption, source-specific rights or written consent. No new external rights documents obtained. Publication-output scope: derived maps, plots and conceptual schematic only, no raw photos. Prior R5 structural/contact-sheet checks remain valid within scope. No request to institution or third parties sent.
 
## New source-text checks (not binary or complete privacy certification)
```json
[
  {
    "file": "ARRAY_MANUSCRIPT_V43_02_WORKING_2026-12-10.md",
    "uuidPatternMatches": 0,
    "rasterImageMarkdownLinks": 0,
    "emailPatternMatches": 0
  },
  {
    "file": "ARRAY_SUPPLEMENT_V43_02_S1_WORKING_2026-12-10.md",
    "uuidPatternMatches": 0,
    "rasterImageMarkdownLinks": 0,
    "emailPatternMatches": 0
  },
  {
    "file": "ARRAY_SUPPLEMENT_V43_02_S2_WORKING_2026-12-10.md",
    "uuidPatternMatches": 0,
    "rasterImageMarkdownLinks": 0,
    "emailPatternMatches": 0
  }
]
```
Scanned current main source and S1/S2 for UUID-format IDs, Markdown raster-image links and email-format strings. This cannot detect all forms of identifiers, linked data disclosure or embedded media. Final rendered proof and actual archive inspection still needed. No manuscript edits.
 
## Disposition
G02 OPEN for applicable ethics and source-specific rights evidence; no repeat of author questions already answered. G03 OPEN for actual published ZIP and final release-content checks; historical deposit, approvals and offline numerical tests accepted. G05 final author proof pending. No training, inference, image transfer, archive upload or submission. Proceed with V43-04 in parallel.
