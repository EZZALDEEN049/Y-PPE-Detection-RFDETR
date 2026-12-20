# V36-E — Supplementary Material Master Index
Date: 2026-12-21
Repository branch: `research/v30-progressive-xai-2026-11-22`
Disposition: **AUDIT INDEX — NOT A SUBMISSION PACKAGE**

## 1. Current Array working-source set
The current Array transfer work is based on the V43-06A source set, not on the older research-master Markdown file. The exact current working source blobs are:

| Role | Repository path | Git blob SHA |
|---|---|---|
| Main manuscript | `research/seer-ppe/submissions/array/ARRAY_MANUSCRIPT_V43_06A_NUMERIC_STYLE_WORKING_2026-12-15.md` | `824fe8e5b3d95a48cc25550cccf5dc21635c6f31` |
| Supplement S1 | `research/seer-ppe/submissions/array/ARRAY_SUPPLEMENT_V43_02_S1_WORKING_2026-12-10.md` | `cb6b0f88bf828607c71bb0111bb1fb2f56a6f4f3` |
| Supplement S2 | `research/seer-ppe/submissions/array/ARRAY_SUPPLEMENT_V43_02_S2_WORKING_2026-12-10.md` | `367c91d98af324a184730a94258f83f0d29be2cb` |
| Build/QA manifest | `research/seer-ppe/submissions/array/V43_06A_BUILD_RESULT.json` | `011c93537f4b6ff1cfaedbbd7ef192c45b033b7e` |
| Official Array guide crosswalk | `research/seer-ppe/submissions/array/V43_06C_OFFICIAL_ARRAY_GUIDE_FULL_CROSSWALK_2026-12-15.md` | `36c220abb5f4bd87815c2aa1a05f7c1c8af9d03c` |

The main manuscript is a 48-target V38-B integrated article. S1 preserves the earlier ten-target V30/V33/V34 cohort. S2 preserves the separate 48-target V38-B extension. They are different cohorts and must not be pooled as one sample.

## 2. Main manuscript artwork — four separate vector PDFs
Canonical artwork directory:
`research/seer-ppe/submissions/results-in-engineering/artwork-publication/r5/`

| Figure | File | Size (bytes) | Git blob SHA | Function |
|---|---|---:|---|---|
| 1 | `Figure_1.pdf` | 21,465 | `29c7f05588d62d52818ec304974aef5d1827451f` | Ten-target historical spatial agreement summary |
| 2 | `Figure_2.pdf` | 23,449 | `f166243eb82d22037d6390b2ff77575d503491b7` | V38-B 45-estimable-target distribution/category summary |
| 3 | `Figure_3.pdf` | 20,631 | `a1202e86745d6df89bac0c66330baafc180f2667` | V38-B paired fill-operator and random-order controls |
| 4 | `Figure_4.pdf` | 24,413 | `37d1d8dfff737256fd1b511de264b2e3218d8820` | Conceptual human-supervised workflow schematic; not an experimental result |

## 3. Supplement S1 artwork — ten separate vector PDFs
Same canonical artwork directory:

| Supplementary figure | File | Size (bytes) | Git blob SHA |
|---|---|---:|---|
| S1 / H01 | `Figure_S1.pdf` | 37,475 | `a5a7bc0cc30d7b1f8113f507d8e0ad688470d740` |
| S2 / H02 | `Figure_S2.pdf` | 37,582 | `c9ee8826f1d1b1470122ae15623c184838d37b12` |
| S3 / H03 | `Figure_S3.pdf` | 37,779 | `b6f0250f226fd8703053437a3884c5036bcb9bde` |
| S4 / H04 | `Figure_S4.pdf` | 37,280 | `cd73dddac5dd5c0330baa9cc8ab76c9e84480590` |
| S5 / H05 | `Figure_S5.pdf` | 36,274 | `49391c3f5e5762a5437a2d92ce0af2178f2ffdc7` |
| S6 / H06 | `Figure_S6.pdf` | 37,352 | `e2448a47a4825d953c5eb7dab61edae702612d35` |
| S7 / H07 | `Figure_S7.pdf` | 37,296 | `901f128a8a58cb61cee52c386378f5dc3fce7749` |
| S8 / H08 | `Figure_S8.pdf` | 37,757 | `849a94460724e823c2eb73c2a9c897ca45109762` |
| S9 / H09 | `Figure_S9.pdf` | 37,386 | `3d54e848dde8e84b6950740c0dbb4fe59dd2bbd0` |
| S10 / H10 | `Figure_S10.pdf` | 37,627 | `f20954f0e1afec0648f9ca7578e1992c2ab3c7e7` |

All 14 artwork Git blob SHAs above were independently compared with the corresponding entries in `V43_06A_BUILD_RESULT.json`; **14/14 exact blob matches**.

