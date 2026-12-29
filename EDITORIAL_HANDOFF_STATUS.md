> ⚠️ **سند تاریخی — وضعیت فعلی نیست.** این فایل مربوط به ساختار/نسخه‌های قبلی پروژه است و اعداد و مسیرهای آن (از جمله فصل‌های ۲۰ تا ۲۴ و اسکریپت‌های `python/…`) با نسخهٔ فعلی ۱۹ فصلی همخوان نیست. برای وضعیت معتبر فعلی فقط به `docs/V10_QA_REPORT_FA.md` و `README.md` مراجعه کنید. (برچسب تاریخی: ۲۰۲۶-۱۲-۲۹، طبق ممیزی §۱۰)

# گزارش وضعیت ویراستاری و بازسازی پروژهٔ باکتری‌شناسی پزشکی

تاریخ ثبت: `2026-12-28 13:06`
مسیر پروژه: `C:\Users\Shayan\Documents\GitHub\Bacteriology`
منبع تدریس استاد: `C:\Users\Shayan\Videos\باکتری\باکتری تئوری`

---

## ۱. کارهای انجام‌شده تا لحظهٔ توقف

### الف) اندازه‌گیری و بزرگ‌تر کردن سایز فونت همهٔ ۲۰ فایل PDF
- سایز فونت قبلی جزوه اندازه‌گیری شد: متن اصلی `8.83 pt` (`Vazirmatn` ≈ `11.5 pt` در `B Nazanin`) و جداول `7.98 pt`.
- اسکریپت کامل بازسازی PDF در `python/generate_complete_pdf.py` ساخته شد و تمام **۲۰ فایل PDF** (`exports/bacteriology_handout_fa.pdf` با ۳۴۵ صفحه و `21.7 MB` + ۱۹ فایل `exports/chapters/ch01.pdf` تا `ch19.pdf`) با سایز خواناتر تولید شدند:
  - متن اصلی: **`9.79 pt`** (≈ `13 pt` در `B Nazanin`)
  - جداول: **`8.80 pt`** (≈ `11.5 pt` در `B Nazanin`)
  - نکات و باکس‌ها: **`9.60 pt`** | کپشن شکل‌ها: **`8.29 pt`** | زیرعنوان‌ها: **`10.80 / 11.80 pt`**
  - شامل ۲۶۷/۲۶۷ شکل، ۰ صفحهٔ خالی، فهرست مطالب دقیق و شماره‌صفحهٔ دایره‌ای.
- **نکته مهم:** این ۲۰ PDF *پیش از* ویرایش‌های متنی زیر ساخته شده‌اند؛ بنابراین پس از اتمام ویرایش فصول و شکل‌ها، باید یک‌بار `python python/build_bacteriology_modules.py` و سپس `python python/generate_complete_pdf.py` دوباره اجرا شوند.

### ب) ممیزی کامل منابع استاد و فهرست‌برداری از همهٔ شکل‌های اسلایدها
- همهٔ ۴۸ فایل منابع استاد (`۲۲` فایل PPTX، فایل `ویس اسلاید.txt`، `all_slides_notes.txt`، `متن جلسه اول..هشتم.md` و ۱۲ جزوهٔ دوره ۵۷) بررسی و تطابق آن‌ها با `python/extracted_sources/ch01_sources.txt..ch19_sources.txt` تأیید شد.
- تمام **۸۳۱ تصویر یکتای اسلایدهای PPTX** همراه با متن اسلاید، یادداشت اسلاید، ابعاد و وضعیت وجود/عدم‌وجود روی دیسک استخراج و در `python/_slide_images_inventory.json` ذخیره شدند:
  - `241` تصویر قبلاً در ریپو موجود است؛ `590` کاندیدای تصویر اسلاید در PPTXها وجود دارد که هنوز بررسی/استخراج نشده‌اند.
- ایرادات فنی شناسایی‌شده در کد فعلی:
  - **۲۲۴ مورد نشت خام LaTeX** در PDF فعلی (`\ `, `\xrightarrow`, `\longrightarrow`, `\bullet`, `\qquad`, `\cdots` و نام باکتری داخل `$...$` مانند `$Geobacillus\ stearothermophilus$` در `ch04_quiz.json`).
  - **شکستگی پرانتزهای RTL** در برخی بخش‌ها و کادرها (`isolate_latin_parens_html` و `fix_persian_bidi_plain`).
  - **جانمایی خودکار شکل‌ها** در `build_bacteriology_modules.py` صرفاً با شمارش کلمات کلیدی انجام می‌شده و نیاز به نگاشت دقیق بخش‌به‌بخش دارد.

