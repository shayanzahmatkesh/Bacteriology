> ⚠️ **سند تاریخی — وضعیت فعلی نیست.** این فایل مربوط به ساختار/نسخه‌های قبلی پروژه است و اعداد و مسیرهای آن (از جمله فصل‌های ۲۰ تا ۲۴ و اسکریپت‌های `python/…`) با نسخهٔ فعلی ۱۹ فصلی همخوان نیست. برای وضعیت معتبر فعلی فقط به `docs/V10_QA_REPORT_FA.md` و `README.md` مراجعه کنید. (برچسب تاریخی: ۲۰۲۶-۱۲-۲۹، طبق ممیزی §۱۰)

# Bacteriology — Edit, Rebuild, PDF & QA Report (2026-12-28)

## Counts (checked in built modules)
- 19 chapters, 123 sections, 247 figures (all referenced in prose as (شکل N)/(Figure N), numbered per chapter, site = PDF)
- 502 questions: 496 basic-science (exam attribution in stem) + 6 authored (تألیفی, ch01); app.js authored mislabel fixed
- 366 summary points; ch17/ch18 summaries expanded (+8 each), ch13/14/16/19 also expanded
- 97 YouTube videos (ch20–24 leftovers removed; meaningful titles); 3 articles
- Mindmap rebuilt from final sections: 123 branches, real EN (0 Persian in EN items), no truncation

## Defects fixed
- Stale build: modules/catalog/mindmap regenerated from edited content (8 edited + 11 remaining chapters editorial pass: spelling/ZWNJ, duplicated words, teichoic, FA bodies written for ch03-s5 & ch07-s2 which had none)
- ch01: restored m1-op-1/5/6 (prion, 16S rRNA, PCR — match taught material) + 6 authored questions; ch01 now 10 questions
- Figures: contact sheets viewed for all 19 chapters; 20 decorative/text-screenshot/misplaced removed, 3 moved to exact section, 36 duplicate captions disambiguated, 28 short captionEn expanded, truncated tagEn fixed
- EN leaks in titles/stems fixed; 156 short rationaleEn expanded
- Font-size control (homepage/header, persisted), mobile lesson text 17px+, per-section print buttons + print CSS, bidi parenthesis lock (bdi nowrap)
- Template leftovers purged: GI_MODULES→BACT_MODULES, VIRO_*→BACT_*; storage keys migrated viro_→bact_ with progress-preserving migration
- exports/chapters/ch04.pdf regenerated (wrong-file issue gone)

## PDFs (Vazirmatn, body 10pt, studio teal identity, chapter covers, header/footer, Persian page numbers)
- Complete guide (FA+EN+summary+questions+articles): 972 pp
- Handout FA: 422 pp; Questions: 207 pp; Articles: 24 pp; 19 chapter PDFs
- Clickable TOC with exact page numbers, clickable figure references, 2 QR codes decode-verified
  (https://shayanzahmatkesh.github.io/Bacteriology/ and https://t.me/semums_med59jozve)
- QA scan of all 23 PDFs: 0 blank pages, 0 raw LaTeX leaks; sample pages rendered and viewed
  (cover, TOC, chapter cover, dense lesson, figures, questions)

## Limitations
- No real browser available in this environment (no chromium/playwright): render check was JS syntax (node --check), data counts, and PDF page renders — not a live-browser pass.
- 590 unexamined slide-image candidates in the inventory were not extracted (would require downloading ~1.47GB of pptx); existing 247 figures were audited visually instead. No individual pptx was downloaded.
- Content edit of the 11 chapters was an editorial/scientific pass against extracted_sources/session texts/transcript headings, not a line-by-line re-derivation from every slide.
- PDF text is reshaped Persian (visual order); copy/search of Persian text in PDF is therefore imperfect.
