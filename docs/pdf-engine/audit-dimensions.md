# Bacteriology v14 — figure dimensions / pairing audit

Read-only audit of the 367 tiered figures. No site or PDF-engine files were edited; this report is the only output.

## Method and geometry

- Source of truth for membership/tier: `pdf-engine/figure-tiers.json`; image files resolved under `site/`.
- Interpreter: `pdf-engine/.venv/bin/python` (Python 3.12.3) — **PIL is present, version 13.0.0**. Dimensions read with `PIL.Image` + `ImageOps.exif_transpose` (no file actually needed transposing: 366 have no EXIF orientation, 1 has orientation 1).
- All 367 paths exist and decode: 366 JPEG + 1 PNG (`figures/lectures/ch19/ch19_chlamydia_life_cycle.png`, XL). No duplicate file hashes.
- Aspect = width / height. **Portrait** = aspect < 0.80 (as briefed). The current engine additionally tags aspect < 0.85 as `fig-portrait`; that wider set is reported for cross-check.
- Print geometry: A4 template margins are 14 mm each side, so text width = 182 mm and content height = 245 mm (297 − 29 − 23). Paired-column width is taken as **82 mm** as briefed (half of 182 mm less gutter/padding/border). Height in a pair = 82 / aspect; effective resolution in a pair = width_px × 25.4 / 82 dpi.
- **Tiny-pixel** = width < 484 px, i.e. < 150 dpi when printed 82 mm wide (484 = 150 × 82 / 25.4, rounded). 150 dpi is used as a floor heuristic, not a legibility guarantee — a label-dense 160 dpi figure can still be unreadable, and a simple photo at 130 dpi can be fine. Pixel counts say nothing about JPEG artefacts or label size inside the image; those need visual checks.
- Tier is treated as detail density (XL most detail → S least), per the engine/template comments, *not* as pixel size — the data below confirm the two barely correlate.

## Headline findings

1. **Portrait (aspect < 0.80): 24 figures (6.5%)** — XL 15, L 3, M 2, S 4. In an 82 mm column each is >102.5 mm tall before its caption; the two most extreme exceed 165 mm. **None of the 24 should ever be paired.** They need solo, height-capped placement — *not* literal full text width (182 mm wide would make a 0.47-aspect figure 388 mm tall, taller than the page).
2. **Tiny-pixel (width < 484 px, <150 dpi at 82 mm): 50 figures (13.6%)** — XL 15, L 14, M 8, S 13. Only 13 are under 400 px and only 2 under 323 px (<100 dpi at 82 mm), so this is a softness problem, not a thumbnail problem.
3. **The dangerous overlap is detail × tiny: 29 XL/L figures are tiny-pixel** (XL 15 of 86, L 14 of 133). These are exactly the figures whose labels most need size and whose pixels least support it. Pairing them at 82 mm shrinks them below their solo tier width; enlarging them to full width drops dpi further. The real fix is re-sourcing at higher resolution; layout can only choose the least-bad size (solo at tier width).
4. **15 figures are both portrait and tiny** (XL 9, L 2, M 2, S 2); the union of portrait ∪ tiny is 59 figures.
5. **Wide detail figures are the mirror problem: 32 XL/L figures have aspect > 2.0** (XL 13, L 19), so in an 82 mm column they are ≤41 mm tall and their labels shrink proportionally. These genuinely need solo placement wider than a column. Overall 45 figures (all tiers) have aspect > 2.0 and 111 have aspect > 1.6.
6. Applying the never-pair rules in §4 gives **125 never-pair figures (34.1%)** once the existing all-XL rule is included, leaving a pairable pool of 242. Even inside that pool, 17 are tiny-pixel M/S figures that should be width-capped rather than stretched to fill 82 mm.
7. Tier does not predict pixels: median width is XL 732 px, L 741 px, M 757 px, S 666 px. Any v14 sizing rule keyed on tier alone will mis-size roughly one figure in seven on resolution grounds; it needs the aspect/width guards below.

## 1. Distribution by tier

