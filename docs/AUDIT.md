> ⚠️ **سند تاریخی — وضعیت فعلی نیست.** این فایل مربوط به ساختار/نسخه‌های قبلی پروژه است و اعداد و مسیرهای آن (از جمله فصل‌های ۲۰ تا ۲۴ و اسکریپت‌های `python/…`) با نسخهٔ فعلی ۱۹ فصلی همخوان نیست. برای وضعیت معتبر فعلی فقط به `docs/V10_QA_REPORT_FA.md` و `README.md` مراجعه کنید. (برچسب تاریخی: ۲۰۲۶-۱۲-۲۹، طبق ممیزی §۱۰)

# Bacteriology — Drive download & audit (2026-12-28)

Method: recursive Drive inventory via `hatch_gws_cli drive files list`; downloads via `files get alt=media`.
Site audited by **text parsing only** (JSON extracted from JS data files with a JSON decoder; no site JS executed, no git commands run in the downloaded tree).

## 1. Which Bacteriology folder is the site?

| Folder | ID | Contents (recursive) | Verdict |
|---|---|---|---|
| Bacteriology (new) | `16ujjSr7PBEoBhp3PtYb7C31aJKqsvO43` | 2,443 entries, 2,171 files, 317,783,983 B total; file dates 2026-12-19 → 2026-12-28T09:36Z (`EDITORIAL_HANDOFF_STATUS.md`) | **Chosen — the complete site** |
| Bacteriology (older) | `1gHcQw6DEL1nUHM2fUbkxYchC06UNErax` | **0 entries** (folder exists, modified 2026-12-28T09:39Z, but empty) | Empty shell, nothing to download |
| باکتری تئوری | `1rXyJvpbOSJS1S0iQYp-5WqRYK0SWt7BJ` | 52 entries, 48 files, 1,610,439,501 B (22 pptx ≈1.47 GB, 16 pdf, 8 md, 2 txt) | Sources |

New folder top level: `.git` 1,833 entries (1,620 files, 199,372,740 B — skipped), `figures` 289, `exports` 107 entries/84 files/75,656 KB (listed in §9, PDFs not downloaded), `python` 91 entries/88 files/12,921,409 B (build scripts + extracted sources + pycache — **not downloaded**, see §8), `content` 63, `js` 28, `assets` 8, `css` 3, `scripts` 3, `src` 3, plus root html/md/manifest.

## 2. What was downloaded

- `site/` — **379 files, 27,896,506 B (26.6 MiB)**: `index.html`, `articles.html`, `mindmap.html`, `manifest.json`, root md files, `css/` (2), `js/` (26 incl. `js/modules/mod01–19.js`, `catalog.js`, `app.js`, `flashcards.js`, `mindmap.js`, `mindmap-data.js`, `articles-data.js`, `portal-mathjax.js`), `content/` (19 chapter md, 19 quiz json, 19 EN translation json, 2 youtube json), `figures/lectures/ch01–19/` (267 jpg + `_hq_figures_catalog.json`), `assets/` (4 Vazirmatn woff + 2 QR svg), `scripts/`, `src/`.
  - Skipped: `.git/` (all), `exports/` (all 84 files, §9), `python/` (88 files, §8).
  - Caveat: the Drive CLI returns `.json` files re-serialized on stdout (byte sizes differ from Drive) and injects a `retrieved_at` key into JSON objects; that key was stripped from 23 files. All 42 JSON files parse cleanly. Non-JSON files match Drive sizes exactly.
- `sources/` — **26 files, 45,740,942 B (43.6 MiB)**: `ویس اسلاید.txt` (652,898 B), `all_slides_notes.txt` (161,582 B), 8× `متن جلسه اول..هشتم.md`, `مقاله/` 2 PDFs, `جزوه/دوره 57/` 12 session PDFs, plus the 2 PDFs sitting in `اسلاید/` (`teicoic roles.pdf`, `L2 - Normal flora.pdf`) as a bonus. The 22 slide pptx were **not** downloaded (listed in §10).

## 3. Site inventory — counts per chapter (built JS, `js/modules/modNN.js`)

Totals: **19 chapters, 124 sections, 993 subheads, 267 figures, 211 tables, 571 quiz questions (built) vs 493 (content JSON), 38 summary groups / 187 summary points, 97 YouTube videos, 3 articles.**

