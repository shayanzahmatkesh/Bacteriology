#!/usr/bin/env python3
"""
Rich Persian Scientific Enrichments for Medical Bacteriology Chapters
=====================================================================
Includes:
  1. Complete Persian translations & clinical syntheses of the 4 course articles:
     - teicoic roles.pdf (Weidenmaier & Peschel, Nature Reviews Microbiology) -> Ch 2
     - intera&extra bacteria lifestyle.pdf (Silva, Frontiers in Microbiology) -> Ch 5
     - s13613-021-00976-5.pdf (Szychowiak et al., Annals of Intensive Care 2022) + L2 - Normal flora.pdf -> Ch 8
  2. Deep, Basic-Science-Exam-complete clinical, microbiological, diagnostic, and therapeutic
     expansions for Chapters 13–23 (Neisseria, Gram+ Bacilli, Vibrio/Campylobacter/H. pylori,
     Non-fermenters, Fastidious GNB, Mycobacteria, Chlamydia, Spirochetes, Mycoplasma,
     Rickettsia, and Non-Spore-Forming Anaerobes).
  3. High-yield 'بیشتر بدانید' (Did You Know / Deep Clinical Insight) boxes across chapters.
"""

from __future__ import annotations

CHAPTER_ENRICHMENTS: dict[int, list[dict[str, str]]] = {
    2: [
        {
            "id": "ch2-teichoic-article",
            "titleFa": "نقش‌های ساختاری، فیزیولوژیک و ایمونولوژیک اسیدهای تیکوئیک و گلیکوپلیمرهای دیواره",
            "titleEn": "Structural, Physiological, and Immunological Roles of Teichoic Acids & Cell-Wall Glycopolymers",
            "html": """
<p class="bi-block"><span class="lang-fa">در باکتری‌های گرم‌مثبت که فاقد غشای خارجی کلاسیک هستند، دیوارهٔ سلولی علاوه بر لایهٔ ضخیم پپتیدوگلیکان، حاوی پلیمرهای کربوهیدراتی باردار به نام <strong>گلیکوپلیمرهای دیوارهٔ سلولی <bdi dir="ltr">(Cell-Wall Glycopolymers / CWGs)</bdi></strong> است. مهم‌ترین این پلیمرها <strong>اسیدهای تیکوئیک <bdi dir="ltr">(Teichoic Acids)</bdi></strong> هستند که در دو گروه ساختاری متمایز دسته‌بندی می‌شوند:</span></p>
<div class="atlas-table-wrap"><table class="atlas-table">
<thead><tr><th>ویژگی</th><th>اسید تیکوئیک دیواره <bdi dir="ltr">(WTA / P-CWG)</bdi></th><th>اسید لیپوتیکوئیک <bdi dir="ltr">(LTA / M-CWG)</bdi></th></tr></thead>
<tbody>
<tr><td><strong>محل اتصال</strong></td><td>اتصال کووالانسی به کربن C6 اسید N-استیل مورامیک <bdi dir="ltr">(NAM)</bdi> در پپتیدوگلیکان</td><td>اتصال غیرکووالانسی از طریق لنگر گلیکولیپیدی به لایهٔ خارجی غشای سیتوپلاسمی</td></tr>
<tr><td><strong>تنوع ساختاری</strong></td><td>بسیار متنوع در سطح گونه و سویه (پلی‌ریبیتول‌فسفات یا پلی‌گلیسرول‌فسفات)</td><td>ساختار بسیار حفاظت‌شده و مشابه در بسیاری از باکتری‌های گرم‌مثبت</td></tr>
<tr><td><strong>نقش در چسبندگی و کلونیزاسیون</strong></td><td>عامل کلیدی اتصال <em>Staphylococcus aureus</em> به سلول‌های اپی‌تلیال بینی (ناقلین نازال) و اندوتلیال عروق</td><td>واسطهٔ چسبندگی اولیه به سطوح بافتی و تشکیل بیوفیلم؛ عامل التهابی شبیه اندوتوکسین در گرم‌مثبت‌ها</td></tr>
<tr><td><strong>شناسایی ایمنی ذاتی</strong></td><td>فعال‌سازی مسیر لکتین کمپلمان از طریق اتصال به <bdi dir="ltr">MBL</bdi>؛ دارای ساختار زویتریونی در <em>S. aureus</em></td><td>لیگاند کلاسیک گیرندهٔ <bdi dir="ltr">TLR2</bdi> (در کمپلکس <bdi dir="ltr">TLR2/TLR6</bdi>) و تحریک شدید ماکروفاژها و نوتروفیل‌ها</td></tr>
</tbody></table></div>

<h4 class="sec-subhead">نقش‌های فیزیولوژیک کلیدی اسیدهای تیکوئیک در بقا و مقاومت دارویی</h4>
<ul class="med-list">
<li><strong>تنظیم آنزیم‌های اتولیزین و تقسیم سلولی:</strong> اسیدهای تیکوئیک با ایجاد بار منفی یکنواخت در دیواره، آنزیم‌های اتولیزین <bdi dir="ltr">(Autolysins)</bdi> را به‌طور دقیق در محل سپتوم تقسیم سلولی <bdi dir="ltr">(Division Septum)</bdi> هدایت می‌کنند و از لیز خودبه‌خودی و کنترل‌نشدهٔ سلول جلوگیری می‌نمایند.</li>
<li><strong>مقاومت در برابر پپتیدهای ضدمیکروبی کاتیونی <bdi dir="ltr">(CAMPs)</bdi> و ونکومایسین:</strong> باکتری‌هایی نظیر <em>S. aureus</em> از طریق افزودن گروه‌های <strong>D-آلانین <bdi dir="ltr">(D-alanylation)</bdi></strong> با بار مثبت روی زنجیره‌های <bdi dir="ltr">WTA</bdi> و <bdi dir="ltr">LTA</bdi>، بار منفی خالص سطح سلول را کاهش می‌دهند؛ در نتیجه پپتیدهای دفاعی میزبان (دفنسین‌ها، کاتلیسیدین‌ها) و آنتی‌بیوتیک‌های کاتیونی (مانند داپتومایسین و ونکومایسین) دفع الکترواستاتیک می‌شوند.</li>
<li><strong>تنظیم هموستاز کاتیون‌های دوظرفیتی:</strong> شبکه‌های غنی از فسفات <bdi dir="ltr">WTA</bdi> و <bdi dir="ltr">LTA</bdi> به‌عنوان مخزن جذب و ذخیرهٔ یون‌های <bdi dir="ltr">Mg²⁺</bdi> و <bdi dir="ltr">Ca²⁺</bdi> عمل کرده و پایداری غشا و فعالیت آنزیم‌های دیواره را در شرایط کمبود یونی حفظ می‌کنند.</li>
<li><strong>القا‌ی آبسهٔ وابسته به سلول‌های T (پلی‌ساکاریدهای زویتریونی):</strong> برخلاف اغلب کربوهیدرات‌ها که آنتی‌ژن‌های مستقل از سلول T هستند، <bdi dir="ltr">WTA</bdi> در <em>S. aureus</em> دارای هر دو بار مثبت و منفی <strong>(زویتریونی / <bdi dir="ltr">Zwitterionic</bdi>)</strong> است و می‌تواند از طریق <bdi dir="ltr">MHC-II</bdi> به لنفوسیت‌های <bdi dir="ltr">CD4+ T</bdi> عرضه شده و موجب تشکیل آبسه‌های بافتی شود.</li>
</ul>
<div class="callout"><span class="box-title">💡 بیشتر بدانید: پلیمرهای مشابه در سایر گرم‌مثبت‌ها</span><div>در <em>Streptococcus pneumoniae</em>، اسید تیکوئیک دیواره (موسوم به <strong>پلی‌ساکارید C</strong>) حاوی باقی‌مانده‌های <strong>فسفوکولین <bdi dir="ltr">(Phosphorylcholine)</bdi></strong> است که هدف اتصال <strong>پروتئین واکنشی C سرم <bdi dir="ltr">(CRP)</bdi></strong> و گیرندهٔ فاکتور فعال‌کنندهٔ پلاکتی <bdi dir="ltr">(PAFR)</bdi> جهت تهاجم به سلول‌های تنفسی و اندوتلیال مغز محسوب می‌شود. در مایکوباکتریوم‌ها نیز پلیمرهای شاخه‌دار <strong>لیپوآرابینومانان <bdi dir="ltr">(LAM)</bdi></strong> و <strong>لیپومانان <bdi dir="ltr">(LM)</bdi></strong> نقشی هم‌ارز <bdi dir="ltr">LTA</bdi> در تعامل با <bdi dir="ltr">TLR2</bdi> و مهار بلوغ فاگوزوم ایفا می‌کنند.</div></div>
""",
        }
    ],
    5: [
        {
            "id": "ch5-dual-lifestyle-article",
            "titleFa": "بازنگری سبک زندگی پاتوژن‌های باکتریایی در میزبان: پارادایم سبک زندگی دوگانه",
            "titleEn": "Reevaluating Bacterial Pathogen Lifestyles in the Host: Intracellular, Extracellular & Dual Lifestyles",
            "html": """
<p class="bi-block"><span class="lang-fa">در طبقه‌بندی سنتی میکروب‌شناسی پزشکی، باکتری‌های بیماری‌زا به سه دستهٔ <strong>خارج‌سلولی <bdi dir="ltr">(Extracellular)</bdi></strong>، <strong>داخل‌سلولی اختیاری <bdi dir="ltr">(Facultative Intracellular)</bdi></strong> و <strong>داخل‌سلولی اجباری <bdi dir="ltr">(Obligate Intracellular)</bdi></strong> تقسیم می‌شدند. با این حال، پژوهش‌های نوین زیست‌شناسی عفونت (از جمله دیدگاه مانوئل سیلوا) نشان می‌دهد که این مرزبندی کلاسیک در بسیاری از پاتوژن‌های مهم بالینی با تناقض همراه است و مفهوم دقیق‌تر <strong>سبک زندگی دوگانه <bdi dir="ltr">(Dual Intracellular/Extracellular Lifestyle)</bdi></strong> واقعیت پاتوژنز را بسیار بهتر تبیین می‌کند.</span></p>
<div class="atlas-table-wrap"><table class="atlas-table">
<thead><tr><th>الگوی عفونت در میزبان</th><th>ویژگی زیست‌شناختی و چرخهٔ تکثیر</th><th>نمونه‌های شاخص باکتریایی</th><th>اهمیت درمانی و ایمونولوژیک</th></tr></thead>
<tbody>
<tr><td><strong>۱. منحصراً خارج‌سلولی <bdi dir="ltr">(Exclusively Extracellular)</bdi></strong></td><td>تکثیر صرفاً در فضای خارج‌سلولی؛ فرار از فاگوسیتوز با کپسول یا سموم؛ در صورت بلع‌شدن توسط فاگوسیت از بین می‌رود</td><td><em>Vibrio cholerae</em>، <em>Clostridium tetani</em>، <em>Corynebacterium diphtheriae</em></td><td>ایمنی هومورال (آنتی‌بادی‌های اپسونیزان و خنثی‌کنندهٔ سم) و کمپلمان نقش محوری دارند</td></tr>
<tr><td><strong>۲. سبک زندگی دوگانه <bdi dir="ltr">(Dual Lifestyle)</bdi></strong></td><td>توانایی تداوم و تکثیر در <strong>هر دو فاز داخل‌سلولی و خارج‌سلولی</strong> در میزبان؛ خروج <bdi dir="ltr">(Egress)</bdi> از سلول برای انتشار بافتی و انتقال به میزبان جدید</td><td><em>Staphylococcus aureus</em>، <em>Streptococcus pyogenes</em>، <em>E. coli</em> (UPEC/AIEC)، <em>Salmonella</em>، <em>Mycobacterium tuberculosis</em>، <em>Listeria</em>، <em>H. pylori</em>، <em>Bordetella pertussis</em></td><td>نیاز هم‌زمان به ایمنی سلولی <bdi dir="ltr">(Th1/CTL)</bdi> و هومورال؛ آنتی‌بیوتیک‌های فاقد نفوذ داخل‌سلولی (مثل آمینوگلیکوزیدها) ممکن است باعث عود عفونت شوند</td></tr>
<tr><td><strong>۳. منحصراً داخل‌سلولی <bdi dir="ltr">(Exclusively Intracellular)</bdi></strong></td><td>تکثیر منحصراً درون سلول میزبان (واکوئل انکلوزیونی یا سیتوزول)؛ عدم تکثیر خارج‌سلولی در بافت زنده</td><td><em>Chlamydia</em>، <em>Rickettsia</em>، <em>Ehrlichia</em>، <em>Anaplasma</em>، <em>Mycobacterium leprae</em></td><td>نیازمند آنتی‌بیوتیک‌های با نفوذ بالای داخل‌سلولی (داکسی‌سایکلین، ماکرولیدها، فلوروکینولون‌ها، ریفامپین)</td></tr>
</tbody></table></div>

<h4 class="sec-subhead">مراحل کلیدی چرخهٔ دوگانه و پیامدهای بالینی آن</h4>
<ol class="med-olist">
<li><strong>تناقض در نام‌گذاری «داخل‌سلولی اختیاری»:</strong> بسیاری از باکتری‌هایی که پیش‌تر صرفاً خارج‌سلولی نامیده می‌شدند (مانند <em>S. aureus</em>، <em>S. pyogenes</em>، <em>S. pneumoniae</em>، <em>E. coli</em> ادراری و <em>H. pylori</em>)، قادرند وارد سلول‌های غیرفاگوسیتی (اپی‌تلیال، اندوتلیال و استئوبلاست‌ها) شده و به‌عنوان مخزن نهفته از دسترس آنتی‌بادی‌ها و بتالاکتام‌ها فرار کنند و موجب <strong>عفونت‌های راجعه و مزمن</strong> (مانند استئومیلیت مزمن استافیلوکوکی یا عفونت ادراری راجعه) شوند.</li>
<li><strong>اهمیت فاز خروج <bdi dir="ltr">(Egress)</bdi> و گذار به فاز خارج‌سلولی:</strong> حتی پاتوژن‌های کلاسیک داخل‌سلولی مانند <em>Mycobacterium tuberculosis</em> و <em>Salmonella</em> برای ایجاد نکروز کازئوز، تشکیل حفرهٔ ریوی و انتقال به میزبان بعدی نیازمند فاز تکثیر خارج‌سلولی در مراحل پیشرفتهٔ بیماری هستند.</li>
<li><strong>پیامد در طراحی واکسن و انتخاب آنتی‌بیوتیک:</strong> واکسن‌های مؤثر علیه پاتوژن‌های دارای سبک زندگی دوگانه باید هم پاسخ آنتی‌بادی (برای مهار فاز خارج‌سلولی و چسبندگی) و هم ایمنی سلولی (برای حذف مخازن داخل‌سلولی) را تحریک کنند.</li>
</ol>
""",
        }
    ],
    8: [
        {
            "id": "ch8-icu-microbiota-article",
            "titleFa": "میکروبیوتای روده در بیماران بدحال (ICU)، دیس‌بیوز، روش‌های مطالعه و مداخلات درمانی نوین",
            "titleEn": "Gut Microbiota in Intensive Care Patients: NGS Methods, ICU Dysbiosis & Microbiota-Targeted Therapies",
            "html": """
<p class="bi-block"><span class="lang-fa">میکروبیوتای دستگاه گوارش انسان اکوسیستمی پویا و عمدتاً متشکل از باکتری‌های بی‌هوازی سخت‌رشد است. پروژه‌های بین‌المللی <strong><bdi dir="ltr">MetaHIT</bdi></strong> و <strong>پروژهٔ میکروبیوم انسان <bdi dir="ltr">(HMP)</bdi></strong> نشان داده‌اند که در افراد سالم بیش از ۹۰ درصد فلور روده متعلق به دو شاخهٔ غالب <strong>باکتروئیدتس <bdi dir="ltr">(Bacteroidetes)</bdi></strong> و <strong>فیرمیکوتس <bdi dir="ltr">(Firmicutes)</bdi></strong> و در درجات بعدی <em>Actinobacteria</em> و <em>Proteobacteria</em> است. این باکتری‌ها از طریق تولید <strong>اسیدهای چرب کوتاه‌زنجیر <bdi dir="ltr">(SCFAs)</bdi></strong> مانند بوتیرات، پروپیونات و استات، منبع انرژی اصلی کلونوسیت‌ها، استحکام اتصالات محکم مخاطی و تنظیم تعادل ایمنی <bdi dir="ltr">(Treg / Th17)</bdi> را تضمین می‌کنند.</span></p>

<h4 class="sec-subhead">۱. روش‌های نوین مطالعهٔ میکروبیوتا (توالی‌یابی نسل جدید در برابر کشت)</h4>
<ul class="med-list">
<li><strong>پروفایلینگ ژن <bdi dir="ltr">16S rRNA</bdi>:</strong> تکثیر نواحی فوق‌متغیر ژن <bdi dir="ltr">16S rRNA</bdi> با توالی‌یابی نسل جدید <bdi dir="ltr">(NGS)</bdi>؛ سریع و کم‌هزینه برای تعیین تنوع و ترکیب تاکسونومیک باکتری‌ها تا سطح جنس، اما ناتوان در شناسایی ویروس‌ها/قارچ‌ها یا ژن‌های عملکردی و مقاومت دارویی.</li>
<li><strong>متاژنومیکس شات‌گان <bdi dir="ltr">(Shotgun Metagenomics)</bdi>:</strong> توالی‌یابی تمام DNA موجود در نمونه؛ امکان شناسایی دقیق تا سطح گونه و سویه، تشخیص قارچ‌ها/ویروس‌ها و نقشه‌برداری کامل <strong>رزیستوم <bdi dir="ltr">(Resistome)</bdi></strong> (کل ژن‌های مقاومت آنتی‌بیوتیکی) و مسیرهای متابولیک.</li>
<li><strong>کشتورومیکس <bdi dir="ltr">(Culturomics)</bdi>:</strong> استفاده از ده‌ها شرایط کشت تخصصی همراه با <bdi dir="ltr">MALDI-TOF MS</bdi> برای جداسازی سویه‌های زنده و بررسی آنتی‌بیوگرام.</li>
</ul>

<h4 class="sec-subhead">۲. دیس‌بیوز شدید در بخش مراقبت‌های ویژه <bdi dir="ltr">(ICU)</bdi> و پیامدهای بالینی</h4>
<p class="bi-block"><span class="lang-fa">در بیماران بستری در <bdi dir="ltr">ICU</bdi>، ترکیب <strong>بیماری بحرانی (ایسکمی روده، کاهش حرکات دودی)، آنتی‌بیوتیک‌های وسیع‌الطیف (به‌ویژه ضدبی‌هوازی‌ها)، مهارکننده‌های پمپ پروتون <bdi dir="ltr">(PPI)</bdi>، اوپیوئیدها، وازوپرسورها و تغذیهٔ وریدی</strong> ظرف چند روز موجب سقوط شدید تنوع میکروبی (از بین رفتن بی‌هوازی‌های مفید تولیدکنندهٔ بوتیرات) و سلطهٔ پاتوژن‌های فرصت‌طلب تک‌گونه‌ای (مانند <em>Enterococcus</em>، <em>Enterobacterales</em> مقاوم به کارباپنم، <em>Pseudomonas</em> و <em>Clostridioides difficile</em>) می‌گردد. این دیس‌بیوز مستقیماً با افزایش خطر <strong>کلونیزاسیون و عفونت با باکتری‌های چندمقاومتی <bdi dir="ltr">(MDRO)</bdi>، پنومونی ناشی از ونتیلاتور <bdi dir="ltr">(VAP)</bdi>، سپسیس، انتقال باکتریایی از سد روده و افزایش مرگ‌ومیر</strong> همبستگی دارد. در بیماران کووید-۱۹ نیز بیان گیرندهٔ <bdi dir="ltr">ACE2</bdi> در رودهٔ باریک با تغییرات میکروبیوتا و شدت التهاب سیستمیک مرتبط است.</span></p>

<h4 class="sec-subhead">۳. راهبردهای پیشگیری و ترمیم میکروبیوتا + ویژگی‌های فلور مقیم در برابر گذرا</h4>
<ul class="med-list">
<li><strong>تمایز فلور مقیم، گذرا و حالت ناقل:</strong> <strong>فلور مقیم <bdi dir="ltr">(Resident Flora)</bdi></strong> به‌طور دائمی در یک ناحیه زیست کرده و پس از اختلال به‌سرعت بازسازی می‌شود؛ <strong>فلور گذرا <bdi dir="ltr">(Transient Flora)</bdi></strong> برای ساعت‌ها یا روزها از محیط کسب شده و بدون تثبیت دائمی حذف می‌گردد؛ <strong>ناقل <bdi dir="ltr">(Carrier)</bdi></strong> فرد بدون علامتی است که یک پاتوژن (مانند <em>S. aureus</em> در بینی یا <em>Salmonella Typhi</em> در کیسهٔ صفرا) را حمل و منتقل می‌کند.</li>
<li><strong>تأثیر دوگانهٔ فلور نرمال:</strong> علاوه بر فواید (سد در برابر کلونیزاسیون پاتوژن‌ها، تحریک تکامل سیستم ایمنی و سنتز ویتامین‌های <bdi dir="ltr">K</bdi> و گروه <bdi dir="ltr">B</bdi>)، فلور نرمال می‌تواند منشأ عفونت فرصت‌طلب در جابه‌جایی آناتومیک یا نقص ایمنی باشد و برخی باکتری‌های روده‌ای با تبدیل پیش‌سازها به <strong>کارسینوژن‌ها</strong> (مانند تبدیل سیکلامات‌ها یا اسیدهای صفراوی ثانویه) در سرطان‌زایی نقش دارند.</li>
<li><strong>مداخلات نوین محافظت و بازسازی:</strong> شامل انتخاب هدفمند آنتی‌بیوتیک با کمترین اثر ضدبی‌هوازی، <strong>غیرفعال‌کننده‌های موضعی آنتی‌بیوتیک در روده</strong> (مانند زغال فعال <bdi dir="ltr">DAV132</bdi> و آنزیم بتالاکتاماز خوراکی <bdi dir="ltr">Ribaxamase</bdi> برای حفظ فلور کولون هم‌زمان با آنتی‌بیوتیک وریدی)، <strong>پروبیوتیک‌ها، پری‌بیوتیک‌ها و سین‌بیوتیک‌ها</strong>، و <strong>پیوند میکروبیوتای مدفوعی <bdi dir="ltr">(FMT)</bdi></strong> به‌عنوان مؤثرترین درمان تأییدشده برای عفونت‌های عودکنندهٔ <em>Clostridioides difficile</em>.</li>
</ul>
""",
        }
    ],
    13: [
        {
            "id": "ch13-clinical-deep",
            "titleFa": "جمع‌بندی تکمیلی بالینی، تشخیص آزمایشگاهی و پروفیلاکسی نایسریاها",
            "titleEn": "Comprehensive Clinical Syndromes, Laboratory Diagnosis & Prophylaxis of Neisseria",
            "html": """
<p class="bi-block"><span class="lang-fa">برای تسلط کامل بر آزمون علوم پایه در فصل نایسریاها، تمایز دقیق میان عوامل بیماری‌زایی، تظاهرات بالینی منتشر و اصول نمونه‌گیری <em>Neisseria gonorrhoeae</em> و <em>Neisseria meningitidis</em> ضروری است:</span></p>
<div class="atlas-table-wrap"><table class="atlas-table">
<thead><tr><th>ویژگی بالینی / آزمایشگاهی</th><th><em>Neisseria gonorrhoeae</em> (گنوکوک)</th><th><em>Neisseria meningitidis</em> (مننگوکوک)</th><th><em>Moraxella catarrhalis</em></th></tr></thead>
<tbody>
<tr><td><strong>کپسول پلی‌ساکاریدی</strong></td><td>ندارد</td><td>دارد (۱۳ سروگروپ؛ مهم‌ترین‌ها: A, B, C, Y, W135)</td><td>ندارد</td></tr>
<tr><td><strong>تخمیر قندها (CTA)</strong></td><td>فقط گلوکز (+) | مالتوز (−)</td><td>گلوکز (+) و مالتوز (+)</td><td>هیچ قندی را تخمیر نمی‌کند (−/−)</td></tr>
<tr><td><strong>آزمایش بتالاکتاماز و DNase</strong></td><td>برخی سویه‌ها پلاسمید بتالاکتاماز دارند</td><td>بتالاکتاماز منفی (به پنی‌سیلین/سفتریاکسون حساس)</td><td>>۹۰٪ بتالاکتاماز مثبت؛ <bdi dir="ltr">DNase</bdi> و بوتیرات استراز مثبت</td></tr>
<tr><td><strong>تظاهرات بالینی شاخص</strong></td><td>اورتریت چرکی، سرویسیت، PID، سندرم <strong>فیتز-هیو-کرتیس</strong> (پری‌هپاتیت)، آرتریت سپتیک مهاجر، افتالمیا نئوناتوروم</td><td>مننژیت چرکی حاد، مننگوکوکسمی برق‌آسا با راش پتشی/پورپورا و سندرم <strong>واترهاوس-فریدریکسن</strong> (خونریزی دوطرفهٔ آدرنال و DIC)</td><td>اوتیت میانی حاد، سینوزیت کودکان و تشدید حاد برونشیت مزمن (<bdi dir="ltr">COPD</bdi>)</td></tr>
<tr><td><strong>واکسن و پروفیلاکسی</strong></td><td>فاقد واکسن (به‌علت تنوع آنتی‌ژنی شدید پیلی و <bdi dir="ltr">Opa</bdi>)؛ پماد چشمی اریترومایسین برای نوزاد</td><td>واکسن کونژوگهٔ چهارظرفیتی (A, C, Y, W135) + واکسن پروتئینی گروه B؛ پروفیلاکسی تماس نزدیک: ریفامپین، سیپروفلوکساسین یا سفتریاکسون</td><td>فاقد واکسن؛ درمان با کوآموکسی‌کلاو یا سفالوسپورین نسل ۲–۳</td></tr>
</tbody></table></div>
<div class="callout"><span class="box-title">💡 بیشتر بدانید: چرا نقص کمپلمان انتهایی (C5–C9) بیمار را مستعد عفونت مکرر نایسریا می‌کند؟</span><div>پاک‌سازی باکتری‌های جنس نایسریا در جریان خون به‌شدت وابسته به تشکیل کمپلکس حمله به غشا <bdi dir="ltr">(MAC / C5b-C9)</bdi> و لیز مستقیم باکتری است. از این‌رو هر بیمار با سابقهٔ بیش از یک نوبت مننگوکوکسمی یا عفونت گنوکوکی منتشر <bdi dir="ltr">(DGI)</bdi> باید از نظر <strong>نقص ارثی اجزای انتهایی کمپلمان <bdi dir="ltr">(CH50)</bdi></strong> یا مصرف داروهای مهارکنندهٔ C5 (مانند اکولیزوماب) بررسی شود.</div></div>
""",
        }
    ],
    14: [
        {
            "id": "ch14-clinical-deep",
            "titleFa": "مرور جامع بالینی و افتراقی باسیل‌های گرم‌مثبت اسپوردار و غیراسپوردار",
            "titleEn": "Comprehensive Clinical & Differential Review of Gram-Positive Bacilli",
            "html": """
<p class="bi-block"><span class="lang-fa">باسیل‌های گرم‌مثبت در آزمون‌های علوم پایه از پرتکرارترین مباحث هستند. مقایسهٔ هم‌زمان توکسین‌ها، مکانیسم عمل مولکولی، محیط‌های کشت انتخابی و درمان‌های خط اول کلید پاسخ‌گویی سریع به سؤالات بالینی است:</span></p>
<div class="atlas-table-wrap"><table class="atlas-table">
<thead><tr><th>گونهٔ باکتریایی</th><th>اسپور و اکسیژن</th><th>عامل ویرولانس و مکانیسم مولکولی</th><th>تابلوی بالینی و تست تشخیصی کلیدی</th><th>درمان انتخابی / پیشگیری</th></tr></thead>
<tbody>
<tr><td><strong><em>Bacillus anthracis</em></strong></td><td>اسپوردار هوازی؛ بی‌حرکت؛ کپسول پلی-D-گلوتامات</td><td>سم سه‌جزئی: <bdi dir="ltr">PA</bdi> (اتصال)، <bdi dir="ltr">EF</bdi> (افزایش cAMP ← ادم)، <bdi dir="ltr">LF</bdi> (متالوپروتئاز ← نکروز)</td><td>سیاه‌زخم پوستی (اسکار سیاه بدون درد)، ریوی (پشم‌ریسان؛ پهن‌شدن مدیاستن)؛ کلنی سرمدوزا بدون همولیز</td><td>سیپروفلوکساسین یا داکسی‌سایکلین (+ آنتی‌توکسین)</td></tr>
<tr><td><strong><em>Bacillus cereus</em></strong></td><td>اسپوردار هوازی؛ متحرک؛ بتاهمولیتیک</td><td>انتروتوکسین مقاوم به حرارت (سرئولید؛ فرم تهوعی) و حساس به حرارت (افزایش cAMP؛ فرم اسهالی)</td><td>مسمومیت غذایی پس از مصرف برنج مانده (۱–۵ ساعت تهوع) یا گوشت/سس (۸–۱۶ ساعت اسهال)؛ اندوفتالمیت پس از تروما</td><td>حمایتی (مسمومیت غذایی)؛ ونکومایسین (عفونت چشمی)</td></tr>
<tr><td><strong><em>Clostridium tetani</em></strong></td><td>بی‌هوازی اجباری؛ اسپور انتهایی (چوب‌طبل / راکت تنیس)</td><td><strong>تتانوسپاسمین</strong>: انتقال رتروگراد آکسونی ← برش <bdi dir="ltr">Synaptobrevin</bdi> ← مهار آزادسازی <bdi dir="ltr">GABA</bdi> و گلیسین</td><td><strong>فلج اسپاستیک</strong>، تریسموس (قفل‌شدن فک)، ریسوس ساردونیکوس و اپیستوتونوس</td><td>مترونیدازول + <bdi dir="ltr">TIG</bdi> + واکسن توکسوئید (<bdi dir="ltr">DTaP/Tdap</bdi>)</td></tr>
<tr><td><strong><em>Clostridium botulinum</em></strong></td><td>بی‌هوازی اجباری؛ اسپور زیرانتهایی</td><td><strong>سم بوتولینوم</strong> (کد فاژی): برش پروتئین‌های <bdi dir="ltr">SNARE</bdi> ← مهار آزادسازی <strong>استیل‌کولین</strong> در NMJ</td><td><strong>فلج شل نزولی متقارن</strong>، دوبینی، دیسفاژی، افتادگی پلک؛ بوتولیسم نوزادی (سندرم نوزاد شل پس از مصرف عسل)</td><td>آنتی‌توکسین هپتاوالانت (بزرگسال)؛ ایمونوگلوبولین انسانی <bdi dir="ltr">BabyBIG</bdi> (نوزاد)</td></tr>
<tr><td><strong><em>Clostridium perfringens</em></strong></td><td>بی‌هوازی اجباری؛ بی‌حرکت؛ همولیز مضاعف</td><td>سم آلفا (لسیتیناز / فسفولیپاز C ← تخریب غشا) + انتروتوکسین (مسمومیت غذایی)</td><td>گانگرن گازی (میونکروز با کرپیتاسیون)، <strong>تست ناگلر</strong> مثبت روی آگار زردهٔ تخم‌مرغ</td><td>دبریدمان جراحی فوری + پنی‌سیلین G + کلیندامایسین</td></tr>
<tr><td><strong><em>Clostridioides difficile</em></strong></td><td>بی‌هوازی اجباری؛ اسپوردار مقاوم به الکل</td><td>توکسین A (انتروتوکسین) و توکسین B (سیتوتوکسین ← دپلیمریزاسیون اکتین)</td><td>کولیت پسودوممبرانو پس از مصرف کلیندامایسین، سفالوسپورین یا فلوروکینولون؛ تشخیص با <bdi dir="ltr">PCR/EIA</bdi> سم در مدفوع</td><td>فیداکسومایسین یا ونکومایسین خوراکی (شدید)؛ شست‌وشوی دست با آب و صابون</td></tr>
<tr><td><strong><em>Corynebacterium diphtheriae</em></strong></td><td>غیراسپوردار هوازی؛ آرایش حروف چینی؛ گرانول متاکروماتیک</td><td><strong>توکسین دیفتری</strong> (فاژ بتا؛ تنظیم با آهن): <bdi dir="ltr">ADP-ribosylation</bdi> فاکتور <bdi dir="ltr">EF-2</bdi> ← توقف سنتز پروتئین</td><td>غشای کاذب خاکستری خونریزی‌دهنده در حلق، گردن گاوی، میوکاردیت و نوروپاتی؛ کشت در لوفلر و تلوریت؛ تست <bdi dir="ltr">Elek</bdi></td><td>آنتی‌توکسین فوری + اریترومایسین یا پنی‌سیلین؛ واکسن توکسوئید</td></tr>
<tr><td><strong><em>Listeria monocytogenes</em></strong></td><td>غیراسپوردار؛ کاتالاز+؛ بتاهمولیتیک؛ رشد در ۴°C</td><td><strong>لیستریولیزین O</strong> (فرار از فاگوزوم) + پروتئین <bdi dir="ltr">ActA</bdi> (پلیمریزاسیون راکت‌های اکتین برای حرکت بین‌سلولی)</td><td>حرکت چرخشی <bdi dir="ltr">(Tumbling)</bdi> در ۲۵°C؛ مننژیت نوزادان، سالمندان (>۵۰ سال)، نقص ایمنی و سقط/گرانولوماتوز نوزادی از لبنیات غیرپاستوریزه</td><td>آمپی‌سیلین (± جنتامایسین)؛ مقاوم ذاتی به تمام سفالوسپورین‌ها!</td></tr>
</tbody></table></div>
<div class="callout"><span class="box-title">💡 بیشتر بدانید: تمایز طلایی نوکاردیا و اکتینومایسس</span><div>هر دو باسیل‌های گرم‌مثبت رشته‌ای منشعب هستند، اما <strong><em>Nocardia</em></strong> به‌طور کامل <strong>هوازی، کاتالاز مثبت و اسید-فست ضعیف</strong> است (درمان انتخابی: کوتریموکسازول / <bdi dir="ltr">TMP-SMX</bdi>) و در افراد دچار نقص ایمنی سلولی آبسهٔ ریوی و مغزی ایجاد می‌کند؛ در مقابل <strong><em>Actinomyces israelii</em></strong> <strong>بی‌هوازی، کاتالاز منفی و غیراسید-فست</strong> است که دانه‌های زرد گوگردی ساخته و درمان آن <strong>پنی‌سیلین G</strong> است.</div></div>
""",
        }
    ],
    15: [
        {
            "id": "ch15-deep-review",
            "titleFa": "مرور بالینی، پاتوژنز مولکولی و تشخیص آزمایشگاهی ویبریو، کمپیلوباکتر و هلیکوباکتر",
            "titleEn": "Molecular Pathogenesis, Clinical Spectrum & Diagnostics of Vibrio, Campylobacter & Helicobacter",
            "html": """
<p class="bi-block"><span class="lang-fa">باسیل‌های گرم‌منفی خمیده و مارپیچی همگی <strong>اکسیداز مثبت</strong> و متحرک هستند اما از نظر نیازهای رشدی، دمای بهینه، مکانیسم اسهال و عوارض ایمونولوژیک تفاوت‌های تعیین‌کننده‌ای دارند:</span></p>
<div class="atlas-table-wrap"><table class="atlas-table">
<thead><tr><th>ویژگی</th><th><em>Vibrio cholerae</em></th><th><em>Vibrio parahaemolyticus / vulnificus</em></th><th><em>Campylobacter jejuni</em></th><th><em>Helicobacter pylori</em></th></tr></thead>
<tbody>
<tr><td><strong>مورفولوژی و حرکت</strong></td><td>کاماشکل با یک فلاژل قطبی (حرکت تیرمانند)</td><td>خمیده و نمک‌دوست (<bdi dir="ltr">Halophilic</bdi>)</td><td>شکل S یا بال مرغان دریایی (<bdi dir="ltr">Gull-wing</bdi>)؛ فلاژل قطبی</td><td>مارپیچی با چند فلاژل قطبی غلاف‌دار (حرکت چوب‌پنبه‌بازکن)</td></tr>
<tr><td><strong>شرایط کشت و بیوشیمی</strong></td><td>آگار <bdi dir="ltr">TCBS</bdi> کلنی <strong>زرد</strong> (تخمیر ساکارز)؛ رشد در محیط قلیایی (<bdi dir="ltr">pH 8.5–9</bdi>)؛ حساس به اسید معده</td><td>آگار <bdi dir="ltr">TCBS</bdi> کلنی <strong>سبز</strong> (عدم تخمیر ساکارز)؛ نیازمند <bdi dir="ltr">NaCl</bdi></td><td>میکروآئروفیل؛ رشد اختصاصی در <strong>۴۲°C</strong> روی آگار اسکایرو یا کمپی؛ هیدرولیز هیپورات (+)</td><td>میکروآئروفیل؛ <strong>اوره‌آز بسیار قوی (+)</strong>، کاتالاز (+) و اکسیداز (+)</td></tr>
<tr><td><strong>مکانیسم پاتوژنز</strong></td><td>سم وبا (<bdi dir="ltr">AB5</bdi>؛ اتصال به <bdi dir="ltr">GM1</bdi>) ← فعال‌سازی دائمی <bdi dir="ltr">Gs</bdi> ← افزایش شدید <bdi dir="ltr">cAMP</bdi> ← ترشح آب و کلر</td><td>همولیزین کاناگاوا (در پاراهمولیتیکوس)؛ کپسول و تهاجم سریع (در ولنیفیکوس)</td><td>تهاجم به مخاط ژژنوم و ایلئوم؛ شباهت مولکولی <bdi dir="ltr">LOS</bdi> با گانگلیوزید اعصاب محیطی</td><td>اوره‌آز (خنثی‌سازی اسید با آمونیاک)، سم <bdi dir="ltr">VacA</bdi> (واکوئل‌سازی) و <bdi dir="ltr">CagA</bdi> (تزریق با T4SS ← ریسک سرطان)</td></tr>
<tr><td><strong>تظاهر بالینی شاخص</strong></td><td>اسهال آب‌برنجی حجیم (تا ۲۰ لیتر در روز)، بدون تب و بدون گلبول سفید در مدفوع؛ بیوتیپ <strong>ال‌تور</strong> مقاوم‌تر و ناقلین بیشتر</td><td>گاستروانتریت از صدف خام (پارا)؛ سلولیت نکروزان بولوز و سپسیس کشنده در سیروز/هموکروماتوز (ولنیفیکوس)</td><td>شایع‌ترین عامل اسهال باکتریایی (اسهال خونی از مرغ نیم‌پز)؛ عارضه: <strong>سندرم گیلن-باره</strong> و آرتریت واکنشی</td><td>گاستریت مزمن آنتروم، زخم دئودنوم (>۹۰٪) و معده، آدنوکارسینوم معده و <strong>لنفوم MALT</strong> (قابل پسرفت با ریشه‌کنی!)</td></tr>
<tr><td><strong>درمان انتخابی</strong></td><td>اولویت مطلق: <strong>جایگزینی آب و الکترولیت (ORS)</strong>؛ در موارد شدید: داکسی‌سایکلین یا آزیترومایسین</td><td>حمایتی (پارا)؛ داکسی‌سایکلین + سفتازیدیم (ولنیفیکوس)</td><td>اغلب خودبه‌خود محدود؛ موارد شدید: <strong>آزیترومایسین</strong> (مقاومت بالا به فلوروکینولون‌ها)</td><td>رژیم چهارگانهٔ بیسموت (<bdi dir="ltr">PPI</bdi> + بیسموت + تتراسایکلین + مترونیدازول به مدت ۱۴ روز)</td></tr>
</tbody></table></div>
""",
        }
    ],
    16: [
        {
            "id": "ch16-deep-review",
            "titleFa": "مرور جامع بالینی و مقاومت دارویی باسیل‌های گرم‌منفی غیرتخمیری",
            "titleEn": "Clinical Syndromes & Multidrug Resistance in Non-Fermenting Gram-Negative Bacilli",
            "html": """
<p class="bi-block"><span class="lang-fa">باسیل‌های گرم‌منفی غیرتخمیری (عدم تخمیر قندها در محیط <bdi dir="ltr">TSI</bdi> به‌صورت <bdi dir="ltr">K/K</bdi>) از مهم‌ترین پاتوژن‌های فرصت‌طلب و بیمارستانی در بخش‌های مراقبت ویژه (<bdi dir="ltr">ICU</bdi>) و بیماران دچار نقص ایمنی یا فیبروز کیستیک هستند:</span></p>
<ul class="med-list">
<li><strong><em>Pseudomonas aeruginosa</em>:</strong> هوازی اجباری، <strong>اکسیداز مثبت</strong>، متحرک، رشد در <strong>۴۲°C</strong>، بوی شبیه انگور یا تورتیلا و تولید پیگمان‌های <strong>پیوسیانین</strong> (آبی-سبز، تولیدکنندهٔ <bdi dir="ltr">ROS</bdi>) و <strong>پیووردین</strong> (فلورسنت زرد-سبز). مهم‌ترین عوامل ویرولانس شامل <strong>اگزوتوکسین A</strong> (مهار <bdi dir="ltr">EF-2</bdi> دقیقاً مشابه سم دیفتری)، الاستاز، فسفولیپاز C و کپسول آلژینات (تشکیل بیوفیلم موکوئیدی در ریهٔ بیماران فیبروز کیستیک) است. طیف بالینی آن شامل <strong>اکتیما گانگرنوزوم</strong> (نکروز عروقی پوستی در نوتروپنی)، <strong>اوتیت خارجی بدخیم</strong> (در سالمندان دیابتی)، پنومونی ونتیلاتور (<bdi dir="ltr">VAP</bdi>)، عفونت زخم سوختگی، فولیکولیت جکوزی و کراتیت لنز تماسی است. آنتی‌بیوتیک‌های ضدسودوموناس شامل پیپراسیلین-تازوباکتام، سفتازیدیم، سفپیم، مروپنم/ایمی‌پنم، آزترئونام، سیپروفلوکساسین و آمینوگلیکوزیدها هستند (ارتاپنم بر سودوموناس بی‌اثر است!).</li>
<li><strong><em>Acinetobacter baumannii</em>:</strong> کوکوباسیل گرم‌منفی <strong>اکسیداز منفی</strong>، کاتالاز مثبت و <strong>بی‌حرکت</strong> که به دلیل مقاومت فوق‌العاده به خشکی و ضدعفونی‌کننده‌ها روی تجهیزات تنفسی <bdi dir="ltr">ICU</bdi> پایدار مانده و عامل مهم <bdi dir="ltr">VAP</bdi>، باکتریمی کاتتر و عفونت زخم‌های جنگی با مقاومت گسترده (<bdi dir="ltr">CRAB / XDR</bdi>) است.</li>
<li><strong><em>Burkholderia cepacia</em> و <em>Burkholderia pseudomallei</em>:</strong> اکسیداز مثبت؛ <em>B. cepacia</em> موجب پنومونی برق‌آسا و سپسیس («سندرم سپاسیا») در بیماران <strong>فیبروز کیستیک <bdi dir="ltr">(CF)</bdi></strong> و بیماری گرانولوماتوز مزمن <bdi dir="ltr">(CGD)</bdi> شده و به‌طور ذاتی به پلی‌میکسین و آمینوگلیکوزید مقاوم است. <em>B. pseudomallei</em> عامل بیماری <strong>ملیوئیدوزیس</strong> (با رنگ‌آمیزی دوقطبی و آبسه‌های متعدد ریوی و احشایی در مناطق گرمسیری) است.</li>
<li><strong><em>Stenotrophomonas maltophilia</em>:</strong> باسیل گرم‌منفی متحرک و <strong>اکسیداز منفی</strong> که دارای متالوبتالاکتاماز کروموزومی (<bdi dir="ltr">L1</bdi>) بوده و <strong>ذاتاً به تمام کارباپنم‌ها (ایمی‌پنم و مروپنم) مقاوم</strong> است؛ بنابراین اغلب پس از درمان طولانی با کارباپنم‌ها ظاهر می‌شود و داروی انتخابی آن <strong>کوتریموکسازول (<bdi dir="ltr">TMP-SMX</bdi>)</strong> است.</li>
</ul>
""",
        }
    ],
    17: [
        {
            "id": "ch17-deep-review",
            "titleFa": "مقایسهٔ جامع بالینی، محیط‌های کشت و درمان باسیل‌های گرم‌منفی سخت‌رشد",
            "titleEn": "Comprehensive Review of Fastidious Gram-Negative Bacilli",
            "html": """
<div class="atlas-table-wrap"><table class="atlas-table">
<thead><tr><th>پاتوژن</th><th>نیاز رشدی / محیط کشت اختصاصی</th><th>ویژگی کلیدی پاتوژنز و انتقال</th><th>تابلوی بالینی شاخص</th><th>درمان و پیشگیری</th></tr></thead>
<tbody>
<tr><td><strong><em>Haemophilus influenzae</em></strong></td><td>نیازمند فاکتور <strong>X (همین)</strong> و <strong>V (NAD)</strong> ← <strong>شکلات آگار</strong>؛ پدیدهٔ اقمار کنار <em>S. aureus</em> روی بلاد آگار</td><td>کپسول <strong><bdi dir="ltr">PRP</bdi></strong> در تیپ b (عامل تهاجمی) + پروتئاز <bdi dir="ltr">IgA1</bdi>؛ سویه‌های بدون کپسول عامل عفونت مخاطی</td><td><strong>اپی‌گلوتیت حاد</strong> (علامت انگشت شست در گرافی، آبریزش دهان)، مننژیت، سلولیت صورت (تیپ b)؛ اوتیت، سینوزیت و تشدید COPD (بدون کپسول)</td><td>سفتریاکسون (عفونت تهاجمی)؛ کوآموکسی‌کلاو (مخاطی)؛ پروفیلاکسی تماس: ریفامپین؛ <strong>واکسن کونژوگهٔ Hib</strong></td></tr>
<tr><td><strong><em>Haemophilus ducreyi</em></strong></td><td>فقط نیازمند فاکتور <strong>X</strong> (عدم نیاز به V)؛ رنگ‌آمیزی «دستهٔ ماهی» (<bdi dir="ltr">School of fish</bdi>)</td><td>انتقال جنسی (<bdi dir="ltr">STI</bdi>)</td><td><strong>شانکروئید</strong>: زخم تناسلی <strong>دردناک</strong>، نرم، با کف چرکی و لنفادنوپاتی دردناک (افتراق از شانکر بی‌درد سیفلیس!)</td><td>آزیترومایسین تک‌دوز یا سفتریاکسون عضلانی</td></tr>
<tr><td><strong><em>Bordetella pertussis</em></strong></td><td>محیط <strong>بوردت-ژانگو</strong> (سیب‌زمینی-خون-گلیسرول) یا <strong>ریگان-لو</strong> (ذغال‌دار)</td><td><strong>سم پرتوسیس</strong>: مهار زیرواحد <bdi dir="ltr">Gi</bdi> ← افزایش <bdi dir="ltr">cAMP</bdi> ← <strong>لنفوسیتوز شدید</strong> (مهار خروج لنفوسیت از خون!)؛ سیتوتوکسین تراشه‌ای</td><td><strong>سیاه‌سرفه</strong> در ۳ فاز: ۱) کاتارال (۱–۲ هفته، مسری‌ترین و بهترین زمان درمان)، ۲) حمله‌ای (سرفه‌های پیاپی با دم صدادار «هوپ» و استفراغ)، ۳) نقاهت</td><td><strong>ماکرولیدها (آزیترومایسین)</strong> جهت کاهش انتقال؛ واکسن بدون سلول <bdi dir="ltr">DTaP / Tdap</bdi></td></tr>
<tr><td><strong><em>Brucella</em> spp.</strong></td><td>کشت خون دو‌فازی <strong>کاستاندا</strong> (تا ۴–۶ هفته)؛ هوازی، اوره‌آز+، اکسیداز+</td><td>داخل‌سلولی اختیاری ماکروفاژها (بقا در رتیکولواندوتلیال)؛ انتقال از شیر/پنیر غیرپاستوریزه (<em>B. melitensis</em> شدیدترین؛ <em>B. abortus</em> گاو)</td><td><strong>تب مالت (بروسلوز)</strong>: تب موجی، تعریق شبانه بدبو، هپاتواسپلنومگالی، ساکروایلئیت و استئومیلیت مهره‌ها؛ تشخیص سرولوژیک با <strong>تست رایت، 2ME و کومبس-رایت</strong></td><td><strong>داکسی‌سایکلین + ریفامپین</strong> (یا جنتامایسین) به مدت حداقل ۶ هفته؛ پاستوریزاسیون لبنیات</td></tr>
<tr><td><strong><em>Francisella tularensis</em></strong></td><td>نیازمند <strong>سیستئین</strong> (محیط <bdi dir="ltr">BCYE</bdi>)؛ بسیار خطرناک در کشت (خطر عفونت آزمایشگاهی!)</td><td>دوز عفونی فوق‌العاده پایین (۱۰–۵۰ باکتری؛ عامل بیوتروریسم)؛ انتقال از کنهٔ درماسنتور یا تماس با خرگوش وحشی</td><td><strong>تولارمی</strong> (فرم شایع: اولسروگلندولار شامل زخم پوستی + لنفادنوپاتی منطقه‌ای؛ فرم‌های چشمی و ریوی)</td><td><strong>استرپتومایسین</strong> یا جنتامایسین (خط اول)؛ داکسی‌سایکلین در موارد خفیف</td></tr>
<tr><td><strong><em>Pasteurella multocida</em></strong></td><td>رشد روی بلاد آگار ولی <strong>عدم رشد روی مک‌کانکی</strong>؛ رنگ دوقطبی؛ اندول+، کاتالاز+، اکسیداز+</td><td>فلور طبیعی دهان گربه و سگ ← تلقیح مستقیم با گزش یا خراش</td><td><strong>سلولیت بسیار سریع (ظرف کمتر از ۲۴ ساعت)</strong> همراه با درد، تورم شدید و خطر استئومیلیت در محل گزش</td><td><strong>آموکسی‌سیلین-کلاوولانات (کوآموکسی‌کلاو)</strong>؛ هرگز از وانکومایسین یا کلیندامایسین تنها استفاده نشود!</td></tr>
<tr><td><strong><em>Legionella pneumophila</em></strong></td><td>رنگ‌آمیزی گرم بسیار ضعیف (نیاز به رنگ نقرهٔ دیترله)؛ رشد اختصاصی روی <strong>آگار BCYE</strong> (ذغال+آهن+سیستئین)</td><td>داخل‌سلولی اختیاری آمیب‌های آب و ماکروفاژ آلوئولی؛ استنشاق آئروسل آب کولر/برج خنک‌کننده (<strong>بدون انتقال فردبه‌فرد!</strong>)</td><td>۱) <strong>بیماری لژیونر</strong>: پنومونی آتیپیک شدید + <strong>هیپوناترمی</strong> + اسهال + گیجی + تب بالا با برادی‌کاردی نسبی؛ ۲) <strong>تب پونتیاک</strong> (شبه آنفلوانزا، بدون پنومونی)</td><td>تشخیص سریع: <strong>آنتی‌ژن ادراری سروگروپ ۱</strong>؛ درمان: <strong>آزیترومایسین یا لووفلوکساسین</strong></td></tr>
</tbody></table></div>
""",
        }
    ],
    18: [
        {
            "id": "ch18-deep-review",
            "titleFa": "ساختار دیواره، پاتوژنز ایمونولوژیک سل، جذام و طبقه‌بندی رانیون (NTM)",
            "titleEn": "Cell Wall, Immunopathogenesis of TB, Leprosy & Runyon Classification of NTM",
            "html": """
<p class="bi-block"><span class="lang-fa">مایکوباکتریوم‌ها باسیل‌های هوازی اجباری، بی‌حرکت، غیراسپوردار و <strong>اسید-فست <bdi dir="ltr">(Acid-Fast)</bdi></strong> هستند که بیش از ۶۰ درصد وزن خشک دیوارهٔ آن‌ها را لیپیدها و به‌ویژه <strong>اسید مایکولیک <bdi dir="ltr">(Mycolic Acid)</bdi></strong> تشکیل می‌دهد. این دیوارهٔ مومی‌شکل سبب رشد بسیار کند (زمان نسل ۱۸ تا ۲۴ ساعت)، مقاومت به رنگ‌آمیزی گرم، مقاومت به اسید-الکل در رنگ‌آمیزی <strong>زیل-نلسون <bdi dir="ltr">(Ziehl-Neelsen)</bdi></strong> و <strong>اورامین-رودامین</strong>، و مقاومت به خشک‌شدن و بسیاری از ضدعفونی‌کننده‌ها می‌گردد.</span></p>
<h4 class="sec-subhead">۱. عوامل ویرولانس، پاتوژنز سل اولیه و ثانویه و واکنش PPD</h4>
<ul class="med-list">
<li><strong>عوامل کلیدی ویرولانس:</strong> <strong>فاکتور طنابی <bdi dir="ltr">(Cord Factor / Trehalose Dimycolate)</bdi></strong> موجب رشد طنابی‌شکل، مهار مهاجرت لکوسیت‌ها، تحریک ترشح <bdi dir="ltr">TNF-α</bdi> (کاشکسی و تب) و تشکیل گرانولوم می‌شود؛ <strong>سولفاتیدها</strong> و <strong><bdi dir="ltr">ManLAM</bdi></strong> از ادغام فاگوزوم با لیزوزوم جلوگیری کرده و بقای باکتری در ماکروفاژ را ممکن می‌سازند.</li>
<li><strong>سل اولیه در برابر ثانویه:</strong> در <strong>سل اولیه</strong>، کانون عفونی (کانون گون) در لوب میانی یا تحتانی ریه همراه با درگیری غدد لنفاوی ناف ریه (<strong>کمپلکس گون</strong>) تشکیل شده و معمولاً کلسیفیه (کمپلکس رانکه) و نهفته می‌شود. در <strong>سل ثانویه (فعال‌شدن مجدد)</strong> به‌ویژه با افت ایمنی یا مصرف مهارکننده‌های <bdi dir="ltr">TNF-α</bdi> (اینفلیکسیماب)، باکتری در <strong>قلهٔ ریه <bdi dir="ltr">(Apex)</bdi></strong> به‌دلیل فشار بالای اکسیژن تکثیر یافته و <strong>حفرهٔ نکروتیک کازئوز</strong> ایجاد می‌کند. انتشار خونی منجر به <strong>سل ارزنی <bdi dir="ltr">(Miliary TB)</bdi></strong> و درگیری مهره‌ها منجر به <strong>بیماری پات <bdi dir="ltr">(Pott Disease)</bdi></strong> می‌گردد.</li>
<li><strong>تست توبرکولین <bdi dir="ltr">(PPD / Mantoux)</bdi> و <bdi dir="ltr">IGRA</bdi>:</strong> <bdi dir="ltr">PPD</bdi> یک واکنش <strong>افزایش حساسیت تأخیری تیپ IV</strong> (قرائت سفتی/اندوراسیون پس از ۴۸ تا ۷۲ ساعت) است که آستانهٔ مثبت‌شدن آن ≥۵ میلی‌متر (HIV، تماس نزدیک، مصرف مهارکننده TNF)، ≥۱۰ میلی‌متر (کادر درمان، مهاجران مناطق اندمیک، دیابت) و ≥۱۵ میلی‌متر (افراد سالم بدون ریسک‌فاکتور) است. تست خونی <strong><bdi dir="ltr">IGRA (QuantiFERON-TB)</bdi></strong> میزان <bdi dir="ltr">IFN-γ</bdi> را اندازه‌گیری کرده و برخلاف <bdi dir="ltr">PPD</bdi> با واکسن <bdi dir="ltr">BCG</bdi> مثبت کاذب نمی‌دهد!</li>
<li><strong>تشخیص و درمان <bdi dir="ltr">(RIPE)</bdi>:</strong> محیط کشت <strong>لوونشتاین-جنسن <bdi dir="ltr">(LJ)</bdi></strong> (حاوی تخم‌مرغ و مالاشیت سبز؛ رشد در ۳ تا ۶ هفته)، محیط مایع <bdi dir="ltr">MGIT</bdi> و تست مولکولی سریع <strong><bdi dir="ltr">GeneXpert MTB/RIF</bdi></strong> (تشخیص هم‌زمان سل و جهش <em>rpoB</em> مقاومت به ریفامپین ظرف ۲ ساعت). رژیم استاندارد ۶ماهه: ۲ ماه <strong>ریفامپین + ایزونیازید (+ ویتامین B6 برای پیشگیری از نوروپاتی) + پیرازینامید + اتامبوتول (خطر نوریت اپتیک)</strong> و سپس ۴ ماه ریفامپین + ایزونیازید.</li>
</ul>
<h4 class="sec-subhead">۲. مقایسهٔ جذام توبرکولوئید و لپروماتوز + مایکوباکتریوم‌های غیرسلی (طبقه‌بندی رانیون)</h4>
<div class="atlas-table-wrap"><table class="atlas-table">
<thead><tr><th>ویژگی</th><th>جذام توبرکولوئید <bdi dir="ltr">(TT / Paucibacillary)</bdi></th><th>جذام لپروماتوز <bdi dir="ltr">(LL / Multibacillary)</bdi></th></tr></thead>
<tbody>
<tr><td><strong>پاسخ ایمنی غالب</strong></td><td>پاسخ قوی <strong><bdi dir="ltr">Th1</bdi></strong> (ترشح <bdi dir="ltr">IL-2, IFN-γ</bdi>) ← مهار شدید باسیل‌ها</td><td>پاسخ غالب <strong><bdi dir="ltr">Th2</bdi></strong> (آنتی‌بادی ناکارآمد و آنرژی سلولی) ← تکثیر بی‌مهار</td></tr>
<tr><td><strong>ضایعات بالینی و تست لپرومین</strong></td><td>تعداد کم پلاک هیپوپیگمانتهٔ بی‌حس با حاشیهٔ مشخص؛ <strong>تست لپرومین مثبت</strong></td><td>ندول‌های منتشر متقارن، ریزش ابرو، <strong>چهرهٔ شیری <bdi dir="ltr">(Leonine facies)</bdi></strong>، تخریب تیغهٔ بینی، باسیل فراوان؛ <strong>تست لپرومین منفی</strong></td></tr>
<tr><td><strong>درمان چنددارویی (WHO)</strong></td><td>داپسون + ریفامپین (۶ ماه)</td><td>داپسون + ریفامپین + <strong>کلوفازیمین</strong> (۱۲ تا ۲۴ ماه)</td></tr>
</tbody></table></div>
<div class="callout"><span class="box-title">💡 طبقه‌بندی رانیون مایکوباکتریوم‌های غیرسلی (NTM)</span><div>۱) <strong>فتوکروموژن‌ها (تولید پیگمان زرد در نور):</strong> <em>M. kansasii</em> (بیماری ریوی شبیه سل) و <em>M. marinum</em> (گرانولوم استخر و آکواریوم در دست)؛ ۲) <strong>اسکوتوکروموژن‌ها (پیگمان در تاریکی و نور):</strong> <em>M. scrofulaceum</em> (لنفادنیت گردنی کودکان)؛ ۳) <strong>غیرفتوکروموژن‌ها:</strong> کمپلکس <strong><em>M. avium-intracellulare (MAC)</em></strong> (عفونت منتشر در بیماران AIDS با <bdi dir="ltr">CD4 &lt; 50</bdi>؛ درمان: کلاریترومایسین + اتامبوتول ± ریفابوتین)؛ ۴) <strong>رشد سریع‌ها (&lt;۷ روز):</strong> <em>M. fortuitum</em> و <em>M. abscessus</em> (عفونت زخم، پروتز و جراحی زیبایی).</div></div>
""",
        }
    ],
    19: [
        {
            "id": "ch19-deep-review",
            "titleFa": "جزئیات کامل سرووارهای کلامیدیا تراکوماتیس، تشخیص آزمایشگاهی و درمان",
            "titleEn": "Serovars of Chlamydia trachomatis, Diagnostics & Therapeutic Protocols",
            "html": """
<p class="bi-block"><span class="lang-fa">خانوادهٔ <strong>کلامیدیاسه <bdi dir="ltr">(Chlamydiaceae)</bdi></strong> شامل باکتری‌های <strong>انگل اجباری داخل‌سلولی</strong> هستند که به دلیل ناتوانی در سنتز <bdi dir="ltr">ATP</bdi> (انگل انرژی) صرفاً درون سلول زنده تکثیر می‌یابند و به دلیل فقدان اسید مورامیک کلاسیک در دیواره (به‌جای آن غشای خارجی غنی از پیوندهای دی‌سولفیدی دارند)، <strong>به‌طور ذاتی به بتالاکتام‌ها مقاوم</strong> هستند و با رنگ‌آمیزی گرم دیده نمی‌شوند.</span></p>
<div class="atlas-table-wrap"><table class="atlas-table">
<thead><tr><th>گونه / سرووار</th><th>بیماری‌های بالینی شاخص</th><th>ویژگی انکلوزیون و تشخیص</th><th>درمان انتخابی</th></tr></thead>
<tbody>
<tr><td><strong><em>C. trachomatis</em> (سرووارهای A, B, Ba, C)</strong></td><td><strong>تراخم</strong> (کونژونکتیویت فولیکولار مزمن ← اسکار پلک، برگشت مژه و مهم‌ترین عامل کوری عفونی قابل پیشگیری)</td><td>انکلوزیون سیتوپلاسمی حاوی <strong>گلیکوژن (رنگ‌آمیزی ید مثبت)</strong>؛ کشت در سلول‌های McCoy</td><td>آزیترومایسین خوراکی تک‌دوز (استراتژی <bdi dir="ltr">SAFE</bdi>)</td></tr>
<tr><td><strong><em>C. trachomatis</em> (سرووارهای D–K)</strong></td><td>شایع‌ترین <bdi dir="ltr">STI</bdi> باکتریایی؛ اورتریت غیرگنوکوکی، سرویسیت، PID، سندرم <strong>آرتریت واکنشی (رایتر)</strong>، کونژونکتیویت انکلوزیونی و <strong>پنومونی نوزادان</strong> (سرفهٔ استاکاتو بدون تب + ائوزینوفیلی)</td><td>استاندارد طلایی: <strong><bdi dir="ltr">NAAT (PCR)</bdi></strong> روی نمونهٔ ادرار اول صبح یا سواب تناسلی</td><td><strong>داکسی‌سایکلین</strong> ۷ روز یا <strong>آزیترومایسین</strong> تک‌دوز (در بارداری و نوزاد: آزیترومایسین/اریترومایسین)</td></tr>
<tr><td><strong><em>C. trachomatis</em> (سرووارهای L1, L2, L3)</strong></td><td><strong>لنفوگرانولوم ونروم <bdi dir="ltr">(LGV)</bdi></strong>: پاپول/زخم کوچک بی‌درد و سپس <strong>لنفادنوپاتی شدید دردناک و چرکی کشالهٔ ران (بوبو با علامت شیار)</strong> و پروکتیت</td><td><bdi dir="ltr">NAAT</bdi> و سرولوژی (عیر آنتی‌بادی بالا)</td><td>داکسی‌سایکلین به مدت ۲۱ روز</td></tr>
<tr><td><strong><em>Chlamydophila pneumoniae</em></strong></td><td><strong>پنومونی آتیپیک</strong>، برونشیت و سینوزیت (انتقال فردبه‌فرد با قطرات تنفسی)</td><td>انکلوزیون <strong>فاقد گلیکوژن (ید منفی)</strong>؛ <bdi dir="ltr">PCR</bdi> یا سرولوژی <bdi dir="ltr">MIF</bdi></td><td>ماکرولیدها (آزیترومایسین) یا داکسی‌سایکلین</td></tr>
<tr><td><strong><em>Chlamydophila psittaci</em></strong></td><td><strong>پسیتاکوز (اورنیتوز)</strong>: پنومونی آتیپیک شدید + هپاتواسپلنومگالی پس از تماس با طوطی، کبوتر یا پرندگان خانگی</td><td>انکلوزیون <strong>فاقد گلیکوژن (ید منفی)</strong>؛ سرولوژی و <bdi dir="ltr">PCR</bdi></td><td>داکسی‌سایکلین (خط اول)</td></tr>
</tbody></table></div>
""",
        }
    ],
    20: [
        {
            "id": "ch20-deep-review",
            "titleFa": "مرور جامع سرولوژی سیفلیس، بیماری لایم و لپتوسپیروز برای آزمون علوم پایه",
            "titleEn": "Serology of Syphilis, Lyme Disease & Leptospirosis — High-Yield Exam Review",
            "html": """
<h4 class="sec-subhead">۱. تفسیر کامل آزمایش‌های سرولوژیک سیفلیس و سیفلیس مادرزادی</h4>
<ul class="med-list">
<li><strong>آزمون‌های غیرترپونمال (<bdi dir="ltr">VDRL</bdi> و <bdi dir="ltr">RPR</bdi>):</strong> جست‌وجوی آنتی‌بادی (رآژین) علیه <strong>کاردیولیپین</strong>؛ مناسب برای غربالگری و <strong>پایش پاسخ به درمان</strong> (پس از درمان موفق تیتر ۴ برابر کاهش یافته و منفی می‌شود). موارد <strong>مثبت کاذب بیولوژیک</strong> شامل لوپوس (<bdi dir="ltr">SLE</bdi>) و سندرم آنتی‌فسفولیپید، بارداری، جذام، مالاریا، هپاتیت و واکسیناسیون اخیر است. همچنین در تیتر بسیار بالای آنتی‌بادی (سیفلیس ثانویه) ممکن است <strong>پدیدهٔ پروزون <bdi dir="ltr">(Prozone)</bdi></strong> موجب منفی کاذب شود که با رقیق‌سازی سرم برطرف می‌گردد.</li>
<li><strong>آزمون‌های ترپونمال (<bdi dir="ltr">FTA-ABS</bdi> و <bdi dir="ltr">TP-PA</bdi>):</strong> اختصاصیت بسیار بالا برای تأیید تشخیص؛ معمولاً <strong>تا پایان عمر مثبت باقی می‌مانند</strong> و برای پیگیری پاسخ درمانی یا افتراق عفونت مجدد مناسب نیستند.</li>
<li><strong>سیفلیس مادرزادی (انتقال جفتی پس از سه‌ماههٔ اول):</strong> در فرم زودرس موجب رینیت خون‌آلود (<bdi dir="ltr">Snuffles</bdi>)، راش کف دست و پا و هپاتواسپلنومگالی، و در فرم دیررس موجب <strong>تریاد هاچینسون</strong> (دندان‌های ثنایای شیاردار هاچینسون، کراتیت بینابینی و ناشنوایی عصب هشتم)، <strong>بینی زین‌اسبی <bdi dir="ltr">(Saddle nose)</bdi></strong> و <strong>ساق پای شمشیری <bdi dir="ltr">(Saber shins)</bdi></strong> می‌گردد.</li>
<li><strong>درمان و واکنش یاریش-هرکسهایمر:</strong> داروی انتخابی در تمامی مراحل (حتی در بارداری — در صورت آلرژی، حساسیت‌زدایی انجام می‌شود!) <strong>پنی‌سیلین G بنزاتین</strong> (و پنی‌سیلین G کریستال وریدی در نوروسیفلیس) است. ۲ تا ۲۴ ساعت پس از تزریق ممکن است به‌علت لیز ناگهانی اسپیروکت‌ها و آزادسازی لیپوپروتئین‌ها، <strong>واکنش یاریش-هرکسهایمر</strong> (تب، لرز، میالژی و افت فشار گذرا) رخ دهد که آلرژی دارویی نیست و با درمان حمایتی (تب‌بر) کنترل می‌شود.</li>
</ul>
<div class="callout"><span class="box-title">💡 بیشتر بدانید: نکات کلیدی بیماری لایم و لپتوسپیروز</span><div>در بیماری لایم (<em>Borrelia burgdorferi</em>، ناقل کنهٔ سخت <em>Ixodes</em>)، مشاهدهٔ راش کلاسیک <strong>اریتم میگرانس</strong> برای شروع فوری درمان (داکسی‌سایکلین؛ و در بارداری یا کودکان زیر ۸ سال: آموکسی‌سیلین) کافی است و نیازی به انتظار برای سرولوژی نیست؛ در مرحلهٔ دوم <strong>فلج دوطرفهٔ عصب فاسیال (بل)</strong> و بلوک دهلیزی-بطنی قلب رخ می‌دهد. در لپتوسپیروز (<em>Leptospira interrogans</em>)، در هفتهٔ اول باکتری از <strong>خون و CSF</strong> و از هفتهٔ دوم به بعد از <strong>ادرار</strong> جدا می‌شود.</div></div>
""",
        }
    ],
    21: [
        {
            "id": "ch21-deep-review",
            "titleFa": "مرور تکمیلی بالینی، تشخیصی و درمانی مایکوپلاسما و اوره‌آپلاسما",
            "titleEn": "Expanded Clinical, Diagnostic & Therapeutic Review of Mycoplasma & Ureaplasma",
            "html": """
<p class="bi-block"><span class="lang-fa">مایکوپلاسماها کوچک‌ترین ارگانیسم‌های آزادزی (قادر به رشد در محیط کشت بدون سلول) با کوچک‌ترین ژنوم باکتریایی هستند. فقدان کامل دیوارهٔ سلولی و پیش‌سازهای پپتیدوگلیکان دو پیامد حیاتی دارد: ۱) <strong>پلی‌مورفیسم شدید و عدم رنگ‌پذیری با رنگ‌آمیزی گرم</strong>، ۲) <strong>مقاومت ذاتی کامل به تمام آنتی‌بیوتیک‌های مهارکنندهٔ دیواره</strong> (پنی‌سیلین‌ها، سفالوسپورین‌ها، کارباپنم‌ها و ونکومایسین). استحکام اسمزی غشای سه‌لایهٔ آن‌ها به وجود <strong>استرول (کلسترول)</strong> وابسته است که از محیط کشت یا میزبان جذب می‌شود؛ بنابراین به پلی‌ان‌ها (مثل آمفوتریسین B) و دترجنت‌ها حساس‌اند.</span></p>
<ul class="med-list">
<li><strong>پاتوژنز و تظاهرات ریوی و خارج‌ریوی <em>Mycoplasma pneumoniae</em>:</strong> با اتصال <strong>پروتئین چسبندهٔ P1</strong> به گیرنده‌های اسید سیالیک اپی‌تلیوم تنفسی، موجب فلج مژک‌ها (سیلیوستاز) و تخریب سلول‌های مژک‌دار می‌شود. شایع‌ترین عامل <strong>پنومونی آتیپیک (پنومونی سرپایی / <bdi dir="ltr">Walking Pneumonia</bdi>)</strong> در نوجوانان، سربازخانه‌ها و خوابگاه‌هاست که در آن گرافی قفسهٔ سینه (انفیلتراسیون بینابینی منتشر) بسیار بدتر از علائم خفیف بالینی است. تظاهرات خارج‌ریوی کلیدی شامل <strong>میرنژیت بولوز</strong> (تاول روی پردهٔ صماخ)، <strong>کم‌خونی همولیتیک اتوایمیون سرد</strong> (توسط آنتی‌بادی‌های <bdi dir="ltr">IgM</bdi> ضد آنتی‌ژن I گلبول قرمز)، <strong>اریتم مولتی‌فرم / سندرم استیونس-جانسون</strong> و مننگوآنسفالیت است.</li>
<li><strong>تشخیص و کشت:</strong> رشد کند (۱ تا ۳ هفته) روی محیط آگار غنی‌شدهٔ <strong>ایتون <bdi dir="ltr">(Eaton Agar)</bdi></strong> حاوی کلسترول و سرم اسب با تشکیل کلنی کلاسیک <strong>تخم‌مرغ نیمرو <bdi dir="ltr">(Fried-egg)</bdi></strong> (البته <em>M. pneumoniae</em> اغلب کلنی توت‌شکل ایجاد می‌کند). در عمل بالینی از <strong><bdi dir="ltr">PCR</bdi></strong> و بررسی تیتر <strong>آگلوتینین‌های سرد</strong> (<bdi dir="ltr">IgM</bdi> در دمای ۴°C) استفاده می‌شود.</li>
<li><strong>سایر گونه‌های مهم:</strong> <strong><em>Ureaplasma urealyticum</em></strong> (دارای آنزیم <strong>اوره‌آز</strong> و کلنی‌های بسیار ریز T-strain) عامل مهم اورتریت غیرگنوکوکی، کوریوآمنیونیت و سنگ‌های ادراری منیزیم-آمونیوم فسفات است؛ <em>Mycoplasma genitalium</em> عامل مهم اورتریت مقاوم و <bdi dir="ltr">PID</bdi>، و <em>Mycoplasma hominis</em> عامل تب پس از زایمان و پیلونفریت است. درمان انتخابی این خانواده <strong>ماکرولیدها (آزیترومایسین)، داکسی‌سایکلین یا فلوروکینولون‌های تنفسی</strong> است (توجه: <em>M. hominis</em> به‌طور ذاتی به ماکرولیدها مقاوم و به کلیندامایسین/داکسی‌سایکلین حساس است!).</li>
</ul>
""",
        }
    ],
    22: [
        {
            "id": "ch22-deep-review",
            "titleFa": "مرور جامع بالینی و افتراقی ریکتزیا، کوکسیلا بورنتی، ارلیشیا، آناپلاسما و بارتونلا",
            "titleEn": "Expanded Clinical & Differential Review of Rickettsia, Coxiella, Ehrlichia & Bartonella",
            "html": """
<p class="bi-block"><span class="lang-fa">اعضای راستهٔ ریکتزیالس باکتری‌های گرم‌منفی بسیار کوچک و <strong>انگل اجباری داخل‌سلولی</strong> هستند که با رنگ‌آمیزی گرم به‌خوبی دیده نمی‌شوند و برای مشاهدهٔ آن‌ها از <strong>رنگ‌آمیزی گیمسا یا خیمنز <bdi dir="ltr">(Gimenez)</bdi></strong> استفاده می‌شود. تفاوت محل تکثیر داخل‌سلولی، الگوی راش پوستی، نوع ناقل و واکنش وایل-فلیکس از کلیدی‌ترین سؤالات آزمون علوم پایه است:</span></p>
<div class="atlas-table-wrap"><table class="atlas-table">
<thead><tr><th>گونه / بیماری</th><th>ناقل و راه انتقال</th><th>محل تکثیر داخل‌سلولی</th><th>الگوی راش و تظاهر بالینی</th><th>وایل-فلیکس و تشخیص</th></tr></thead>
<tbody>
<tr><td><strong><em>Rickettsia rickettsii</em> (تب لکه‌ای کوه‌های راکی)</strong></td><td>کنهٔ سخت <em>Dermacentor</em></td><td><strong>آزاد در سیتوپلاسم</strong> و هستهٔ سلول اندوتلیال ← واسکولیت</td><td>راش ماکولوپاپولار سپس پتشی با شروع از <strong>مچ دست و پا و کف دست/پا</strong> و گسترش مرکزی به تنه</td><td><bdi dir="ltr">OX-19 (+), OX-2 (+)</bdi>؛ استاندارد طلایی: <bdi dir="ltr">IFA</bdi> و <bdi dir="ltr">PCR</bdi> بیوپسی راش</td></tr>
<tr><td><strong><em>Rickettsia prowazekii</em> (تیفوس اپیدمیک)</strong></td><td>شپش بدن انسان (<em>Pediculus humanus</em>)</td><td>آزاد در سیتوپلاسم اندوتلیال</td><td>راش از <strong>تنه به سمت اندام‌ها</strong> (عدم درگیری کف دست و پا!)؛ فرم عود تأخیری سال‌ها بعد: <strong>بیماری بریل-زینسر</strong></td><td><bdi dir="ltr">OX-19 (+)</bdi>؛ سرولوژی <bdi dir="ltr">IFA</bdi></td></tr>
<tr><td><strong><em>Rickettsia typhi</em> (تیفوس اندمیک / موشی)</strong></td><td>کک موش (<em>Xenopsylla cheopis</em>)</td><td>آزاد در سیتوپلاسم اندوتلیال</td><td>مشابه تیفوس اپیدمیک ولی خفیف‌تر (راش مرکزی بدون درگیری کف دست و پا)</td><td><bdi dir="ltr">OX-19 (+)</bdi></td></tr>
<tr><td><strong><em>Orientia tsutsugamushi</em> (تیفوس بوته‌زار)</strong></td><td>لارو هیره / مایت (<em>Chigger</em>)</td><td>سیتوپلاسم سلول اندوتلیال</td><td>اسکار سیاه (زخم نکروتیک) در محل گزش + تب و لنفادنوپاتی</td><td><strong><bdi dir="ltr">OX-K (+)</bdi></strong> (تنها گونهٔ مثبت با OX-K!)</td></tr>
<tr><td><strong><em>Coxiella burnetii</em> (تب Q)</strong></td><td><strong>فاقد ناقل بندپا!</strong> استنشاق آئروسل جفت/ادرار/شیر گوسفند و گاو (پتانسیل بیوتروریسم)</td><td>درون <strong>فاگولیزوزوم اسیدی</strong> (فرم شبه-اسپور مقاوم به حرارت)</td><td><strong>بدون راش پوستی!</strong> پنومونی آتیپیک، هپاتیت گرانولوماتوز و <strong>اندوکاردیت مزمن با کشت خون منفی</strong></td><td><strong>وایل-فلیکس منفی</strong>؛ تشخیص با <bdi dir="ltr">IFA</bdi> فاز I (مزمن) و فاز II (حاد)</td></tr>
<tr><td><strong><em>Ehrlichia chaffeensis</em> / <em>Anaplasma</em></strong></td><td>کنه‌های <em>Amblyomma</em> و <em>Ixodes</em></td><td>درون واکوئل مونوسیت (<em>Ehrlichia</em>) یا نوتروفیل (<em>Anaplasma</em>) با تشکیل <strong>مورولا <bdi dir="ltr">(Morulae)</bdi></strong></td><td>تب، سردرد، <strong>لوکوپنی، ترومبوسیتوپنی</strong> و افزایش آنزیم کبدی (معمولاً بدون راش)</td><td>مشاهدهٔ مورولا در گسترهٔ خون محیطی و <bdi dir="ltr">PCR</bdi></td></tr>
<tr><td><strong><em>Bartonella henselae</em> و <em>B. quintana</em></strong></td><td>چنگ/گزش گربه و کک گربه (<em>henselae</em>)؛ شپش بدن (<em>quintana</em>)</td><td>داخل‌سلولی اختیاری (قابل کشت روی آگار خون‌دار!)</td><td><strong>بیماری خراش گربه</strong> (لنفادنوپاتی در ایمنی سالم) و <strong>آنژیوماتوز باسیلی</strong> (ضایعات عروقی در AIDS)؛ <em>B. quintana</em>: تب خندق</td><td>رنگ‌آمیزی نقرهٔ <strong>وارتین-استاری</strong> و <bdi dir="ltr">PCR</bdi></td></tr>
</tbody></table></div>
<div class="olumpaye-box"><span class="box-title">🎯 نکتهٔ حیاتی درمان در ریکتزیاها</span><div>در شک بالینی به تب لکه‌ای کوه‌های راکی، تیفوس، تب Q، ارلیشیوز و آناپلاسموز، درمان فوری با <strong>داکسی‌سایکلین</strong> (حتی در کودکان زیر ۸ سال!) بدون انتظار برای جواب سرولوژی آغاز می‌شود؛ زیرا تأخیر در درمان مرگ‌ومیر را به‌شدت افزایش می‌دهد. سولفونامیدها در عفونت‌های ریکتزیایی ممنوع‌اند (رشد باکتری را تشدید می‌کنند!).</div></div>
""",
        }
    ],
    23: [
        {
            "id": "ch23-deep-review",
            "titleFa": "مرور جامع بالینی، تشخیص آزمایشگاهی و اصول درمان عفونت‌های بی‌هوازی غیراسپوردار",
            "titleEn": "Clinical Clues, Diagnostics & Antimicrobial Management of Non-Spore-Forming Anaerobes",
            "html": """
<p class="bi-block"><span class="lang-fa">باکتری‌های بی‌هوازی غیراسپوردار بخش عمدهٔ فلور نرمال دهان، دستگاه گوارش، پوست و دستگاه تناسلی زنانه را تشکیل می‌دهند و در صورت تخریب سد مخاطی (جراحی، تروما، آسپیراسیون، آپاندیسیت پرفوره یا ایسکمی بافتی) موجب <strong>عفونت‌های چندمیکروبی <bdi dir="ltr">(Polymicrobial)</bdi> و تشکیل آبسه</strong> می‌شوند.</span></p>
<h4 class="sec-subhead">۱. نشانه‌های بالینی و آزمایشگاهی کلیدی شک به عفونت بی‌هوازی</h4>
<ul class="med-list">
<li><strong>بوی بسیار نامطبوع و متعفن ترشحات چرکی</strong> (ناشی از تولید اسیدهای چرب کوتاه‌زنجیر متابولیک)، وجود <strong>گاز در بافت</strong> یا بافت نکروتیک با پتانسیل اکسیداسیون-احیای پایین.</li>
<li><strong>مشاهدهٔ باکتری‌های فراوان و متنوع در رنگ‌آمیزی گرم ولی کشت هوازی منفی</strong>؛ عدم پاسخ به آمینوگلیکوزیدها (بی‌هوازی‌ها فاقد انتقال وابسته به اکسیژن برای جذب آمینوگلیکوزید هستند!).</li>
<li><strong>اصول نمونه‌گیری:</strong> استفاده از آسپیراسیون سرنگ تخلیه‌شده از هوا یا بیوپسی بافت و انتقال در لولهٔ بی‌هوازی؛ سواب معمولی از مخاط آلوده به فلور نرمال برای کشت بی‌هوازی فاقد ارزش است.</li>
</ul>
<h4 class="sec-subhead">۲. مقایسهٔ مهم‌ترین جنس‌های بی‌هوازی غیراسپوردار</h4>
<div class="atlas-table-wrap"><table class="atlas-table">
<thead><tr><th>گونهٔ باکتریایی</th><th>ویژگی گرم و شاخص</th><th>سندرم بالینی کلیدی</th><th>مقاومت و درمان انتخابی</th></tr></thead>
<tbody>
<tr><td><strong><em>Bacteroides fragilis</em></strong></td><td>باسیل گرم‌منفی پلئومورفیک، <strong>مقاوم به صفرا ۲۰٪</strong>، کپسول پلی‌ساکاریدی (عامل آبسه‌سازی) و <strong>LPS اصلاح‌شده با سمیت ضعیف</strong></td><td>شایع‌ترین بی‌هوازی جداشده از <strong>آبسه‌های داخل شکمی و لگنی</strong>، پریتونیت پس از پرفوراسیون روده و باکتریمی منشأ گوارشی</td><td>تولید <strong>بتالاکتاماز</strong> (مقاوم به پنی‌سیلین!) ← درمان: <strong>مترونیدازول</strong>، پیپراسیلین-تازوباکتام، کارباپنم‌ها یا سفوکسیتین</td></tr>
<tr><td><strong><em>Prevotella melaninogenica</em></strong></td><td>باسیل گرم‌منفی کوچک، تولید کلنی‌های با <strong>پیگمان سیاه</strong> روی آگار خون‌دار</td><td>عفونت‌های دهانی-دندانی، <strong>آبسهٔ ریه</strong> و پنومونی آسپیراسیون، عفونت‌های لگنی</td><td>بسیاری از سویه‌ها بتالاکتاماز+ ← <strong>کلیندامایسین</strong>، آمپی‌سیلین-سولباکتام یا مترونیدازول</td></tr>
<tr><td><strong><em>Fusobacterium necrophorum</em></strong></td><td>باسیل گرم‌منفی دوکی‌شکل با دو انتهای نوک‌تیز</td><td><strong>سندرم لمیر <bdi dir="ltr">(Lemierre Syndrome)</bdi></strong>: فارنژیت چرکی ← ترومبوفلبیت سپتیک ورید ژوگولار داخلی ← آمبولی‌های سپتیک ریه</td><td>آمپی‌سیلین-سولباکتام، پیپراسیلین-تازوباکتام یا مترونیدازول + بتالاکتام</td></tr>
<tr><td><strong><em>Actinomyces israelii</em></strong></td><td>باسیل گرم‌مثبت رشته‌ای منشعب، بی‌هوازی، <strong>غیراسید-فست</strong></td><td>اکتینومایکوزیس گردنی-صورتی (پس از کشیدن دندان؛ تودهٔ چوبی سفت با مجاری سینوسی حاوی <strong>دانه‌های زرد گوگردی</strong>)، شکمی و لگنی (در مصرف‌کنندگان IUD)</td><td><strong>پنی‌سیلین G</strong> یا آموکسی‌سیلین با دوز بالا و دورهٔ طولانی (۶ تا ۱۲ ماه)</td></tr>
<tr><td><strong><em>Cutibacterium acnes</em></strong></td><td>باسیل گرم‌مثبت دیفتروئیدی، فلور فولیکول مو</td><td>آکنهٔ ولگاریس، عفونت <strong>شانت مغزی-بطنی، دریچهٔ مصنوعی و پروتز شانه</strong></td><td>پنی‌سیلین، ونکومایسین یا کلیندامایسین</td></tr>
</tbody></table></div>
""",
        }
    ],
}