| Tier | n | Share | Width px, median [IQR] | Width range | Height px, median | Aspect, median [IQR] | Portrait <0.80 | <0.85 (engine) | Wide >2.0 | Tiny <484 px | Median dpi @82 mm |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| XL | 86 | 23.4% | 732 [541–1000] | 290–2162 | 530 | 1.34 [0.99–1.79] | 15 | 18 | 13 | 15 | 227 |
| L | 133 | 36.2% | 741 [605–1000] | 393–3850 | 507 | 1.46 [1.13–1.79] | 3 | 4 | 19 | 14 | 230 |
| M | 63 | 17.2% | 757 [555–1000] | 323–2617 | 514 | 1.33 [1.19–1.68] | 2 | 3 | 7 | 8 | 234 |
| S | 85 | 23.2% | 666 [514–1000] | 306–1920 | 500 | 1.39 [1.15–1.52] | 4 | 5 | 6 | 13 | 206 |
| ALL | 367 | 100.0% | 731 [572–1000] | 290–3850 | 514 | 1.38 [1.12–1.75] | 24 | 30 | 45 | 50 | 226 |

Reading: XL is the most portrait-heavy tier (15/86 = 17.4% portrait, vs 2.3% for L) and, with S, the most tiny-heavy (17.4% and 15.3%). L is the widest tier (19/133 aspect > 2). L has the lowest portrait and tiny rates; XL is the outlier tier on portrait share.

### Aspect bands by tier

| Aspect | XL | L | M | S | All |
| --- | --- | --- | --- | --- | --- |
| <0.50 | 2 | 0 | 0 | 0 | 2 |
| 0.50–0.65 | 4 | 0 | 0 | 0 | 4 |
| 0.65–0.80 | 9 | 3 | 2 | 4 | 18 |
| 0.80–1.00 | 7 | 11 | 5 | 7 | 30 |
| 1.00–1.25 | 8 | 32 | 13 | 14 | 67 |
| 1.25–1.60 | 26 | 39 | 26 | 44 | 135 |
| 1.60–2.00 | 16 | 28 | 10 | 10 | 64 |
| 2.00–<3.00 | 11 | 19 | 7 | 5 | 42 |
| ≥3.00 | 3 | 1 | 0 | 1 | 5 |

### Width / effective-resolution bands (at 82 mm paired column)

| Width band | XL | L | M | S | All |
| --- | --- | --- | --- | --- | --- |
| <323 px (<100 dpi) | 1 | 0 | 0 | 1 | 2 |
| 323–399 px (100–123 dpi) | 2 | 3 | 3 | 3 | 11 |
| 400–483 px (124–149 dpi) | 12 | 11 | 5 | 9 | 37 |
| 484–645 px (150–199 dpi) | 19 | 32 | 18 | 24 | 93 |
| 646–968 px (200–299 dpi) | 25 | 43 | 19 | 25 | 112 |
| ≥969 px (≥300 dpi) | 27 | 44 | 18 | 23 | 112 |

So at column width, 224 figures (61.0%) reach ≥200 dpi and 112 reach ≥300 dpi; pairing is resolution-safe for the majority. The problem is concentrated in the 50-figure tiny tail, over half of it XL/L.

### Height if paired at 82 mm wide

| Image height in pair (caption excluded) | Figures |
| --- | --- |
| <35 mm (aspect >2.34) | 20 |
| 35–50 mm | 86 |
| 50–70 mm | 159 |
| 70–82 mm | 40 |
| 82–102.5 mm (aspect 0.80–1.00) | 38 |
| 102.5–130 mm (portrait) | 20 |
| >130 mm (aspect <0.63) | 4 |

A pair is as tall as its taller member (plus captions), so any portrait member forces a >102.5 mm row and leaves the partner floating in whitespace — or, with `break-inside:avoid`, pushes the whole row to the next page. Only 4 figures exceed 130 mm in a column, but all 24 portrait figures exceed 102.5 mm.

## 2. What current solo tier widths do to resolution

Current template solo widths (share of 182 mm text width): XL 70% = 127.4 mm, L 58% = 105.6 mm, M 46% = 83.7 mm, S 38% = 69.2 mm. Note M solo (83.7 mm) ≈ paired column (82 mm), and S solo is *narrower* than a pair column — pairing an S figure at full column width enlarges it ~18% beyond its designed size.

| Tier | Solo width (mm) | Median dpi at solo width | <100 dpi | <150 dpi | <200 dpi |
| --- | --- | --- | --- | --- | --- |
| XL | 127.4 | 146 | 17 | 44 | 74 |
| L | 105.6 | 178 | 3 | 40 | 77 |
| M | 83.7 | 230 | 1 | 9 | 26 |
| S | 69.2 | 244 | 0 | 6 | 22 |

Even solo at tier width, 99 figures print below 150 dpi — XL is worst (44/86 below 150 dpi, median only ~146 dpi) because it is given the most width on similar pixels. **Full-width placement therefore cannot be the remedy for tiny XL/L figures**; it trades label size against sharpness. v14 should decide that trade-off per figure (labels legible-but-soft usually beats sharp-but-tiny for study use), and the re-source list in Appendix B is where real improvement lives.

