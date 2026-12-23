# V41-B — Array-specific policy, manuscript declarations and Zenodo reconciliation

**Date:** 2026-12-24  
**Target:** Array (Elsevier)  
**Branch:** `research/v30-progressive-xai-2026-11-22`  
**Input manuscript:** reconstructed V40 author-review package  
**Disposition:** Additional audit completed; manuscript edits not yet applied.

## 1. Corrected interpretation of the prior ethics decision

The V42-C2-L1 record explicitly closes the *project's manuscript ethics-disclosure drafting task* by adopting the prior Y-PPE source-study account at the author's direction. It also explicitly says this is **not** institutional approval, waiver, exemption or formal determination. No new institutional request is to be sent under that author decision unless Array or an authorized institution requires it.

V41 must not misstate this project history as though the ethics narrative were never closed. However, the current Array Guide for Authors is more specific than the earlier generic review:
- Array's "Studies in humans" section says all studies must comply with applicable law and be approved by the appropriate institutional committee(s), and informed consent must be obtained for human-participant research.
- It requires an ethics statement describing approval/guidelines/consent; where approval is not required or an exemption was granted, the statement must explain why and describe participant-protection protocols.
- It requires explicit written consent for identifiable participant material and additional safeguards for vulnerable populations.

The present corpus is image-based and includes 31 annotations labelled `Child` across 22 images. These labels are not verified ages or unique-person counts, but they make it especially important not to assert that the study is outside the human-participant policy without a defensible basis. The current statement honestly discloses the absence of research-specific consent, unavailable guardian permissions where applicable, and absence of a formal approval identifier. That honesty is necessary but does **not** itself demonstrate compliance with Array's human-studies policy.

**Reconciled status:** project ethics narrative CLOSED by author decision; formal institutional approval/exemption NOT CLAIMED; Array policy applicability / editorial acceptance remains OPEN and CRITICAL. Do not send the institutional draft unless the journal or competent institution requires it, but do not treat the author decision as overriding the journal's published requirements. If Array classifies the retrospective image analysis as human-participant research, the current file may not meet its requirements. An editor's pre-submission determination or an institution's written classification may be needed; do not backdate approval or invent a waiver.

## 2. Current Array guide — verified requirements

Official current guide opened on 2026-12-24:
https://www.sciencedirect.com/journal/array/publish/guide-for-authors

Relevant verified clauses:
- Regular papers are accepted; technical notes are limited to 10 pages.
- Single-anonymized review; normally at least two external referees.
- Word/DOCX is required as editable source; PDF is not an acceptable source file; Word must be single column.
- Abstract maximum 250 words; 1–7 English keywords.
- Highlights: encouraged; 3–5 bullets, maximum 85 characters each, separate editable file with "highlights" in filename.
- Tables editable; figures supplied separately with captions and sequential numbering.
- Supplementary files submitted with manuscript and cited in text; they are published exactly as supplied.
- Data policy Option B: deposit/link research data where possible, or explain why sharing is not possible.
- Declarations tool must be completed; generated Word document uploaded; authors with nothing to declare select "I have nothing to declare".
- Generative AI use must be declared. All output must be reviewed and verified by the author.
- For explanatory images made with AI, each caption must disclose the tool/version/how used. For data visualizations, the underlying data and reproducible analytical method must be reported; tool/model version and developer/manufacturer should be described in Methods.
- Array's specific human-studies provisions are set out in section 1 above.

## 3. V40 package checks against current guide

- Abstract paragraph: 238 whitespace-delimited tokens (the 250-word cap is met under ordinary word-count tokenization; regex tokenization that splits multiplication notation is not an appropriate Word count).
- Keywords: six; within 1–7.
- Highlights: four bullets; character counts including leading hyphen/spaces are 68, 67, 68 and 73; all below 85.
- Main manuscript, S1 and S2 each have editable DOCX and PDF.
- 14 separate vector PDF artwork files are present.
- The Word files are editable and have been checked as DOCX packages; a full independent visual comparison of every embedded figure/caption against each separate artwork PDF and final portal-generated PDF remains outstanding.
- Title page includes article title, author, affiliation/postal address, corresponding author email and ORCID.
- Reference style is numbered [1]–[24], consistent with Array's numerical style; sequence and cross-citation integrity still need full automated plus manual proof.
- Cover letter remains a draft; author signature/approval is not asserted.

## 4. AI policy gap — specific and actionable

The manuscript currently discloses ChatGPT use for manuscript organization/language, literature/reference checks, research-code drafting, data-derived plotting-script preparation and a conceptual vector schematic. It states that the author reviewed only part, not all, of the AI-assisted material.