| ch | title (FA, short) | sec | figs | quiz JS | quiz JSON | summ pts | vid | lang-fa | lang-en | tables |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | مقدمه، تاریخچه و تاکسونومی | 5 | 7 | 24 | **1** | 10 | 5 | 95 | 203 | 11 |
| 2 | ساختار سلول، رنگ‌آمیزی، مورفولوژی | 7 | 20 | 33 | 24 | 10 | 5 | 115 | 237 | 12 |
| 3 | رشد، نیازهای تغذیه‌ای/اتمسفری، بیوفیلم | 6 | 12 | 32 | 32 | 13 | 5 | 76 | 167 | 16 |
| 4 | استریل‌سازی و بیوسیدها | 6 | 14 | 29 | 29 | 10 | 5 | 63 | 153 | 8 |
| 5 | بیماری‌زایی و تشخیص آزمایشگاهی | 6 | 31 | 28 | 12 | 10 | 4 | 73 | 167 | 14 |
| 6 | ژنتیک باکتری‌ها | 5 | 11 | 25 | 12 | 11 | 5 | 44 | 64 | 12 |
| 7 | آنتی‌بیوتیک‌ها و مقاومت | 5 | 23 | 53 | 53 | 11 | 5 | 125 | 224 | 10 |
| 8 | فلور نرمال و میکروبیوم | 5 | 12 | 44 | 44 | 10 | 5 | 67 | 118 | 17 |
| 9 | انتروباکتریاسه ۱ — E. coli | 5 | 12 | 35 | 28 | 10 | 4 | 109 | 198 | 12 |
| 10 | انتروباکتریاسه ۲ | 6 | 7 | 28 | 28 | 10 | 7 | 117 | 217 | 12 |
| 11 | استافیلوکوک‌ها | 6 | 13 | 33 | 33 | 11 | 5 | 106 | 202 | 13 |
| 12 | استرپتوکوک و انتروکوک | 7 | 24 | 31 | 31 | 12 | 6 | 88 | 267 | 8 |
| 13 | نایسریا و موراکسلا | 4 | 11 | 26 | 23 | 10 | 5 | 83 | 195 | 2 |
| 14 | باسیل‌های گرم مثبت | 5 | 19 | 25 | 20 | 9 | 5 | 121 | 324 | 7 |
| 15 | ویبریو، کمپیلوباکتر، هلیکوباکتر | 6 | 11 | 27 | 27 | 13 | 5 | 102 | 238 | 10 |
| 16 | گرم منفی غیرتخمیری | 5 | 8 | 26 | 24 | 10 | 5 | 54 | 126 | 6 |
| 17 | گرم منفی سخت‌رشد | 3 | 7 | 24 | 24 | **4** | 5 | 81 | 194 | 6 |
| 18 | مایکوباکتریوم‌ها | **21** | 20 | 27 | 27 | **3** | 6 | 66 | 89 | 26 |
| 19 | کلامیدیاسه | 11 | 5 | 21 | 21 | 10 | 5 | 92 | 187 | 9 |
| **Σ** | | **124** | **267** | **571** | **493** | **187** | **97** | **1,677** | **3,570** | **211** |

(lang-fa/lang-en = occurrences of those classes in section HTML; EN count is inflated because EN tables duplicate per-cell and EN prose is appended as separate blocks. No `lang-en` block contains Persian prose — checked. But see defects D4/D5 for titles/mindmap.)

## 4. Top defects (ranked)

**D1. Built site is stale vs edited content (the big one).** `content/chapters/ch{01,02,05,06,09,13,14,16}.md` + their quiz JSON were edited 2026-12-28 09:22–09:31Z, but `js/modules/mod*.js` + `catalog.js` date from 2026-12-27. So the live site still shows pre-edit text (e.g. ch01 JS says microbes are ۳٫۵ میلیارد سال old, edited md says ۲۵۰ میلیون سال as taught) and pre-edit quizzes: **571 questions built vs 493 in content** (ch01: 24 vs 1; ch05: 28 vs 12; ch06: 25 vs 12; ch02: 33 vs 24; ch09: 35 vs 28; ch14: 25 vs 20; ch13: 26 vs 23; ch16: 26 vs 24). Catalog `quizCount`, homepage/flashcard "۵۷۱ سؤال" strings, and `EDITORIAL_HANDOFF_STATUS.md` all agree the rebuild (`build_bacteriology_modules.py`, in the not-downloaded `python/`) + PDF regeneration are still pending. 11 chapters (03,04,07,08,10,11,12,15,17,18,19) are also flagged unedited in the handoff note.

**D2. `exports/chapters/ch04.pdf` is almost certainly the wrong file.** Its size (1,354,346 B) is byte-identical to `exports/articles/teichoic_acids_roles.pdf` and to source `اسلاید/teicoic roles.pdf`. Every other chapter PDF differs. (Exports not downloaded, so this is size evidence, not content proof.)