## 3. Concentration by chapter

| Chapter | Figures | Portrait <0.80 | Tiny <484 px | Never-pair (§4) |
| --- | --- | --- | --- | --- |
| ch01 | 12 | 0 | 1 | 4 |
| ch02 | 28 | 6 | 6 | 16 |
| ch03 | 15 | 0 | 1 | 3 |
| ch04 | 19 | 1 | 2 | 5 |
| ch05 | 35 | 5 | 9 | 13 |
| ch06 | 17 | 2 | 3 | 6 |
| ch07 | 28 | 1 | 3 | 14 |
| ch08 | 17 | 1 | 2 | 7 |
| ch09 | 16 | 0 | 1 | 5 |
| ch10 | 11 | 0 | 1 | 3 |
| ch11 | 22 | 4 | 4 | 9 |
| ch12 | 31 | 1 | 3 | 10 |
| ch13 | 18 | 0 | 2 | 6 |
| ch14 | 31 | 0 | 5 | 4 |
| ch15 | 12 | 2 | 1 | 4 |
| ch16 | 10 | 1 | 3 | 2 |
| ch17 | 11 | 0 | 2 | 4 |
| ch18 | 20 | 0 | 1 | 9 |
| ch19 | 14 | 0 | 0 | 1 |

Portrait/tiny risk concentrates in ch02 (6 portrait), ch05 (5 portrait, 9 tiny) and ch11 (4 portrait); ch19 is clean on both axes. A v14 pilot on ch02 + ch05 would exercise almost every failure mode.

## 4. Never-pair / solo rules for v14

Flag codes used in the tables: **P** portrait <0.80, **p~** near-portrait 0.80–0.85, **T** tiny <484 px, **W** wide >2.0, **D** detail tier XL/L.

| Rule | Set | Count | Placement |
| --- | --- | --- | --- |
| R1 | All XL (existing engine rule; detail density) | 86 | Solo at XL width; portrait XL height-capped (see R2) |
| R2 | Portrait aspect <0.80, any tier | 24 | Never pair. Solo, centred, height-capped — width follows from height × aspect. Do not stretch to text width. |
| R3 | XL/L and tiny (<484 px) | 29 | Never pair (82 mm < solo tier width, labels shrink). Solo at tier width; queue for higher-resolution re-source. |
| R4 | XL/L and wide (aspect >2.0) | 32 | Never pair (height ≤41 mm in column). Solo wider than a column — tier width or full text width. |
| R5 | M/S and tiny (<484 px) | 21 | Pair only width-capped at ≤150-dpi width (px × 0.169 mm), not stretched to fill 82 mm; or solo at/below that cap. |
| R6 | Near-portrait 0.80–0.85, or M/S wide >2.0 | 19 | Pair only with a height-matched partner (partner height at 82 mm within ~15%); otherwise solo. |

R2 ∪ R3 ∪ R4 = **73 figures** that must never be paired on dimension grounds alone (XL 34, L 33, M 2, S 4). Adding R1 (all XL) gives **125 never-pair** and a pairable pool of **242** (L 100, M 61, S 81). Within that pool, R5/R6 still constrain 32 figures.

Two cautions on “full-width”: (i) for portrait figures full width is geometrically impossible — height cap is the controlling constraint, and for the most extreme XL portrait (`ch02/fig_029.jpg`, aspect 0.469) even a 110 mm height cap yields only a ~52 mm wide image, so v14 may want a taller cap (~120–140 mm, still well inside the 245 mm content height) for solo portrait XL/L rather than the current 108/86 mm portrait caps; (ii) for tiny figures full width lowers dpi (see §2) — it is a legibility gamble, not a quality fix.

## 5. Worst 30 — pairing/layout risk ranking

Ranked by a transparent risk score, not by image quality: tier weight (XL 30, L 20, M 10, S 0) + portrait term max(0, 0.85 − aspect) × 100 + low-resolution term max(0, 180 − dpi@82 mm) × 0.5 + wide-detail term (aspect − 1.6) × 20 for XL/L with aspect > 1.6. “Max w @150 dpi” is the widest the figure can print before dropping under 150 dpi. Height@82 is image height if paired in an 82 mm column (caption excluded).

