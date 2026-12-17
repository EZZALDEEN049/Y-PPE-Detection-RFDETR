# V12 figure PDF–PNG visual audit
Date: 17 December 2026 (UTC+3)
Scope: six standalone figure PDF files compared with their paired PNG source assets in the V12 clean candidate staging set.

## Method
- Retrieved the six PDF and six PNG source files from Google Drive as raw binary files.
- Rendered the first page of each PDF at 2× scale using PyMuPDF.
- Confirmed each PDF contains exactly one page.
- Compared each PDF render with its paired PNG after resizing the PDF render to the PNG dimensions, using mean absolute pixel difference, PSNR, and SSIM.
- Inspected a six-figure contact sheet of the rendered PDF pages for gross omissions, clipping, wrong figure identity, or missing components.

## Results
| Figure | PDF pages | PNG dimensions | PDF render dimensions (2×) | MAE (0–255) | PSNR (dB) | SSIM |
|---|---:|---:|---:|---:|---:|---:|
| Fig. 1 — experimental workflow | 1 | 5700 × 3494 | 1368 × 839 | 3.117 | 22.764 | 0.946965 |
| Fig. 2 — semantic harmonization | 1 | 5700 × 3560 | 1368 × 855 | 5.902 | 19.168 | 0.927132 |
| Fig. 3 — cross-domain map | 1 | 4663 × 3157 | 1120 × 758 | 2.880 | 22.304 | 0.958970 |
| Fig. 4 — seed-level domain gaps | 1 | 4663 × 3271 | 1120 × 786 | 3.755 | 20.649 | 0.950435 |
| Fig. 5 — PPE-negative-state recall | 1 | 5540 × 3157 | 1330 × 758 | 2.156 | 24.679 | 0.966337 |
| Fig. 6 — consensus false-negative rate | 1 | 4610 × 3157 | 1107 × 758 | 2.492 | 23.978 | 0.961431 |

## Visual findings
- Each PDF is a one-page rendering of the corresponding figure; the six-page contact sheet showed the expected figure identities and principal components.
- Fig. 1 workflow boxes and arrows are present.
- Fig. 2 nine-class semantic mapping table and explanatory notes are present.
- Fig. 3 in-domain/cross-domain bar comparison and labels are present.
- Fig. 4 seed-level line plot and mean reference lines are present.
- Fig. 5 negative-state recall bars, legend, and uncertainty bars are present.
- Fig. 6 consensus false-negative grouped bars, labels, and legend are present.
- No gross clipping, missing panel, or wrong-figure substitution was apparent in the PDF render inspection.

## Interpretation and limits
- The PDF and PNG pairs are visually consistent in their substantive content, but are not pixel-identical. Their raster dimensions differ substantially because the PDF is vector-rendered at the selected rasterization scale and the PNG is a high-resolution raster source.
- SSIM is therefore a scale- and rendering-dependent comparison. The values (0.927–0.966) must not be described as proof of pixel-perfect equivalence or as a universal pass threshold.
- The prior SSIM result of 0.9971–0.9992 concerns the six images embedded in the V12 DOCX compared with the PNG source assets; it is a separate comparison.
- This audit does not independently verify the underlying plotted data, figure-source licensing, image rights, or any permissions.

## Disposition
**PASS — PDF/PNG content-level visual correspondence for the six figure pairs, within the stated inspection method.**
**NOT CLAIMED — pixel-identical equivalence, data provenance validation, or rights clearance.**