## 4. Source evidence and numerical archives
| Evidence family | Path | Git blob SHA / note |
|---|---|---|
| V30 actual progressive-XAI result JSON | `research/seer-ppe/V30_ACTUAL_PROGRESSIVE_XAI_RESULTS_2026-11-22.json` | `729088f829bcdddcfbc4df5483be88399cccf605` |
| V30 independent numeric audit | `research/seer-ppe/V30_INDEPENDENT_NUMERIC_AUDIT_2026-11-22.json` | `b15be14837a7ea0dbdfac8d22801918964325f57` |
| V33 A5/A6 robustness results | `research/seer-ppe/V33_A5_A6_NUMERIC_ROBUSTNESS_2026-11-22.json` | `a3fd361a3d531c2765a4234fe22c593352e40d53` |
| V33-B actual 4×4 result JSON | `research/seer-ppe/V33_B_GRID4_ACTUAL_RESULTS_2026-11-22.json` | `31d4523d5fd434dc43610ad00cf9ab3339a9910f` |
| V33-B numeric audit | `research/seer-ppe/V33_B_GRID4_NUMERIC_AUDIT_2026-11-22.json` | `535f963f2f7c5e66ebda90fa5841fb13405b50b2` |
| V34-A aligned map/correlation JSON | `research/seer-ppe/V34A_SPATIAL_MAP_ALIGNMENT_RANK_CORRELATION_2026-11-22.json` | `0b1ce69853b275baafe9e0abc1474a29dbd84b69` |
| V34-A report | `research/seer-ppe/V34A_SPATIAL_MAP_ALIGNMENT_RANK_CORRELATION_REPORT_2026-11-22.md` | `08f3789560678f321c606928721201f711d52482` |
| V34-B figure manifest | `research/seer-ppe/figures/V34B_2026-11-22/V34B_FIGURES_MANIFEST_2026-11-22.json` | `ae20ff86694f099524a82c63fd2741305e7bb6ae` |
| V34-B figure metrics CSV | `research/seer-ppe/figures/V34B_2026-11-22/V34B_FIGURE_METRICS_2026-11-22.csv` | `fdc5e7db526579bda14b3a8dafa0ec810fa1459c` |
| V38-B raw result JSON | `research/seer-ppe/outputs/v38b_authorized_2026-11-23/V38_B_ACTUAL_XAI_RESULTS_2026-11-23.json` | `aff9f7dc6c754e79d0af75a071a94bbba4338b6e` |
| V38-B attempt ledger JSONL | `research/seer-ppe/outputs/v38b_authorized_2026-11-23/V38_B_ACTUAL_XAI_RESULTS_2026-11-23.json.attempts.jsonl` | `da345028e9dadb0c185f939b9305c11b41909fe9` |
| V38-B final numeric summary | `research/seer-ppe/outputs/v38b_authorized_2026-11-23/V38_B_FINAL_NUMERICAL_RESULTS_SUMMARY_2026-11-23.json` | `f65cd9c0d91159fb47c1e73701ab7c97e8ecf006` |

## 5. Supplement contents and scope
- **S1:** 13-page working supplement; 2 tables; 10 paired-grid maps H01–H10. These are the historical 10-target/8-image cohort.
- **S2:** 9-page working supplement; 7 tables; all 48 V38-B target rows, including T05, T30 and T47 as ambiguous/undefined; operator and random-order controls. No target is replaced and no undefined coefficient is imputed.
- **Main manuscript:** 19-page review PDF in V43-06A build record; 6 tables; 4 embedded figures; 7 display equations; 24 references.
- **V43-06A review archive:** `research/seer-ppe/exports/ARRAY_V43_06A_AUTHOR_REVIEW.zip`; 12,748,849 bytes. Build manifest reports SHA-256 `4478630162b5f78f1164d708da11e4ac753cd6c0bd7280ea3905aef925345967`. The package status is review-only; the build manifest explicitly says automated checks are not visual approval.

## 6. Research-only graphics not to be confused with upload artwork
The V34-B analysis directory also retains ten PNG target maps, one summary PNG, a metrics CSV, a figure manifest and a multipage paired-heatmap PDF. The ten PNGs are data-derived source/inspection assets; the current Array author-review build uses the 14 separate vector PDFs listed above. The multipage PDF is not a substitute for the 10 individually numbered supplementary figure files.

**Duplicate archive anomaly:** two copies of `V34B_PAIRED_HEATMAPS_2026-11-22.pdf` exist at the V34-B root and in a nested `V34B_2026-11-22/` directory. Both report 140,479 bytes but have different Git blob SHAs (`90c9385329b840c96239f5a8a7b93d91c53a1470` vs `e89154a6f5f16a0df3dd8d0fe664d43c02245b67`). Their content difference has not been inspected. Preserve both in the research archive; do not include both in the journal package.

## 7. Release restrictions
This index does not certify raw-photo redistribution rights, participant consent, guardian permission, institutional ethics approval, or Zenodo byte/license correspondence. No raw worker photographs are included in S1/S2. Zenodo verification remains deferred to the final pre-release stage by author instruction.