| # | Figure | Tier | Pixels | Aspect | dpi @82 | Height@82 (mm) | Max w @150 dpi (mm) | Flags | Score |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | `figures/lectures/ch02/v9_a887c8be0968.jpg` | XL | 349×709 | 0.492 | 108 | 167 | 59 | P+T+D | 101.7 |
| 2 | `figures/lectures/ch02/fig_009.jpg` | XL | 377×601 | 0.627 | 117 | 131 | 64 | P+T+D | 83.9 |
| 3 | `figures/lectures/ch06/gen_s19_14.jpg` | XL | 290×363 | 0.799 | 90 | 103 | 49 | P+T+D | 80.2 |
| 4 | `figures/lectures/ch08/fig_007.jpg` | XL | 401×538 | 0.745 | 124 | 110 | 68 | P+T+D | 68.4 |
| 5 | `figures/lectures/ch02/fig_029.jpg` | XL | 663×1414 | 0.469 | 205 | 175 | 112 | P+D | 68.1 |
| 6 | `figures/lectures/ch08/fig_003.jpg` | XL | 1000×289 | 3.460 | 310 | 24 | 169 | W+D | 67.2 |
| 7 | `figures/lectures/ch05/fig_019.jpg` | XL | 494×800 | 0.618 | 153 | 133 | 84 | P+D | 66.7 |
| 8 | `figures/lectures/ch03/ch03_hemocytometer_openstax.jpg` | XL | 1300×385 | 3.377 | 403 | 24 | 220 | W+D | 65.5 |
| 9 | `figures/lectures/ch15/fig_019.jpg` | XL | 433×597 | 0.725 | 134 | 113 | 73 | P+T+D | 65.4 |
| 10 | `figures/lectures/ch12/fig_039.jpg` | XL | 486×750 | 0.648 | 151 | 127 | 82 | P+D | 64.9 |
| 11 | `figures/lectures/ch02/fig_003.jpg` | XL | 467×687 | 0.680 | 145 | 121 | 79 | P+T+D | 64.7 |
| 12 | `figures/lectures/ch15/v9_93aeb92b40dd.jpg` | L | 800×210 | 3.810 | 248 | 22 | 135 | W+D | 64.2 |
| 13 | `figures/lectures/ch02/v9_0d5ecd6449a2.jpg` | XL | 420×554 | 0.758 | 130 | 108 | 71 | P+T+D | 64.1 |
| 14 | `figures/lectures/ch05/fig_014.jpg` | XL | 508×787 | 0.645 | 157 | 127 | 86 | P+D | 61.8 |
| 15 | `figures/lectures/ch02/fig_043.jpg` | XL | 460×620 | 0.742 | 142 | 111 | 78 | P+T+D | 59.6 |
| 16 | `figures/lectures/ch05/fig_042.jpg` | XL | 400×342 | 1.170 | 124 | 70 | 68 | T+D | 58.0 |
| 17 | `figures/lectures/ch11/v9_a4514f08f72b.jpg` | XL | 891×297 | 3.000 | 276 | 27 | 151 | W+D | 58.0 |
| 18 | `figures/lectures/ch05/fig_002.jpg` | L | 397×507 | 0.783 | 123 | 105 | 67 | P+T+D | 55.2 |
| 19 | `figures/lectures/ch07/v9_2fa9c2c2d085.jpg` | XL | 424×288 | 1.472 | 131 | 56 | 72 | T+D | 54.3 |
| 20 | `figures/lectures/ch07/v9_949c210eb6b3.jpg` | XL | 424×328 | 1.293 | 131 | 63 | 72 | T+D | 54.3 |
| 21 | `figures/lectures/ch07/v9_c98b9d4f3d1e.jpg` | XL | 424×324 | 1.309 | 131 | 63 | 72 | T+D | 54.3 |
| 22 | `figures/lectures/ch11/fig_026.jpg` | S | 345×511 | 0.675 | 107 | 121 | 58 | P+T | 54.1 |
| 23 | `figures/lectures/ch05/fig_044.jpg` | M | 373×500 | 0.746 | 116 | 110 | 63 | P+T | 52.6 |
| 24 | `figures/lectures/ch08/fig_024.jpg` | XL | 1000×370 | 2.703 | 310 | 30 | 169 | W+D | 52.1 |
| 25 | `figures/lectures/ch05/fig_008.jpg` | XL | 479×607 | 0.789 | 148 | 104 | 81 | P+T+D | 51.9 |
| 26 | `figures/lectures/ch09/v9_14d180b512f3.jpg` | XL | 443×437 | 1.014 | 137 | 81 | 75 | T+D | 51.4 |
| 27 | `figures/lectures/ch02/fig_012.jpg` | XL | 455×545 | 0.835 | 141 | 98 | 77 | p~+T+D | 51.0 |
| 28 | `figures/lectures/ch11/fig_015.jpg` | L | 473×669 | 0.707 | 147 | 116 | 80 | P+T+D | 51.0 |
| 29 | `figures/lectures/ch06/gen_s19_15.jpg` | M | 323×365 | 0.885 | 100 | 93 | 55 | T | 50.0 |
| 30 | `figures/lectures/ch12/v9_cf9d21ed1211.jpg` | L | 393×367 | 1.071 | 122 | 77 | 67 | T+D | 49.1 |

