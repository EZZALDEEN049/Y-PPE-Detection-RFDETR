# Stage 12E — finite-cohort bounds for candidate source-overlap sensitivity (9 December 2026)

Status: EXECUTED aggregate-count analysis; no new inference, retraining, test exclusion, threshold selection, human source-family decision or source-independence claim.

## Inputs and verification
Local Python read the recovered Stage5 frozen ZIP (SHA-256 dd8ce20f2650848133ce4323b00139684b0d4ac8b7db618e8df469244221cee9) and private Stage12E similarity ZIP (SHA-256 e4b94571d47dafb2fb36aa8426210092bb0d045ea500a3a43493d6118ad93359). Both ZIP CRC checks passed. Enumerated all 324 frozen test image/label pairs (Y=186, C=138), validated nine-class rows, and checked every test candidate identity against the frozen membership. Used all 107 pair rows in the private test-relevant metrics table and the historical Stage11 conservative exclusion manifest (23 C and 6 Y). Used the 12 class/direction Stage6 fixed-point aggregate rows from evidence/stage12e_safety_metrics_reconciled.csv, not Stage11E2 AP-match counts. All twelve TP+FN totals equal three times the exact frozen test GT counts; image opportunity totals equal three times target image counts. The input count transcription and historical membership were separately SHA-256 recorded. The full local reproducibility script and CSVs are deliverable to the author; private filenames are not published.

## Membership reconciliation
| Domain | Stage11 | Stage12E broad | Intersection | Stage11-only | Stage12E-only | Union | Retained |
|---|---:|---:|---:|---:|---:|---:|---:|
| C |23|37|20|3|17|40|98|
| Y |6|17|3|3|14|20|166|

Stage12E broad includes within-domain test pairs (pHash <=8) and cross-domain test pairs (pHash <=14), including validation and test-test links. Direct cross-domain Train/Test subset: 16 C and 9 Y test images; direct within-domain Train/Test subset: 30 C and 3 Y. These are retrieval candidates, not confirmed shared-source records. The broad union is an exploratory sensitivity mask; original test membership remains unchanged. No model outcomes used to define masks.

## Exact annotated support after union mask
| Domain | Class | Original GT | Masked GT | Retained GT | Retained positive images |
|---|---|---:|---:|---:|---:|
| C | no_helmet |37|1|36|22|
| C | no_gloves |51|2|49|21|
| C | no_boots |15|0|15|5|
| Y | no_helmet |14|0|14|12|
| Y | no_gloves |88|3|85|43|
| Y | no_boots |30|2|28|14|

Of 235 negative-state GT objects, 227 remain (96.60%). In the direct cross-domain Train/Test candidate mask, all 103 C negative-state GT objects remain; 130 of 132 Y objects remain, including 28/30 no_boots.

## Method
At the frozen Stage6 operating point (last.pt, 640, confidence 0.25, NMS IoU 0.70, matching IoU 0.50), let N=TP+FN be the full count of seed-object opportunities for a class, F=FN and R=3 times GT objects in the masked images. If per-image allocation of F is unknown, the retained FN count must satisfy max(0,F-R) <= FN_ret <= min(F,N-R). Divide by N-R for class FNR bounds; sum class-specific count extrema before dividing for pooled micro FNR. These bounds hold conditional on the recorded counts and fixed image-wise matching. They are not confidence intervals, estimates of a retrained model, empirical subset rescoring, nor statistical independence guarantees. FPPI bounds in the local CSV allow any allocation of archived FP between retained and masked images, with no assertion that the extrema are attainable under actual model outputs.

## Executed pooled FNR bounds
| Mask | Retained C/Y images | C->C | Y->C | C->Y | Y->Y |
|---|---|---|---|---|---|
| Full |138/186|303/309=0.980583|290/309=0.938511|391/396=0.987374|270/396=0.681818|
| Stage11 conservative |115/180|303/309|290/309|385–389/390|264–270/390|
| Direct cross-domain Train/Test |122/177|303/309|290/309|385/390|264–270/390|
| Direct within-domain Train/Test |108/183|303/309|290/309|391/396|270/396|
| Stage12E broad retrieval |101/169|294–300/300|281–290/300|382–385/387|261–270/387|
| Union |98/166|294–300/300|281–290/300|376–380/381|255–270/381|

The union gives Y->C micro FNR [0.936667,0.966667] and C->Y [0.986877,0.997375]. For no_boots, Y->C=45/45 and C->Y=84/84 retained seed-object opportunities missed, hence FNR=1 in both directions; C->C is also 45/45. All three classes retain positive support in both datasets. The Y-source cross-minus-in-domain pooled FNR difference remains bounded below by 0.228005 (upper 0.297375); the C-source difference bounds include zero (approximately -0.013123 to 0.017375). On the identical retained C target, the Y-source micro FNR upper bound is below the C-source lower bound; this is a fixed-threshold safety endpoint, not an AP superiority or generalization conclusion. The C-source zero no_boots recall in-domain remains a baseline limitation.

## Interpretation and next step
The measured negative-state detection failure cannot be removed solely by excluding the union of these flagged test images from evaluation of the unchanged checkpoints. This does not establish that overlap has no impact on AP, FPPI, individual images, learned representations, or the performance of a model retrained on genuinely source-disjoint data. The flagged subset is not a certified independent cohort. Report the bounds as post hoc exploratory sensitivity, not revised primary scores. Actual subset rescoring requires per-image predictions or frozen checkpoint inference. Human source-family adjudication, a controlled training intervention and the additional architecture comparison remain pending. No reviewer comment is newly declared fully satisfied by these bounds.