**D3. Mindmap English is fake.** In `js/mindmap-data.js`, 455 of 456 item `en` fields contain Persian (they are copies of `fa`); branch titles/subtitles are hard-truncated mid-word (~55 chars, e.g. «…عوامل عو», "…and Infecti"). Branch count matches section count for ch01–17, but ch18 has 8 branches/9 items vs 21 sections and ch19 8 vs 11. Mindmap data also predates the 2026-12-28 edits. Exports under `exports/mindmaps/` exist only for mod01–19 (mod01 also `_en`) and date from 2026-12-21/22.

**D4. Persian leaking into EN fields.** ch01 section 5 `titleEn` and `shortDescEn` end with «اصول نام‌گذاری علمی و ریخت‌شناسی پایه»; ch05 section 1 `titleEn` is fully Persian («مفاهیم بنیادین پاتوژنز…»). 1 quiz `stemEn` contains Persian; 23 questions have missing/short `rationaleEn`.

**D5. No figure numbering in prose.** Zero «(شکل N)» references in any chapter's built HTML (and only stray «شکل» mentions in md: ch03/ch04/ch07 have 2 each). Figures render as end-of-section galleries with tag+caption, contrary to the "267 inline-referenced figures" claim in `index.html`/README. Captions: all 267 have FA tag+caption; 42 captionFa are duplicates (mostly «نمای ۲» pairs sharing one caption), 30 `tagEn` contain «…» truncation, 10 `captionEn` are just a short label (e.g. "Fermentation", "Gram positive" for a β-lactam-resistance figure in ch07). Figure files themselves are perfect: 267 referenced = 267 on disk, 0 missing, 0 unreferenced, 0 duplicates.

**D6. Question labeling.** All 571 built / 493 content questions have `source:"olumpaye"` (misspelled internally) and render as «سؤالات جامع»; every stemFa carries an exam attribution (دندانپزشکی/پزشکی + date/قطب). There are **no faculty («سؤالات استاد») and no authored («تألیفی») questions at all**. Worse, `js/app.js:378` maps `authored` → «سؤالات جامع» too, so any future authored question would be mislabeled. Flashcards (`js/flashcards.js`, SM-2, present and wired to module quiz+summary) inherit the stale 571 and hard-code "571" in UI strings.

**D7. No font-size control; small mobile default.** No font-scale control anywhere in `index.html`/`app.js`/`style.css`. Base `html{font-size:15.5px}`, dropping to **13.5px at ≤480px** — the opposite of a readable mobile default. Tables have `min-width:560px` inside horizontal-scroll wraps.

**D8. Print is PDF-link based, not per-part print.** Per-chapter print exists as `exports/chapters/chNN.pdf` links on module cards + header (`chapterPdfLink`); `@media print` in `style.css` is minimal (hides chrome/snow only, no page-break/typography rules). Homepage claims handout is 207 pp/21.9 MB; handoff note says regenerated handout is 345 pp/21.7 MB and predates text edits — claims are inconsistent. Also 2 QR codes (site + Telegram), not 3.

**D9. Template leftovers (internal, mostly invisible).** `window.GI_MODULES` (66 occurrences; every mod file + app + flashcards), `window.VIRO_MINDMAPS` aliased to `BACT_MINDMAPS`, `viro_portal_v1_` storage prefix, `viro_public_` mindmap prefix, CSS comments "VIROLOGY PORTAL — MINIMAL FOREST-GREEN" and "MODERN TURQUOISE CHRISTMAS WEB APP" / `initChristmasEffects`. Snow itself is the intended teal-snow theme (README), theme-color `#0b7a75` consistent across index/articles/manifest (mindmap.html has **no** theme-color). `content/youtube_videos.json` + `_raw` still contain chapters 20–24 (26 extra videos from the old 24-chapter structure); built site uses 97 videos, all unique IDs, but every `titleFa` is generic «… — ویدیو N». `python/extracted_sources/` likewise has ch21–24 leftovers.

**D10. Structural anomalies.** ch18: 21 tiny sections, 0 subheads, summary only 3 points, no «خلاصهٔ شب‌امتحانی» heading in md (also ch17, ch19 md lack it; JS summaries exist but ch17=4 pts, ch18=3 pts vs ~10 elsewhere). ch19: 11 sections but only 5 figures. ch10: 6 sections/7 figures. ch13: only 2 tables.

**D11. LaTeX/bidi debt (per handoff + spot counts).** Content is full of `$...$` MathJax (8,490 `$…$` spans across text files; 5,989 raw `\text/\times/\circ…` commands) — fine for the web build, but the handoff records 224 raw-LaTeX leaks in the current PDF and RTL parenthesis breakage. Bidi CSS itself is solid: `.lang-fa/.lang-en` isolate, `bdi[dir=ltr]`, `.ltr-inline`, `.mt-formula`, table direction per language, mobile overflow guards (`overflow-wrap:anywhere`, formula scroll). Gallery/lightbox arrows exist in app.js (not render-tested here).