### پ) ویرایش محتوای فصول و پالایش سوالات جامع (تطبیق با تدریس استاد)
فصول ویرایش‌شده روی دیسک: **8 فصل** (`ch01, ch02, ch05, ch06, ch09, ch13, ch14, ch16`)
فصول باقی‌مانده: **11 فصل** (`ch03, ch04, ch07, ch08, ch10, ch11, ch12, ch15, ch17, ch18, ch19`)

| فصل | وضعیت | خطوط متن (`chXX.md`: قبل → بعد) | تعداد سوالات جامع (`chXX_quiz.json`: قبل → بعد) |
| :--- | :---: | :---: | :---: |
| `ch01` | ویرایش‌شده | 322 → 280 | 24 → 1 |
| `ch02` | ویرایش‌شده | 397 → 396 | 33 → 24 |
| `ch03` | باقی‌مانده | 259 → 259 | 32 → 32 |
| `ch04` | باقی‌مانده | 249 → 249 | 29 → 29 |
| `ch05` | ویرایش‌شده | 307 → 270 | 28 → 12 |
| `ch06` | ویرایش‌شده | 164 → 169 | 25 → 12 |
| `ch07` | باقی‌مانده | 352 → 352 | 53 → 53 |
| `ch08` | باقی‌مانده | 250 → 250 | 44 → 44 |
| `ch09` | ویرایش‌شده | 339 → 340 | 35 → 28 |
| `ch10` | باقی‌مانده | 371 → 371 | 28 → 28 |
| `ch11` | باقی‌مانده | 314 → 314 | 33 → 33 |
| `ch12` | باقی‌مانده | 379 → 379 | 31 → 31 |
| `ch13` | ویرایش‌شده | 287 → 298 | 26 → 23 |
| `ch14` | ویرایش‌شده | 401 → 400 | 25 → 20 |
| `ch15` | باقی‌مانده | 371 → 371 | 27 → 27 |
| `ch16` | ویرایش‌شده | 196 → 183 | 26 → 24 |
| `ch17` | باقی‌مانده | 261 → 261 | 24 → 24 |
| `ch18` | باقی‌مانده | 298 → 298 | 27 → 27 |
| `ch19` | باقی‌مانده | 320 → 320 | 21 → 21 |

> **توجه دربارهٔ `ch01_quiz.json`:** تعداد سوالات فصل ۱ از `24` به `1` کاهش یافت (اکثر سوالات قبلی مربوط به فصول دیگر بودند، ولی در ادامه بهتر است ۳ سوال `m1-op-1` [پریون]، `m1-op-5` [16S rRNA] و `m1-op-6` [PCR] از `git show HEAD:content/quizzes/ch01_quiz.json` بازبینی و در صورت تطابق با `ch01_sources.txt` برگردانده شوند).

---

## ۲. کارهای باقی‌مانده (برای جلسهٔ بعدی)

1. **تکمیل ویرایش محتوا و پالایش سوالات جامع برای 11 فصل باقی‌مانده:** `ch03, ch04, ch07, ch08, ch10, ch11, ch12, ch15, ch17, ch18, ch19`
   - حذف مطالب خارج از تدریس استاد، افزودن نکات جاافتاده از `python/extracted_sources/chXX_sources.txt`، پالایش `content/quizzes/chXX_quiz.json`، اصلاح املا و اصطلاحات استاد.
2. **ویراستاری فصل‌به‌فصل شکل‌ها و افزودن شکل‌های جامانده از اسلایدها:**
   - استفاده از فایل آمادهٔ `python/_slide_images_inventory.json` (۸۳۱ تصویر اسلاید).
   - بررسی تک‌تک شکل‌های موجود، جابه‌جایی شکل‌های بدجا به سکشن دقیق، حذف شکل‌های تزئینی، و استخراج شکل‌های مهم جامانده از PPTXها به `figures/lectures/chXX/`.
   - افزودن پشتیبانی از جانمایی دقیق (`sectionIndex` / `sectionTitleKeywords`) در `python/build_bacteriology_modules.py`.