Composition of the worst 30: XL 23, L 4, M 2, S 1; 17 portrait, 21 tiny, 5 wide. The single worst case, `ch02/v9_a887c8be0968.jpg` (XL, 349×709, aspect 0.492), is simultaneously near the portrait extreme and the tiny extreme: 167 mm tall in a column at only 108 dpi, and just 59 mm wide even at the 150-dpi cap. `ch06/gen_s19_14.jpg` (XL, 290×363) is the smallest image in the set by width — 90 dpi in a column, ~58 dpi at XL solo width (127.4 mm) — and is the top re-source candidate. Conversely `ch08/fig_003.jpg` and `ch03/ch03_hemocytometer_openstax.jpg` rank high purely on wide-detail geometry despite excellent pixels; solo wide placement fully solves them.

## Appendix A — all portrait figures (aspect < 0.80), most extreme first

| Figure | Tier | Pixels | Aspect | Height@82 (mm) | dpi @82 | Flags |
| --- | --- | --- | --- | --- | --- | --- |
| `figures/lectures/ch02/fig_029.jpg` | XL | 663×1414 | 0.469 | 175 | 205 | P+D |
| `figures/lectures/ch02/v9_a887c8be0968.jpg` | XL | 349×709 | 0.492 | 167 | 108 | P+T+D |
| `figures/lectures/ch05/fig_019.jpg` | XL | 494×800 | 0.618 | 133 | 153 | P+D |
| `figures/lectures/ch02/fig_009.jpg` | XL | 377×601 | 0.627 | 131 | 117 | P+T+D |
| `figures/lectures/ch05/fig_014.jpg` | XL | 508×787 | 0.645 | 127 | 157 | P+D |
| `figures/lectures/ch12/fig_039.jpg` | XL | 486×750 | 0.648 | 127 | 151 | P+D |
| `figures/lectures/ch11/fig_026.jpg` | S | 345×511 | 0.675 | 121 | 107 | P+T |
| `figures/lectures/ch02/fig_003.jpg` | XL | 467×687 | 0.680 | 121 | 145 | P+T+D |
| `figures/lectures/ch11/v9_5dfb7964ff51.jpg` | M | 459×664 | 0.691 | 119 | 142 | P+T |
| `figures/lectures/ch11/fig_015.jpg` | L | 473×669 | 0.707 | 116 | 147 | P+T+D |
| `figures/lectures/ch15/fig_019.jpg` | XL | 433×597 | 0.725 | 113 | 134 | P+T+D |
| `figures/lectures/ch15/v9_171222e28176.jpg` | L | 640×880 | 0.727 | 113 | 198 | P+D |
| `figures/lectures/ch16/fig_004.jpg` | S | 350×480 | 0.729 | 112 | 108 | P+T |
| `figures/lectures/ch06/gen_s28_18.jpg` | XL | 657×888 | 0.740 | 111 | 204 | P+D |
| `figures/lectures/ch02/fig_043.jpg` | XL | 460×620 | 0.742 | 111 | 142 | P+T+D |
| `figures/lectures/ch08/fig_007.jpg` | XL | 401×538 | 0.745 | 110 | 124 | P+T+D |
| `figures/lectures/ch05/fig_044.jpg` | M | 373×500 | 0.746 | 110 | 116 | P+T |
| `figures/lectures/ch04/fig_003.jpg` | S | 817×1089 | 0.750 | 109 | 253 | P |
| `figures/lectures/ch07/fig_004.jpg` | S | 746×990 | 0.754 | 109 | 231 | P |
| `figures/lectures/ch02/v9_0d5ecd6449a2.jpg` | XL | 420×554 | 0.758 | 108 | 130 | P+T+D |
| `figures/lectures/ch05/fig_002.jpg` | L | 397×507 | 0.783 | 105 | 123 | P+T+D |
| `figures/lectures/ch11/fig_017.jpg` | XL | 800×1014 | 0.789 | 104 | 248 | P+D |
| `figures/lectures/ch05/fig_008.jpg` | XL | 479×607 | 0.789 | 104 | 148 | P+T+D |
| `figures/lectures/ch06/gen_s19_14.jpg` | XL | 290×363 | 0.799 | 103 | 90 | P+T+D |

