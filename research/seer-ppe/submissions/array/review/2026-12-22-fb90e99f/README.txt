ARRAY | AUTHOR REVIEW | 22 December 2026
Read Review_AR.md before use. Do not submit this ZIP or the audit and build folders.
01_Manuscript_and_supplements contains the four requested outputs.
02_Artwork contains the 14 original, separately named, font-embedded PDF drawings.
03_Internal contains page proofs for the supplements and the audit trail.
04_Build contains the editorial sources for this edition and the offline Word builder.

To rebuild the documents in a clean local folder, copy the contents of 04_Build and
02_Artwork into that same folder. Run python3 build.py, followed by
soffice --headless --convert-to pdf Manuscript.docx Supplementary_S1.docx Supplementary_S2.docx
Use the PDF proofs to check pages.json, the page index used by the builder. If layout
changes, edit pages.json and rerun python3 build.py s1 and re-export the S1 proof.
The current index is for this rendering environment. Markdown figure paths are resolved
by basename. The builder creates 500 dpi embedded drawings from the original PDFs.
No model access is used. Rebuilding the documents does not rerun scientific experiments.
Environment: Python 3.12.16, python-docx 1.2.0, PyMuPDF 1.26.6, lxml 6.1.1,
Pandoc 3.1.11.1, LibreOfficeDev 26.8.0.0.alpha0, Liberation Serif and Sans.

For an optional audit against the private research archive, put copies of these files
from the pinned revision into the rebuild folder under the indicated local names,
then run python3 qa.py after the three PDF exports. Source directory:
research/seer-ppe/submissions/array/ at fb90e99fdd0f8ea8d08653baffff104bd2e96299
V42_C_RESPONSE_RESIDUAL_RESULTS_2026-11-30.json -> res.json
V43_06A_BUILD_RESULT.json -> old.json (artwork hashes only)
No raw images, author permissions, cloud account records, or new dataset release are included.