3. **رفع ریشه‌ای ۲۲۴ مورد فرمول MathJax/LaTeX و شکستگی پرانتزهای RTL:**
   - اصلاح `latex_expr_to_html` در `python/generate_complete_pdf.py` (پشتیبانی کامل از `\ `, `\xrightarrow`, `\longrightarrow`, `\bullet`, `\qquad`, `\cdots`, `\uparrow`, `\downarrow`, `\implies`, `\phi`, `\sim` و یا رندر مستقیم MathJax SVG با `js/portal-mathjax.js`).
   - اصلاح `fix_persian_bidi_plain` و `isolate_latin_parens_html` در `python/build_bacteriology_modules.py` و پاک‌سازی `$...$`های اشتباه (مثل نام باکتری در `ch04_quiz.json`).
   - به‌روزرسانی `python/content_editorial.py` برای غلط‌های املایی و نیم‌فاصله‌های سراسری.
4. **بازسازی نهایی پورتال و همهٔ ۲۰ فایل PDF + کنترل کیفی:**
   - اجرای `python python/build_bacteriology_modules.py`
   - اجرای `python python/generate_complete_pdf.py`
   - اجرای تست‌ها: `validate_portal.py`، `validate_bilingual.py`، `validate_content_quality.py` و اسکن صفر-نشت LaTeX و پرانتز روی PDF نهایی.

---

## ۳. خلاصهٔ تغییرات فعلی Git (`content/`)

```text
content/chapters/ch01.md       | 382 +++++++++++-------------
 content/chapters/ch02.md       | 415 +++++++++++++-------------
 content/chapters/ch05.md       | 329 ++++++++++-----------
 content/chapters/ch06.md       | 171 +++++------
 content/chapters/ch09.md       |  55 ++--
 content/chapters/ch13.md       |  69 +++--
 content/chapters/ch14.md       |  95 +++---
 content/chapters/ch16.md       | 227 +++++++--------
 content/quizzes/ch01_quiz.json | 648 +----------------------------------------
 content/quizzes/ch02_quiz.json | 286 ++----------------
 content/quizzes/ch05_quiz.json | 500 ++-----------------------------
 content/quizzes/ch06_quiz.json | 380 +-----------------------
 content/quizzes/ch09_quiz.json | 240 ++-------------
 content/quizzes/ch13_quiz.json | 160 +++-------
 content/quizzes/ch14_quiz.json | 202 ++-----------
 content/quizzes/ch16_quiz.json | 164 ++++-------
 16 files changed, 1031 insertions(+), 3292 deletions(-)
```

### فایل‌های جدید/تغییریافته در ریپو
```text
M content/chapters/ch01.md
 M content/chapters/ch02.md
 M content/chapters/ch05.md
 M content/chapters/ch06.md
 M content/chapters/ch09.md
 M content/chapters/ch13.md
 M content/chapters/ch14.md
 M content/chapters/ch16.md
 M content/quizzes/ch01_quiz.json
 M content/quizzes/ch02_quiz.json
 M content/quizzes/ch05_quiz.json
 M content/quizzes/ch06_quiz.json
 M content/quizzes/ch09_quiz.json
 M content/quizzes/ch13_quiz.json
 M content/quizzes/ch14_quiz.json
 M content/quizzes/ch16_quiz.json
 M exports/bacteriology_handout_fa.pdf
 M exports/chapters/ch01.pdf
 M exports/chapters/ch02.pdf
 M exports/chapters/ch03.pdf
 M exports/chapters/ch04.pdf
 M exports/chapters/ch05.pdf
 M exports/chapters/ch06.pdf
 M exports/chapters/ch07.pdf
 M exports/chapters/ch08.pdf
 M exports/chapters/ch09.pdf
 M exports/chapters/ch10.pdf
 M exports/chapters/ch11.pdf
 M exports/chapters/ch12.pdf
 M exports/chapters/ch13.pdf
 M exports/chapters/ch14.pdf
 M exports/chapters/ch15.pdf
 M exports/chapters/ch16.pdf
 M exports/chapters/ch17.pdf
 M exports/chapters/ch18.pdf
 M exports/chapters/ch19.pdf
?? python/_slide_images_inventory.json
?? python/generate_complete_pdf.py
```