Near-portrait (0.80 ≤ aspect < 0.85, engine `fig-portrait` but above the briefed threshold): 6 figures — `figures/lectures/ch04/fig_008.jpg` (M, 0.825), `figures/lectures/ch04/fig_028.jpg` (S, 0.829), `figures/lectures/ch02/fig_012.jpg` (XL, 0.835), `figures/lectures/ch05/v9_f547c5eb03e3.jpg` (XL, 0.840), `figures/lectures/ch07/ch07_folate_pathway_wikimedia.jpg` (XL, 0.841), `figures/lectures/ch06/gen_s02_01.jpg` (L, 0.847). Treat under R6.

## Appendix B — all tiny-pixel figures (width < 484 px, <150 dpi @82 mm), smallest first

| Figure | Tier | Pixels | Aspect | dpi @82 | Max w @150 dpi (mm) | Flags |
| --- | --- | --- | --- | --- | --- | --- |
| `figures/lectures/ch06/gen_s19_14.jpg` | XL | 290×363 | 0.799 | 90 | 49 | P+T+D |
| `figures/lectures/ch16/v9_c7256058708a.jpg` | S | 306×202 | 1.515 | 95 | 52 | T |
| `figures/lectures/ch06/gen_s19_15.jpg` | M | 323×365 | 0.885 | 100 | 55 | T |
| `figures/lectures/ch11/fig_026.jpg` | S | 345×511 | 0.675 | 107 | 58 | P+T |
| `figures/lectures/ch02/v9_a887c8be0968.jpg` | XL | 349×709 | 0.492 | 108 | 59 | P+T+D |
| `figures/lectures/ch16/fig_004.jpg` | S | 350×480 | 0.729 | 108 | 59 | P+T |
| `figures/lectures/ch05/fig_044.jpg` | M | 373×500 | 0.746 | 116 | 63 | P+T |
| `figures/lectures/ch02/fig_009.jpg` | XL | 377×601 | 0.627 | 117 | 64 | P+T+D |
| `figures/lectures/ch04/v9_db9524c64bf2.jpg` | M | 387×298 | 1.299 | 120 | 66 | T |
| `figures/lectures/ch10/v9_726b0b6a9f41.jpg` | S | 388×320 | 1.212 | 120 | 66 | T |
| `figures/lectures/ch12/v9_cf9d21ed1211.jpg` | L | 393×367 | 1.071 | 122 | 67 | T+D |
| `figures/lectures/ch14/v9_bfa340765e30.jpg` | L | 396×320 | 1.238 | 123 | 67 | T+D |
| `figures/lectures/ch05/fig_002.jpg` | L | 397×507 | 0.783 | 123 | 67 | P+T+D |
| `figures/lectures/ch05/fig_042.jpg` | XL | 400×342 | 1.170 | 124 | 68 | T+D |
| `figures/lectures/ch05/fig_057.jpg` | S | 400×401 | 0.998 | 124 | 68 | T |
| `figures/lectures/ch08/fig_007.jpg` | XL | 401×538 | 0.745 | 124 | 68 | P+T+D |
| `figures/lectures/ch14/v9_29f6e1c47297.jpg` | S | 405×239 | 1.695 | 125 | 69 | T |
| `figures/lectures/ch17/v9_ec5d310add06.jpg` | M | 407×264 | 1.542 | 126 | 69 | T |
| `figures/lectures/ch05/fig_016.jpg` | L | 416×449 | 0.927 | 129 | 70 | T+D |
| `figures/lectures/ch02/v9_0d5ecd6449a2.jpg` | XL | 420×554 | 0.758 | 130 | 71 | P+T+D |
| `figures/lectures/ch13/v9_d3f69a95ab35.jpg` | S | 423×278 | 1.522 | 131 | 72 | T |
| `figures/lectures/ch07/v9_2fa9c2c2d085.jpg` | XL | 424×288 | 1.472 | 131 | 72 | T+D |
| `figures/lectures/ch07/v9_949c210eb6b3.jpg` | XL | 424×328 | 1.293 | 131 | 72 | T+D |
| `figures/lectures/ch07/v9_c98b9d4f3d1e.jpg` | XL | 424×324 | 1.309 | 131 | 72 | T+D |
| `figures/lectures/ch13/v9_b2fc356b426d.jpg` | L | 424×374 | 1.134 | 131 | 72 | T+D |
| `figures/lectures/ch01/fig_011.jpg` | L | 425×380 | 1.118 | 132 | 72 | T+D |
| `figures/lectures/ch03/v9_70239cce5e8a.jpg` | L | 430×417 | 1.031 | 133 | 73 | T+D |
| `figures/lectures/ch15/fig_019.jpg` | XL | 433×597 | 0.725 | 134 | 73 | P+T+D |
| `figures/lectures/ch14/v9_ba48e7e6a54d.jpg` | S | 439×300 | 1.463 | 136 | 74 | T |
| `figures/lectures/ch05/fig_037.jpg` | S | 440×394 | 1.117 | 136 | 75 | T |
| `figures/lectures/ch14/fig_048.jpg` | L | 441×463 | 0.952 | 137 | 75 | T+D |
| `figures/lectures/ch09/v9_14d180b512f3.jpg` | XL | 443×437 | 1.014 | 137 | 75 | T+D |
| `figures/lectures/ch11/fig_041.jpg` | S | 448×336 | 1.333 | 139 | 76 | T |
| `figures/lectures/ch14/v9_e5937e16e1fa.jpg` | S | 448×287 | 1.561 | 139 | 76 | T |
| `figures/lectures/ch04/fig_028.jpg` | S | 452×545 | 0.829 | 140 | 77 | p~+T |
| `figures/lectures/ch02/fig_012.jpg` | XL | 455×545 | 0.835 | 141 | 77 | p~+T+D |
| `figures/lectures/ch11/v9_5dfb7964ff51.jpg` | M | 459×664 | 0.691 | 142 | 78 | P+T |
| `figures/lectures/ch02/fig_043.jpg` | XL | 460×620 | 0.742 | 142 | 78 | P+T+D |
| `figures/lectures/ch08/fig_017.jpg` | L | 462×360 | 1.283 | 143 | 78 | T+D |
| `figures/lectures/ch12/fig_014.jpg` | L | 462×350 | 1.320 | 143 | 78 | T+D |
| `figures/lectures/ch18/tb_p18_19.jpg` | L | 464×345 | 1.345 | 144 | 79 | T+D |
| `figures/lectures/ch02/fig_003.jpg` | XL | 467×687 | 0.680 | 145 | 79 | P+T+D |
| `figures/lectures/ch17/v9_db9a9de17ed8.jpg` | M | 471×320 | 1.472 | 146 | 80 | T |
| `figures/lectures/ch06/v9_2756db7fc323.jpg` | L | 472×225 | 2.098 | 146 | 80 | T+W+D |
| `figures/lectures/ch05/fig_055.jpg` | M | 473×427 | 1.108 | 147 | 80 | T |
| `figures/lectures/ch11/fig_015.jpg` | L | 473×669 | 0.707 | 147 | 80 | P+T+D |
| `figures/lectures/ch16/fig_002.jpg` | L | 478×440 | 1.086 | 148 | 81 | T+D |
| `figures/lectures/ch05/fig_008.jpg` | XL | 479×607 | 0.789 | 148 | 81 | P+T+D |
| `figures/lectures/ch05/fig_053.jpg` | S | 480×480 | 1.000 | 149 | 81 | T |
| `figures/lectures/ch12/fig_045.jpg` | M | 480×480 | 1.000 | 149 | 81 | T |

