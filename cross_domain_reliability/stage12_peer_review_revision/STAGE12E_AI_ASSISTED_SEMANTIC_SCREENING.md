# Stage 12E — AI-assisted exploratory semantic screening of frozen labels

Date: 9 December 2026. Status: AI_ASSISTED_EXPLORATORY_SCREEN_COMPLETED; HUMAN_VALIDATION_PENDING. Performed by ChatGPT visual inspection and Python-based sampling/overlay generation; not a qualified independent human annotation audit. No training, relabeling, checkpoint/threshold selection, or changes to the frozen test sets.

## Source and deterministic selection
The exact historical frozen archive (SHA-256 dd8ce20f2650848133ce4323b00139684b0d4ac8b7db618e8df469244221cee9) and the previously prepared private 486-image packet were used. Image and label bytes for inspected records were checked against the original manifests. The supplemental screening is a newly selected exploratory subsample, not completion of the earlier 486-image two-human-review protocol.

For each dataset, class (6=no_helmet, 7=no_gloves, 8=no_boots) and split (train/val/test), select up to four images from the corresponding previously prepared class-positive stratum by ascending SHA-256 of the UTF-8 string "20261209|target-audit|{dataset}|{split}|{class_name}|{audit_id}". Within each selected image choose one matching label row (zero-based index i) by smallest SHA-256 of "20261209|target-box|{audit_id}|{i}". Display order uses SHA-256 of "20261209|blind-target|{audit_id}|{box_index}". This yielded 70 annotated targets in 66 distinct images (36 Y-PPE targets and 34 Construction-PPE targets; only two Construction-PPE no_boots validation images eligible in the original stratum). Target selection JSON SHA-256 dc43f88371bb5989c21af2fbe41dffc96e69e529a96b2b63f8aa7bc19db358aa. Hash refers to the private selection records in the execution order with assigned target IDs, serialized as compact Python json.dumps with separators=(',',':').

Separately select four images per dataset/split from the prior unconditioned sample by ascending SHA-256 of "20261209|unconditioned-screen|{dataset}|{split}|{audit_id}". Order by SHA-256 of "20261209|blind-unconditioned|{audit_id}". 24 images (12 per domain), one overlapping the target-screen image set, for 89 unique images overall. Private screen selection JSON SHA-256 634d559e0764f5975b2bdee1cf9889617b0e10c681bdd24ce23a869d217b6c14. The private mapping and observations are retained outside GitHub; source images and individual identifiers are not published.

## Review procedure and limitations
For targets, render full image and enlarged local region with the actual normalized YOLO box, without displaying the class name on the panels. Inspect coarse visual state and region; compare to expected class. Compatible means visually plausible region/state, not precise boundary agreement or verified absence of errors. Uncertain indicates occlusion, small size, ambiguous type or extent; suspected localization indicates apparent displacement to background/adjacent body region. For the six suspected localization cases, the original image/label coordinates were re-read and larger context crops reviewed; none of these six original images had an EXIF orientation tag. No manually drawn replacement GT or IoU against reference human boxes was produced. The same AI assistant prepared and viewed the panels; label masking in the display is not independently blinded human review. The screening was performed once, without independent raters or validated measurement performance.

For the 24 unconditioned images, show original and overlay of head/hand/footwear positive and negative labels. Flag images with at least one plausible unannotated visual negative state; uncertain visibility or absence of obvious problems is not equivalent to exhaustive label completeness. A candidate is not a confirmed omission under source annotation policy, and clothing/footwear appearance cannot establish certification or occupational PPE obligation. Where candidates were clear, underlying class lists and larger original images were checked. No object-level missing-label denominator was established.

## Results: target-level screening
| Dataset | Class | n | Compatible | Uncertain | Suspected localization |
|---|---|---:|---:|---:|---:|
| Y-PPE | no_helmet | 12 | 10 | 2 | 0 |
| Y-PPE | no_gloves | 12 | 10 | 2 | 0 |
| Y-PPE | no_boots | 12 | 11 | 1 | 0 |
| Construction-PPE | no_helmet | 12 | 10 | 0 | 2 |
| Construction-PPE | no_gloves | 12 | 7 | 3 | 2 |
| Construction-PPE | no_boots | 10 | 4 | 4 | 2 |
| Total | | 70 | 52 | 12 | 6 |

All six suspected localization cases were in Construction-PPE: head boxes substantially on background (2), hand boxes displaced to placard/background or forearm (2), and footwear boxes centered on shin rather than foot/shoe (2). They span train (1), validation (3), and test (2). These are actual AI-assisted visual observations from the selected boxes, requiring human confirmation; they do not demonstrate a systematic source-coordinate transformation or a quantified effect on detector performance. The reviewed targets are not an independent random sample of all dataset objects, and rates should not be extrapolated.

## Results: unconditioned image screening
| Dataset | Reviewed images | Candidate omission images | No clear candidate detected | Head candidates | Hand candidates | Footwear candidates |
|---|---:|---:|---:|---:|---:|---:|
| Y-PPE | 12 | 0 | 12 | 0 | 0 | 0 |
| Construction-PPE | 12 | 5 | 7 | 0 | 4 | 2 |

Candidate classes overlap in one Construction-PPE image. Examples include visible bare hands without corresponding hand-state labels and visible bare foot/low-cut footwear without a corresponding negative-footwear label. Low-cut shoe appearance does not establish protective certification. Similar-looking footwear may be positively annotated in other scenes; that is a policy ambiguity rather than an established wrong label. No candidate in the 12 Y-PPE images does not demonstrate completeness. No population inference, hypothesis test, error-rate CI, agreement coefficient or causal attribution is warranted.

## Relationship to reviewer requests
The historical pre-training Stage 3 qualitative mapping, full frozen-data integrity/structural audit, and this exploratory screening provide complementary evidence. The observed potential spatial mismatch and omissions motivate a limitation on semantic equivalence, and should not be concealed. R1.2/R2.3 are strengthened but remain partial pending qualified human validation; R1.4/R2.6 gain plausible annotation-related hypotheses, not an isolated failure mechanism. The 486-image human protocol remains incomplete. Priority validation queue: 18 target records (12 uncertain, 6 suspected localization) and five candidate-omission images; also independently review compatible cases to establish any broader validation claim. The private evidence bundle contains selected image panels and observations for author verification; only aggregate CSVs are committed here. Any AI-assisted method included in the manuscript must be disclosed accurately and approved/verified by the author; never call this an independent human audit or use these values as ground-truth quality rates.