The Methods section says historical model-version identifiers for some code/manuscript sessions were not consistently retained; it names OpenAI ChatGPT and GPT-6.2 only for the explanatory schematic. Figures 1–3 captions say their plotting code was prepared with OpenAI ChatGPT assistance but do not specify model/version. Figure 4 caption identifies GPT-6.2 and says it assisted with the conceptual vector schematic, but does not spell out the exact nature of assistance.

Array/Elsevier policy requires human oversight and verification. For AI-assisted explanatory images, captions must identify the tool, version and how it was used. For AI-assisted data visualizations, Methods should report the model/tool, version and developer/manufacturer where applicable, and confirm the visualization is directly derived from underlying data using reproducible analytical/statistical methods.

**Required correction before submission:**
1. The author must review all AI-assisted text, reference choices, code-derived statements, plotting outputs and Figure 4 schematic actually retained in the submission.
2. Record model/version only where known; do not retrospectively guess missing historical model versions. Disclose the limitation transparently.
3. Revise Methods and captions to distinguish: (a) AI-assisted code drafting, (b) deterministic plots generated by scripts from archived numerical tables, and (c) explanatory schematic assistance.
4. Keep the disclosure truthful. Do not replace "reviewed part" with "reviewed all" until the author has completed and documented that review.
5. Ensure no generative image tool altered or created primary field photographs. The present manuscript says none were generated/edited; retain only if author confirms.

## 5. Zenodo evidence reconciliation — important correction to V41

The v1 Zenodo record (version DOI 10.5281/zenodo.24489644; concept DOI 10.5281/zenodo.24489643) is documented by the author's supplied six-page record printout and approval. However, that evidence did not establish a byte-level checksum comparison between the uploaded archive and the internal review candidate. V1 therefore remains a real published record with documentary metadata/inventory evidence, not a fully independently re-downloaded and byte-verified archive.

More importantly, the project already has a separate **v2 technical preflight**:
- User-provided candidate ZIP: 778,538 bytes; SHA-256 `0dc9d2e5703bd47b4fe47e72b54c090633429418483cea16349c78be087f8863`.
- 44 regular files; 43 SHA-256 entries in manifest, all recomputed and matched.
- Includes S2.12 deletion-floor diagnostics and S2.13 raw-score non-additivity data.
- Offline `analysis/reproduce.py` returned exit 0 / PASS; `analysis/check_diagnostics.py` returned exit 0 and reproduced S2.12/S2.13 checks, including 960 regions and four summary groups.
- No raw photographs or detector weights in the ZIP.
- Its LICENSE scopes CC BY 4.0 to eligible derived numerical CSV/JSON/JSONL and MIT to original Python analysis code; it does not blanket-license figures/prose or third-party source material.
- Crucially, V37 states **DRAFT NOT CREATED; PUBLIC RELEASE HOLD**. No v2 DOI exists and no public release was performed.

Therefore the previous V41 wording that S2.13 was simply "not verified against v1" is incomplete. The correct position is: S2.13 has a technically preflighted, offline-reproducing v2 archive candidate, but v2 has not been deposited/published; the manuscript currently cites v1 and explicitly says S2.13 was not verified against v1. This is a version/data-availability mismatch to resolve at the final Zenodo-last step, not a failure of the archived S2.13 calculations.

**Required final Zenodo sequence:** verify rights/privacy/licence scope; inspect the exact v2 candidate again at the last pre-release step; create the new Zenodo version; verify the published record, version-specific DOI, metadata, licenses and file inventory; then update reference [24] and data-availability text to the actual published version. Do not invent a v2 DOI or change the manuscript before publication is verified.

## 6. Bibliography status

The pinned `References_24.csv` records [1]–[23] as checked against publisher/proceedings evidence; [24] is explicitly deferred to Zenodo-version verification. In this pass, the reference list was not revalidated claim-by-claim across every sentence of the manuscript. The remaining bibliographic task is citation-to-claim relevance and exact in-text/list one-to-one correspondence, not an assumption that all 24 DOI records are missing.

## 7. Release decision

**NO-GO FOR SUBMISSION remains.** The next work should be:
1. Full human author review of AI-assisted material and truthful Methods/caption disclosures.
2. Resolve Array's human-studies policy applicability without contradicting the prior author decision or inventing institutional approval.
3. Complete source-specific rights and remote-processing scope review.
4. Complete Elsevier Declaration of Interests tool and obtain its generated Word file.
5. Finish citation-to-claim and cross-file visual QA.
6. Perform Zenodo v2 publication and exact DOI reconciliation as the last substantive release step.
7. Author approves the exact final files and declarations.

No inference, training, Test access, new image transfer, manuscript edit, Zenodo upload or journal portal action was performed in this tranche.