**D12. Spelling/typography scan.** نیمکره: 0. Arabic ي/ك: only in `figures/lectures/_hq_figures_catalog.json` (147/62) + PROGRESS.md — clean in student-facing text. «به صورت» 58×, «روشهای» 8×, «باکتریها» 11× (ZWNJ misses, mostly figure tags/catalog). Duplicated words in chapter md: 11 (e.g. «مانند مانند» ch02, «بر بر» ch06, «از از» ch12, «حسی حسی» ch18). English typos: `teicoic` (for teichoic) in articles-data + source filename; slide filename `forminf`. Transcript heading misspells the instructor as «دکتر امید پجند» once. Instructor/author/department strings are otherwise consistent: دکتر امید پژند (Dr. Omid Pajand), نویسنده شایان زحمت‌کش, دانشگاه علوم پزشکی سمنان • دانشکده پزشکی • گروه میکروب‌شناسی, Telegram `@semums_med59jozve` — present in index/README/manifest; articles.html/mindmap.html carry thinner credits.

**Articles:** 3 articles with full FA+EN HTML (teichoic acids, intracellular/extracellular lifestyle, ICU microbiota), matching the 3 source PDFs; PDF links point to `exports/articles/*.pdf` (exist in Drive, not downloaded). Broken references: none within the downloaded tree; all `exports/…` links resolve in the Drive inventory (§9) but are absent locally by design.

## 5. Coverage ledger (sources → site)

Session texts (8) map cleanly: جلسه۱→ch01, ۲→ch02, ۳→ch03, ۴ (پاتوژنز/تشخیص)→ch05, ۵ (آنتی‌بیوتیک)→ch07, ۶ (فلور نرمال)→ch08, ۷→ch09, ۸→ch10. **No session text exists for ch04 (بیوسیدها), ch06 (ژنتیک), ch11–ch19** — those rest on slides/transcript/جزوه.
Transcript `ویس اسلاید.txt` (382,821 chars) has explicit headed blocks for: آنتی‌بیوتیک‌ها (FA+EN), استریل‌سازی/بیوسیدها, تاکسونومی, انتروباکتریاسه, ساختار سلول/رنگ‌آمیزی, ژنتیک, باسیل‌های گرم‌مثبت بدون اسپور, اسپوردار, رشد/اتمسفر, Brucella, تاریخچه — i.e. ch01,02,03,04,06,07,09/10,14,17 partially; no headed transcript for ch05,08,11,12,13,15,16,18,19.
`all_slides_notes.txt`: speaker notes for all 22 pptx (307 slide notes) — matches the 22 decks in `اسلاید/`, including `pracSTOOL.pptx` (stool practical; site covers مدفوع 124× inside chapters but has **no practical/stool module**) and `Haemophilus Species1.pptx` (→ch17).
جزوه دوره 57 (12 PDFs) covers sessions 1–16 → ch01–ch18 roughly; **no جزوه for ch19 (کلامیدیا)** and none explicitly for ch04/ch06/ch08 (antibiotics جزوه = ch07; pathogenesis = ch05).
In sources but absent/weak in site: pracSTOOL practical module; Amphotericin B slide note (antifungal, in antibiotics deck notes; site mentions آمفوتر 2×, no EN) — arguably out of scope. In site but not in session sources: ch11–13,15,16,18,19 systematic chapters (slide/جزوه-based), 3 journal articles, YouTube videos, basic-science question bank. Deliberately excluded per README (مایکوپلاسما، اسپیروکت، ریکتزیا، بی‌هوازی غیراسپوردار as standalone topics) — mentions remain inside other chapters (مایکوپلاسما 13×, اسپیروکت 9×).

## 6. Feature checklist

- Flashcards: present (`js/flashcards.js`, SM-2 + localStorage, quiz + summary cards) but stale 571 count.
- YouTube: 97 videos across 19 chapters (4–7/ch), unique IDs, generic FA titles.
- Summaries: every chapter has 2 summary groups in JS; ch17/ch18 points are thin (4/3).
- Mindmap: present (19 maps) but EN = Persian copy, truncated titles, ch18/ch19 branch mismatch (D3).
- Font-size control: **absent** (D7). Print per chapter: PDF links only (D8).
- Bidi CSS: good isolation rules incl. mobile; tables scroll horizontally.
- FA/EN: prose blocks clean (no Persian in lang-en), titles/mindmap/23 rationales leak (D4).

