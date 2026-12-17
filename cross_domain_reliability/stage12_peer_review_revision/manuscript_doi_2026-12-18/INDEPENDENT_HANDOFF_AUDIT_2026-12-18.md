# V12 DOI handoff — independent handoff audit

Date: 18 December 2026 (project local date)
Repository branch: revision/stage14
Target checkpoint: e1a6bfb5188a02a4f6c2ac7148fdfc7f62ad6a3e
Previous checkpoint: 8fc5dce69010127309222f982cd93cd635104872

## 1. GitHub and Drive verification

- Confirmed that revision/stage14 points to commit e1a6bfb5188a02a4f6c2ac7148fdfc7f62ad6a3e.
- Confirmed that the commit adds the manuscript_doi_2026-12-18 register, six-file SHA-256 manifest, ZIP checksum record, and response-anchor CSV.
- Listed the supplied Google Drive folder. It contains the six named Word/PDF files and SHA256SUMS_V12_DOI.txt.
- The ZIP file RINENG_V12_DOI_2026-12-18.zip was not present in the direct folder listing and was not returned by a Drive search for its exact name. This does not prove it is absent elsewhere; its presence in the designated handoff folder remains unverified.
- The commit README records that all six documents were re-downloaded from Drive and matched the recorded SHA-256 values. This audit did not independently download and recompute all six binary hashes; preserve that distinction.

## 2. Content spot-check

Read the current text of G06_Manuscript_V12_DOI.docx, G07_Response_V08_1_DOI.docx, and G06_Supplement_V08_1_DOI.docx through the connected Drive document reader.

- The manuscript includes Dataset v4 DOI https://doi.org/10.5281/zenodo.25349411 and Software v3 DOI https://doi.org/10.5281/zenodo.25345636 in Data and Code Availability.
- The response identifies 13 reviewer items and explicitly marks several requests as partially addressed or experimentally unfulfilled.
- The manuscript explicitly states that no additional architecture, standard-augmentation training control, or controlled training/data intervention was completed.
- The response explicitly identifies R2.2 as experimentally unfulfilled, R2.5 as retaining an unfulfilled controlled intervention, and R2.8 as retaining an unfulfilled standard-augmentation control. Other partial statuses are recorded in the response itself.
- The manuscript AI-use statement discloses literature organization and synthesis, drafting, language editing, consistency checking, and organizing image-review materials. The methods describe ChatGPT assistance as selecting, sorting, and grouping image-review materials, with author-led visual inspection and judgments.

## 3. Open reconciliation item — AI-assisted image screening

Earlier project context records that an exploratory automated image-screening step occurred with subsequent human verification. The current manuscript text describes ChatGPT assistance primarily as selecting, sorting, and grouping images/materials. Before submission, the authors must reconcile these descriptions against the actual workflow records. If the AI system performed image-content screening, candidate detection, semantic classification, or other analytical screening beyond organizational selection/grouping, the disclosure and methods must accurately describe that role, the human verification, and what outputs did or did not affect labels, splits, or analyses. Do not add a stronger claim than the retained evidence supports. The exact model/version is already stated as unavailable in the historical records.

## 4. Disposition

- The DOI insertion and text-level manuscript/response/supplement update are recorded in the target commit.
- Reviewer response transparency is retained; this is not equivalent to full experimental closure.
- The six individual documents and checksum manifest are visible in the designated Drive folder.
- The ZIP archive's presence in that folder is not yet verified.
- Binary SHA-256 recomputation was not independently repeated during this audit.
- No manuscript, response, supplement, Zenodo record, or historical archive was modified by this audit.
- Do not label the package submission-ready until the AI-workflow disclosure is reconciled and the final handoff package (including the ZIP, if that is the intended delivery artifact) is verified.