## Appendix C — XL/L wide figures (aspect > 2.0) needing solo wider-than-column placement

| Figure | Tier | Pixels | Aspect | Height@82 (mm) | dpi @82 | Flags |
| --- | --- | --- | --- | --- | --- | --- |
| `figures/lectures/ch15/v9_93aeb92b40dd.jpg` | L | 800×210 | 3.810 | 22 | 248 | W+D |
| `figures/lectures/ch08/fig_003.jpg` | XL | 1000×289 | 3.460 | 24 | 310 | W+D |
| `figures/lectures/ch03/ch03_hemocytometer_openstax.jpg` | XL | 1300×385 | 3.377 | 24 | 403 | W+D |
| `figures/lectures/ch11/v9_a4514f08f72b.jpg` | XL | 891×297 | 3.000 | 27 | 276 | W+D |
| `figures/lectures/ch08/fig_024.jpg` | XL | 1000×370 | 2.703 | 30 | 310 | W+D |
| `figures/lectures/ch05/fig_017.jpg` | L | 1000×377 | 2.653 | 31 | 310 | W+D |
| `figures/lectures/ch05/fig_011.jpg` | L | 1000×392 | 2.551 | 32 | 310 | W+D |
| `figures/lectures/ch01/fig_018.jpg` | L | 1000×399 | 2.506 | 33 | 310 | W+D |
| `figures/lectures/ch12/fig_017.jpg` | L | 1000×400 | 2.500 | 33 | 310 | W+D |
| `figures/lectures/ch02/fig_ch2-s1.jpg` | XL | 1280×535 | 2.393 | 34 | 396 | W+D |
| `figures/lectures/ch06/v9_e4235f201017.jpg` | XL | 624×262 | 2.382 | 34 | 193 | W+D |
| `figures/lectures/ch13/v9_4a5235911a4a.jpg` | XL | 1152×491 | 2.346 | 35 | 357 | W+D |
| `figures/lectures/ch10/fig_shigella_path.jpg` | L | 1000×433 | 2.309 | 36 | 310 | W+D |
| `figures/lectures/ch13/v9_e7ea4077ddd4.jpg` | XL | 1845×820 | 2.250 | 36 | 572 | W+D |
| `figures/lectures/ch04/ch04_disinfectant_hierarchy_cropped.jpg` | XL | 720×321 | 2.243 | 37 | 223 | W+D |
| `figures/lectures/ch13/fig_034.jpg` | L | 779×348 | 2.239 | 37 | 241 | W+D |
| `figures/lectures/ch02/v9_69211fdbd2cd.jpg` | L | 841×381 | 2.207 | 37 | 261 | W+D |
| `figures/lectures/ch06/v9_b09cb8fb0978.jpg` | L | 685×315 | 2.175 | 38 | 212 | W+D |
| `figures/lectures/ch03/fig_022.jpg` | XL | 1000×463 | 2.160 | 38 | 310 | W+D |
| `figures/lectures/ch12/v9_f30ffd16b9e3.jpg` | L | 3850×1815 | 2.121 | 39 | 1193 | W+D |
| `figures/lectures/ch11/v9_b5e8f69adbdc.jpg` | L | 560×265 | 2.113 | 39 | 173 | W+D |
| `figures/lectures/ch06/v9_2756db7fc323.jpg` | L | 472×225 | 2.098 | 39 | 146 | T+W+D |
| `figures/lectures/ch13/fig_033.jpg` | L | 1000×479 | 2.088 | 39 | 310 | W+D |
| `figures/lectures/ch18/tb_p10_10.jpg` | L | 1000×479 | 2.088 | 39 | 310 | W+D |
| `figures/lectures/ch18/tb_p10_09.jpg` | L | 1000×480 | 2.083 | 39 | 310 | W+D |
| `figures/lectures/ch07/v9_e9af7e6b47bf.jpg` | XL | 1063×514 | 2.068 | 40 | 329 | W+D |
| `figures/lectures/ch02/fig_006.jpg` | XL | 709×343 | 2.067 | 40 | 220 | W+D |
| `figures/lectures/ch01/v9_345bb6f88de7.jpg` | L | 660×321 | 2.056 | 40 | 204 | W+D |
| `figures/lectures/ch17/v9_78cc7c618c17.jpg` | L | 640×313 | 2.045 | 40 | 198 | W+D |
| `figures/lectures/ch05/fig_005.jpg` | L | 1000×495 | 2.020 | 41 | 310 | W+D |
| `figures/lectures/ch12/fig_003.jpg` | XL | 1000×495 | 2.020 | 41 | 310 | W+D |
| `figures/lectures/ch02/fig_034.jpg` | L | 705×350 | 2.014 | 41 | 218 | W+D |

## Limitations

- Dimensions only: no visual inspection of label legibility, whitespace inside crops, or JPEG quality. A figure can pass every threshold here and still be unreadable in a pair (small internal labels), and a tiny simple photo can be fine. The flags are exclusion guards, not a complete pairing algorithm — partner height-matching and caption length still matter.
- 150 dpi floor and the worst-30 weights are stated heuristics; changing the floor to 200 dpi would expand the tiny set from 50 to 143 figures, which is why 150 dpi is used as the hard flag and 150–200 dpi treated as acceptable-but-soft.
- Tier assignments were taken as given; this audit does not re-judge whether a figure deserves XL/L/M/S. Several S figures have ≥300 dpi pixels and several XL figures <120 dpi at column width, which may indicate tier/pixel mismatches worth a separate content review.