## 7. Sizes

Site downloaded 379 files / 27,896,506 B; sources 26 files / 45,740,942 B. Full new-folder size 317,783,983 B of which `.git` 199,372,740 B and `exports` ~77.5 MB.

## 8. Not downloaded from site folder

`python/` (88 files, 12,921,409 B): build scripts (`build_bacteriology_modules.py`, `generate_complete_pdf.py`, `generate_mindmaps.py`, validators), `extracted_sources/ch01–19,21–24_*.txt`, `course_sources_by_chapter.json` (4.6 MB), `_slide_images_inventory.json`, MCQ extraction JSONs, `__pycache__` (12 pyc). Needed for the D1 rebuild — fetch on demand.

## 9. `exports/` in Drive (84 files, not downloaded)

Handout + articles PDFs + 19 chapter PDFs (2026-12-28) + 3 article PDFs + mindmap docx/pdf/png per module (2026-12-21/22). Full list appended below.

## 10. باکتری تئوری full inventory (48 files)

Appended below. 22 pptx not downloaded; everything else is in `sources/`.

---
### exports/ listing
- `exports/articles/silva_2012_intracellular_extracellular_lifestyle.pdf` — 881,057 B — 2026-12-20T12:23:52.366Z
- `exports/articles/szychowiak_2022_icu_microbiota.pdf` — 2,303,073 B — 2026-12-20T12:06:53.442Z
- `exports/articles/teichoic_acids_roles.pdf` — 1,354,346 B — 2026-12-20T12:24:49.371Z
- `exports/bacteriology_articles_fa.pdf` — 623,952 B — 2026-12-27T10:11:18.126Z
- `exports/bacteriology_handout_fa.pdf` — 22,269,685 B — 2026-12-28T09:01:58.382Z
- `exports/chapters/ch01.pdf` — 1,192,837 B — 2026-12-28T09:02:00.997Z
- `exports/chapters/ch02.pdf` — 1,867,104 B — 2026-12-28T09:02:04.056Z
- `exports/chapters/ch03.pdf` — 1,364,815 B — 2026-12-28T09:02:05.872Z
- `exports/chapters/ch04.pdf` — 1,354,346 B — 2026-12-28T09:02:07.827Z
- `exports/chapters/ch05.pdf` — 2,461,360 B — 2026-12-28T09:02:10.508Z
- `exports/chapters/ch06.pdf` — 1,213,466 B — 2026-12-28T09:02:12.104Z
- `exports/chapters/ch07.pdf` — 2,170,611 B — 2026-12-28T09:02:14.999Z
- `exports/chapters/ch08.pdf` — 1,535,742 B — 2026-12-28T09:02:17.446Z
- `exports/chapters/ch09.pdf` — 1,616,946 B — 2026-12-28T09:02:20.571Z
- `exports/chapters/ch10.pdf` — 1,056,520 B — 2026-12-28T09:02:23.449Z
- `exports/chapters/ch11.pdf` — 1,850,079 B — 2026-12-28T09:02:26.100Z
- `exports/chapters/ch12.pdf` — 2,170,717 B — 2026-12-28T09:02:29.440Z
- `exports/chapters/ch13.pdf` — 1,657,749 B — 2026-12-28T09:02:31.687Z
- `exports/chapters/ch14.pdf` — 2,397,350 B — 2026-12-28T09:02:34.880Z
- `exports/chapters/ch15.pdf` — 1,650,945 B — 2026-12-28T09:02:37.402Z
- `exports/chapters/ch16.pdf` — 964,357 B — 2026-12-28T09:02:39.131Z
- `exports/chapters/ch17.pdf` — 1,274,709 B — 2026-12-28T09:02:41.179Z
- `exports/chapters/ch18.pdf` — 1,885,902 B — 2026-12-28T09:02:43.093Z
- `exports/chapters/ch19.pdf` — 841,056 B — 2026-12-28T09:02:44.709Z
- `exports/mindmaps/mod01/mod01_mindmap.docx` — 335,442 B — 2026-12-21T23:17:12.914Z
- `exports/mindmaps/mod01/mod01_mindmap.pdf` — 133,946 B — 2026-12-21T23:17:12.865Z
- `exports/mindmaps/mod01/mod01_mindmap.png` — 312,333 B — 2026-12-21T23:17:12.752Z
- `exports/mindmaps/mod01/mod01_mindmap_en.docx` — 506,825 B — 2026-12-22T19:25:35.904Z
- `exports/mindmaps/mod01/mod01_mindmap_en.pdf` — 155,742 B — 2026-12-22T19:25:35.853Z
- `exports/mindmaps/mod01/mod01_mindmap_en.png` — 482,164 B — 2026-12-22T19:25:35.750Z
- `exports/mindmaps/mod02/mod02_mindmap.docx` — 515,089 B — 2026-12-21T23:17:13.601Z
- `exports/mindmaps/mod02/mod02_mindmap.pdf` — 206,450 B — 2026-12-21T23:17:13.499Z
- `exports/mindmaps/mod02/mod02_mindmap.png` — 492,377 B — 2026-12-21T23:17:13.332Z
- `exports/mindmaps/mod03/mod03_mindmap.docx` — 439,323 B — 2026-12-21T23:17:14.262Z
- `exports/mindmaps/mod03/mod03_mindmap.pdf` — 171,110 B — 2026-12-21T23:17:14.175Z
- `exports/mindmaps/mod03/mod03_mindmap.png` — 415,058 B — 2026-12-21T23:17:14.015Z
- `exports/mindmaps/mod04/mod04_mindmap.docx` — 359,571 B — 2026-12-21T23:17:14.823Z
- `exports/mindmaps/mod04/mod04_mindmap.pdf` — 146,652 B — 2026-12-21T23:17:14.738Z
- `exports/mindmaps/mod04/mod04_mindmap.png` — 336,333 B — 2026-12-21T23:17:14.617Z
- `exports/mindmaps/mod05/mod05_mindmap.docx` — 519,599 B — 2026-12-21T23:17:15.395Z
- `exports/mindmaps/mod05/mod05_mindmap.pdf` — 198,644 B — 2026-12-21T23:17:15.314Z
- `exports/mindmaps/mod05/mod05_mindmap.png` — 496,949 B — 2026-12-21T23:17:15.160Z
- `exports/mindmaps/mod06/mod06_mindmap.docx` — 349,850 B — 2026-12-21T23:17:15.945Z
- `exports/mindmaps/mod06/mod06_mindmap.pdf` — 145,527 B — 2026-12-21T23:17:15.881Z
- `exports/mindmaps/mod06/mod06_mindmap.png` — 326,015 B — 2026-12-21T23:17:15.761Z
- `exports/mindmaps/mod07/mod07_mindmap.docx` — 361,452 B — 2026-12-21T23:17:16.465Z
- `exports/mindmaps/mod07/mod07_mindmap.pdf` — 143,306 B — 2026-12-21T23:17:16.398Z
- `exports/mindmaps/mod07/mod07_mindmap.png` — 338,435 B — 2026-12-21T23:17:16.289Z
- `exports/mindmaps/mod08/mod08_mindmap.docx` — 518,346 B — 2026-12-21T23:17:17.064Z
- `exports/mindmaps/mod08/mod08_mindmap.pdf` — 195,883 B — 2026-12-21T23:17:17.004Z
- `exports/mindmaps/mod08/mod08_mindmap.png` — 494,452 B — 2026-12-21T23:17:16.854Z
- `exports/mindmaps/mod09/mod09_mindmap.docx` — 381,585 B — 2026-12-21T23:17:17.601Z
- `exports/mindmaps/mod09/mod09_mindmap.pdf` — 149,480 B — 2026-12-21T23:17:17.540Z
- `exports/mindmaps/mod09/mod09_mindmap.png` — 358,323 B — 2026-12-21T23:17:17.417Z
- `exports/mindmaps/mod10/mod10_mindmap.docx` — 370,226 B — 2026-12-21T23:17:18.160Z
- `exports/mindmaps/mod10/mod10_mindmap.pdf` — 149,873 B — 2026-12-21T23:17:18.082Z
- `exports/mindmaps/mod10/mod10_mindmap.png` — 347,345 B — 2026-12-21T23:17:17.957Z
- `exports/mindmaps/mod11/mod11_mindmap.docx` — 421,415 B — 2026-12-21T23:17:18.706Z
- `exports/mindmaps/mod11/mod11_mindmap.pdf` — 164,424 B — 2026-12-21T23:17:18.642Z
- `exports/mindmaps/mod11/mod11_mindmap.png` — 398,506 B — 2026-12-21T23:17:18.518Z
- `exports/mindmaps/mod12/mod12_mindmap.docx` — 488,260 B — 2026-12-21T23:17:19.321Z
- `exports/mindmaps/mod12/mod12_mindmap.pdf` — 210,529 B — 2026-12-21T23:17:19.287Z
- `exports/mindmaps/mod12/mod12_mindmap.png` — 465,256 B — 2026-12-21T23:17:19.115Z
- `exports/mindmaps/mod13/mod13_mindmap.docx` — 440,523 B — 2026-12-21T23:17:19.979Z
- `exports/mindmaps/mod13/mod13_mindmap.pdf` — 213,887 B — 2026-12-21T23:17:19.900Z
- `exports/mindmaps/mod13/mod13_mindmap.png` — 416,394 B — 2026-12-21T23:17:19.730Z
- `exports/mindmaps/mod14/mod14_mindmap.docx` — 382,709 B — 2026-12-21T23:17:20.497Z
- `exports/mindmaps/mod14/mod14_mindmap.pdf` — 156,632 B — 2026-12-21T23:17:20.441Z
- `exports/mindmaps/mod14/mod14_mindmap.png` — 359,057 B — 2026-12-21T23:17:20.305Z
- `exports/mindmaps/mod15/mod15_mindmap.docx` — 399,903 B — 2026-12-21T23:17:21.082Z
- `exports/mindmaps/mod15/mod15_mindmap.pdf` — 160,381 B — 2026-12-21T23:17:21.002Z
- `exports/mindmaps/mod15/mod15_mindmap.png` — 376,436 B — 2026-12-21T23:17:20.877Z
- `exports/mindmaps/mod16/mod16_mindmap.docx` — 375,972 B — 2026-12-21T23:17:21.641Z
- `exports/mindmaps/mod16/mod16_mindmap.pdf` — 150,585 B — 2026-12-21T23:17:21.562Z
- `exports/mindmaps/mod16/mod16_mindmap.png` — 352,097 B — 2026-12-21T23:17:21.440Z
- `exports/mindmaps/mod17/mod17_mindmap.docx` — 410,828 B — 2026-12-21T23:17:22.253Z
- `exports/mindmaps/mod17/mod17_mindmap.pdf` — 171,123 B — 2026-12-21T23:17:22.174Z
- `exports/mindmaps/mod17/mod17_mindmap.png` — 387,733 B — 2026-12-21T23:17:22.048Z
- `exports/mindmaps/mod18/mod18_mindmap.docx` — 409,907 B — 2026-12-21T23:17:22.786Z
- `exports/mindmaps/mod18/mod18_mindmap.pdf` — 166,342 B — 2026-12-21T23:17:22.733Z
- `exports/mindmaps/mod18/mod18_mindmap.png` — 386,155 B — 2026-12-21T23:17:22.603Z
- `exports/mindmaps/mod19/mod19_mindmap.docx` — 339,178 B — 2026-12-21T23:17:23.347Z
- `exports/mindmaps/mod19/mod19_mindmap.pdf` — 140,492 B — 2026-12-21T23:17:23.275Z
- `exports/mindmaps/mod19/mod19_mindmap.png` — 315,144 B — 2026-12-21T23:17:23.159Z
### باکتری تئوری listing
- `all_slides_notes.txt` — 161,582 B — 2026-12-20T18:41:16.110Z
- `اسلاید/Antibiotics and mechanisms of resistance_play.pptx` — 127,232,716 B — 2026-12-20T12:06:33.262Z
- `اسلاید/Chlamydiaceae.pptx` — 1,592,969 B — 2026-12-20T12:34:03.316Z
- `اسلاید/Classification_play-farsi (3).pptx` — 58,620,955 B — 2026-12-10T19:49:14.753Z
- `اسلاید/Enterobacteriaceae.pptx` — 150,384,284 B — 2026-12-20T12:32:36.334Z
- `اسلاید/Eukaryotic vs prokaryotic cells_play-farsi.pptx` — 158,544,883 B — 2026-12-20T12:06:10.612Z
- `اسلاید/Genetics of bacteria_play_farsi.pptx` — 92,113,384 B — 2026-12-20T12:25:14.915Z
- `اسلاید/Gram positive bacilli-nonspore_voice_farsi.pptx` — 147,327,992 B — 2026-12-17T17:54:39.195Z
- `اسلاید/Gram positive bacilli-spore forminf_farsi.pptx` — 91,612,009 B — 2026-11-11T13:25:20.113Z
- `اسلاید/Growth of bacteria_play_farsi.pptx` — 115,321,572 B — 2026-12-20T12:05:51.186Z
- `اسلاید/Haemophilus Species1.pptx` — 16,079,273 B — 2026-12-20T12:33:18.846Z
- `اسلاید/History of Microbiology_play_farsi.pptx` — 71,117,226 B — 2026-12-20T12:25:16.715Z
- `اسلاید/L2 - Normal flora.pdf` — 1,294,859 B — 2026-12-20T12:06:49.103Z
- `اسلاید/Mechanisms of bacterial pathogenesis 2_voice farsi.pptx` — 64,374,868 B — 2026-12-20T12:29:55.622Z
- `اسلاید/Methods for study of the bacteria_play_farsi.pptx` — 80,583,190 B — 2026-12-20T12:06:45.587Z
- `اسلاید/Neisseria_play_f.pptx` — 104,298,263 B — 2026-12-20T11:50:11.323Z
- `اسلاید/Pseudomonaceae.pptx` — 2,400,691 B — 2026-12-20T12:33:53.993Z
- `اسلاید/Staphylococci_ new version.pptx` — 6,974,369 B — 2026-11-11T13:15:01.906Z
- `اسلاید/Streptococcaceae_voice_farsi.pptx` — 60,482,971 B — 2026-12-20T12:31:23.006Z
- `اسلاید/Vibrios.pptx` — 8,392,990 B — 2026-12-20T12:32:49.270Z
- `اسلاید/antibiotics_play.pptx` — 79,605,832 B — 2026-12-20T12:25:06.609Z
- `اسلاید/biocides_play_farsi.pptx` — 106,541,907 B — 2026-12-20T12:24:39.387Z
- `اسلاید/normal flora.pptx` — 18,689,941 B — 2026-11-10T06:45:16.093Z
- `اسلاید/pracSTOOL.pptx` — 2,406,274 B — 2026-12-20T12:35:04.169Z
- `اسلاید/teicoic roles.pdf` — 1,354,346 B — 2026-12-20T12:24:49.371Z
- `جزوه/دوره 57/جلسه 10 - انتروباکتریاسه.pdf` — 3,793,147 B — 2026-10-31T14:04:42.009Z
- `جزوه/دوره 57/جلسه 15- باسیل های گرم مثبت.pdf` — 2,287,712 B — 2026-10-31T14:05:09.654Z
- `جزوه/دوره 57/جلسه 16 - مایکوباکتریوم ها.pdf` — 3,596,915 B — 2026-10-31T14:05:09.717Z
- `جزوه/دوره 57/جلسه 3 و 4 -  آنتی بیوتیک.pdf` — 3,079,883 B — 2026-10-31T14:05:08.573Z
- `جزوه/دوره 57/جلسه 6 - استافیلوکوک.pdf` — 2,574,279 B — 2026-10-31T14:03:34.645Z
- `جزوه/دوره 57/جلسه 7 و 8 - استرپتوکوک ها.pdf` — 3,617,828 B — 2026-10-31T14:02:49.369Z
- `جزوه/دوره 57/جلسه 9 - باسیل های گرم مثبت.pdf` — 3,229,152 B — 2026-10-31T14:04:42.396Z
- `جزوه/دوره 57/جلسه یک و دو - مقدمات باکتری شناسی.pdf` — 4,307,961 B — 2026-10-31T14:05:09.952Z
- `جزوه/دوره 57/جلسه_11_ویبریو،_کمپیلوباکتر_ها_و_هلیوباکتر_ها.pdf` — 2,890,308 B — 2026-10-31T14:04:42.251Z
- `جزوه/دوره 57/جلسه_12_کوکسی_های_گرم_مثبتنایسریاسه.pdf` — 2,691,909 B — 2026-10-31T14:04:43.984Z
- `جزوه/دوره 57/جلسه_13_و_14_باسیل_های_گرم_منفی_سخت_رشد.pdf` — 4,204,870 B — 2026-10-31T14:04:44.584Z
- `جزوه/دوره 57/جلسه_5_باکتری_مکانیسم_بیماری_زایی_باکتری_ها.pdf` — 2,701,129 B — 2026-10-31T14:04:22.069Z
- `متن جلسه اول.md` — 14,290 B — 2026-12-20T14:47:56.770Z
- `متن جلسه دوم.md` — 20,237 B — 2026-12-20T16:24:21.277Z
- `متن جلسه سوم.md` — 14,228 B — 2026-12-20T16:33:35.206Z
- `متن جلسه ششم.md` — 12,312 B — 2026-12-20T17:02:52.115Z
- `متن جلسه هشتم.md` — 11,657 B — 2026-12-20T17:10:00.787Z
- `متن جلسه هفتم.md` — 11,877 B — 2026-12-20T17:06:16.886Z
- `متن جلسه پنجم.md` — 15,548 B — 2026-12-20T16:58:13.506Z
- `متن جلسه چهارم.md` — 17,885 B — 2026-12-20T16:45:53.930Z
- `مقاله/intera&extra bacteria lifestyle.pdf` — 881,057 B — 2026-12-20T12:23:52.366Z
- `مقاله/s13613-021-00976-5.pdf` — 2,303,073 B — 2026-12-20T12:06:53.442Z
- `ویس اسلاید.txt` — 652,898 B — 2026-12-21T09:55:22.661Z