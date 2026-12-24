# V41-D — Re-audit of the exact uploaded V40 reconstructed package

**Date:** 2026-12-24  
**Input:** exact user-uploaded `SEER_PPE_ARRAY_V40_RECONSTRUCTED_AUTHOR_REVIEW_2026-12-24.zip`  
**Target:** Array (Elsevier)  
**Disposition:** Package re-audit completed; submission release remains NO-GO.

## 1. Exact uploaded archive

- Path in execution environment: `/mnt/data/SEER_PPE_ARRAY_V40_RECONSTRUCTED_AUTHOR_REVIEW_2026-12-24.zip`
- Size: 5,300,180 bytes.
- ZIP entries: 35 (including directory entries).
- ZIP CRC/integrity test: PASS.
- The archive contains Manuscript.docx/PDF; S1 DOCX/PDF; S2 DOCX/PDF; 14 artwork PDFs; Highlights; cover letter DOCX/PDF/MD; author metadata/declarations worksheet; internal QA, manifest, README and SHA256SUMS.
- QA JSON explicitly says `RECONSTRUCTED_AUTHOR_REVIEW_ONLY_NOT_SUBMISSION_APPROVED`, `submission_authorized=false`, and records seven open submission gates.
- The archive is the local reconstruction, not the original V40 ZIP whose reported checksum was not reproduced.

## 2. Independent internal manifest recheck

All 29 entries in the included SHA256SUMS manifest were recomputed against the exact extracted archive members: 29 matched, 0 missing, 0 mismatched. ZIP CRC check passed.

## 3. Exact DOCX content spot-check

The main DOCX is readable and contains the title, single-author title page, affiliation/postal address, corresponding author details, structured abstract, six keywords, main text and editable tables. The abstract is within Array's 250-word cap under whitespace word counting. The AI declaration still states that only part of AI-assisted content was reviewed. The title page and CRediT update are present.

This was not a complete proofread of every paragraph, table, equation, caption or rendered page. It is not an author approval.

## 4. Non-closable gates from available evidence

The exact archive does not contain:
- author-signed confirmation that all AI-assisted text, code-derived statements, references and visuals have been reviewed and accepted;
- a generated Elsevier Declaration of Interests Word file;
- source-specific rights/permission evidence covering the exact images/derived visuals retained in the submission;
- Roboflow/cloud processing retention/deletion evidence;
- an Array editorial/institutional determination resolving the human-studies policy applicability;
- a verified published Zenodo v2 record/DOI (v1 remains cited);
- live Array portal transfer/file-classification/generated-PDF evidence.

These cannot be closed by editing a manuscript, replacing a declaration sentence, or creating a local ZIP. No institutional approval, consent, license, editor acceptance, or author sign-off has been fabricated.

## 5. Release decision

**NO-GO FOR FINAL_SUBMISSION_APPROVED.** The exact uploaded V40 package has passed archive and internal-hash integrity checks, but it remains an author-review package. Continue only with evidence-backed gates and author/institution/publisher actions. Do not label a derived ZIP as submission-approved until every applicable gate is actually closed.
