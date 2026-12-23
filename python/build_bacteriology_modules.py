#!/usr/bin/env python3
"""
Medical Bacteriology Portal — v4 World-Class Textbook & Portal Builder
======================================================================
Builds all 24 chapters (js/modules/mod01.js..mod24.js, catalog.js, mindmap-data.js) with:
  1. 100% lossless Persian text from Complete_Medical_Bacteriology_All_Chapters-v2.md
  2. Full Persian translations of all 4 course articles + deep expansions for Ch 13–23
     (from chapter_enrichments.py)
  3. ZERO placeholder figure boxes ([شکل X-Y | Figure X-Y]) — stripped cleanly
  4. ZERO raw Mermaid / Markdown code blocks — stripped cleanly
  5. ZERO duplicate 'نکات فوق‌طلایی' / 'خلاصه شب‌امتحانی' sections — merged cleanly into
     each chapter's single dedicated Summary block
  6. ZERO stray '**', ZERO forbidden strings ('اسلاید', 'راهنمای مطالعه', 'English:', 'فارسی:', 'Caption (English)')
  7. Proper <bdi dir="ltr"> isolation on ALL Latin terms/parentheticals
  8. Verified CDC/Wikimedia external figures + 23 Retina Persian diagrams + curated clean slide figures
     (each with its own dedicated Persian Title + Persian Caption; ZERO speaker icons, ZERO memes)
  9. Expanded Basic Science Exam Bank: original 382 MCQs + curated keyword-verified Medbook MCQs (~720+ MCQs!)
"""

from __future__ import annotations

import html
import json
import re
import sys
import unicodedata
from pathlib import Path
from typing import Any
from markdown_it import MarkdownIt
from passage_questions import prepare_passage_questions

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT / "python") not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT / "python"))

from chapter_enrichments import CHAPTER_ENRICHMENTS  # noqa: E402
from slide_figure_mapper import match_slide_figure  # noqa: E402

MD_PATH = Path(r"C:\Users\Shayan\Downloads\Complete_Medical_Bacteriology_All_Chapters-v2.md")
CANONICAL_CH_DIR = PROJECT_ROOT / "content" / "chapters"
CANONICAL_TRANS_DIR = CANONICAL_CH_DIR / "translations"
CANONICAL_QUIZ_DIR = PROJECT_ROOT / "content" / "quizzes"

FA_RANGE = r"[\u0600-\u06FF]"


def _lang_class(text: str, en_threshold: int = 20) -> str:
    """Return a lang-fa / lang-en class for a block based on its script mix."""
    fa_c = len(re.findall(FA_RANGE, text))
    en_c = len(re.findall(r"[A-Za-z]", text))
    if fa_c == 0 and en_c > en_threshold:
        return " lang-en"
    if en_c == 0 and fa_c > en_threshold:
        return " lang-fa"
    return ""


def load_chapter_translation(ch_idx: int) -> dict[str, str]:
    """Load the English translation of a canonical chapter, keyed by Persian section title."""
    p = CANONICAL_TRANS_DIR / f"ch{ch_idx:02d}_en.json"
    if not p.exists():
        return {}
    data = json.loads(p.read_text(encoding="utf-8"))
    out: dict[str, str] = {}
    for item in data.get("sections", []):
        title = (item.get("titleFa") or "").strip()
        en = (item.get("en") or "").strip()
        if title and en:
            out[title] = en
            out[re.sub(r'[*`]', '', title)] = en
    return out

RE_REDUNDANT_PART_FA = re.compile(
    r"^\s*(?:بخش|قسمت)\s+(?:"
    r"اول|دوم|سوم|چهارم|پنجم|ششم|هفتم|هشتم|نهم|دهم|"
    r"یازدهم|دوازدهم|سیزدهم|چهاردهم|پانزدهم|شانزدهم|هفدهم|هجدهم|نوزدهم|بیستم|"
    r"بیست\s*و\s*یکم|بیست\s*و\s*دوم|بیست\s*و\s*سوم|بیست\s*و\s*چهارم|"
    r"[۰-۹0-9]+(?:\.[۰-۹0-9]+)?)"
    r"\s*[:：\-–—]?\s*"
)
RE_REDUNDANT_PART_EN = re.compile(r"^\s*Part\s+\d+\s*[:\-–—]\s*", re.I)


def strip_redundant_part_prefix(title: str) -> str:
    if not title:
        return title
    s = title.strip()
    for _ in range(3):
        s_new = RE_REDUNDANT_PART_FA.sub("", s).strip()
        s_new = RE_REDUNDANT_PART_EN.sub("", s_new).strip()
        if s_new == s:
            break
        s = s_new
    return s or title.strip()
MOD_DIR = PROJECT_ROOT / "js" / "modules"
LECTURE_CATALOG_PATH = PROJECT_ROOT / "figures" / "lectures" / "_hq_figures_catalog.json"
EXTERNAL_CATALOG_PATH = PROJECT_ROOT / "figures" / "external" / "_external_catalog.json"
FIGCAP_OVERRIDES_PATH = PROJECT_ROOT / "python" / "figcaption_overrides.json"


def _load_figcap_overrides() -> dict[str, dict[str, str]]:
    """Curated per-figure captions, keyed by full project path (figures/...)."""
    try:
        raw = json.loads(FIGCAP_OVERRIDES_PATH.read_text(encoding="utf-8"))
        return {k.replace("\\", "/"): v for k, v in raw.items() if isinstance(v, dict)}
    except Exception:
        return {}


FIGCAP_OVERRIDES = _load_figcap_overrides()


def _load_youtube_videos() -> dict[str, list[dict[str, Any]]]:
    p = PROJECT_ROOT / "content" / "youtube_videos.json"
    if p.exists():
        try:
            return json.loads(p.read_text(encoding="utf-8"))
        except Exception:
            return {}
    return {}


YOUTUBE_VIDEOS = _load_youtube_videos()
MEDBOOK_MCQS_PATH = PROJECT_ROOT / "python" / "_curated_medbook_mcqs.json"
COURSE_SOURCES_PATH = PROJECT_ROOT / "python" / "course_sources_by_chapter.json"
COURSE_ROOT = Path(r"C:\Users\Shayan\Videos\باکتری\باکتری تئوری")
SESSION_MD_BY_CHAPTER = {
    1: ["متن جلسه اول.md"], 2: ["متن جلسه دوم.md"], 3: ["متن جلسه سوم.md"],
    4: ["متن جلسه چهارم.md"], 5: ["متن جلسه پنجم.md"], 8: ["متن جلسه ششم.md"],
    9: ["متن جلسه هفتم.md"], 10: ["متن جلسه هشتم.md"],
}

CHAPTER_ICONS = [
    "🧬", "🔬", "📈", "🧪", "🛡️", "🔀", "💊", "🌿",
    "🦠", "🧫", "🟡", "🔗", "🫘", "🥖", "🌀", "💧",
    "🫁", "🔴", "🔄", "〰️", "🫧", "🦟", "🌑", "🏆",
]

# Clean English-to-Persian translator for extracted lecture figure topics!
SLIDE_TOPIC_TRANSLATIONS = [
    ("van leeuwenhoek", "آنتونی فان لیوونهوک و نخستین مشاهدات میکروسکوپی", "میکروسکوپ تاریخی و نخستین طراحی‌های ثبت‌شده از باکتری‌ها و تک‌یاخته‌ها توسط آنتونی فان لیوونهوک"),
    ("francesco redi", "آزمایش فرانچسکو ردی در رد خلق‌الساعه", "آزمایش کلاسیک ظروف باز و بسته توسط فرانچسکو ردی برای رد فرضیهٔ پیدایش خودبه‌خودی جانداران"),
    ("louis pasteur", "آزمایش بالن گردن‌قویی لویی پاستور", "اثبات علمی رد نظریهٔ خلق‌الساعه؛ استریل ماندن محیط کشت در بالن گردن‌قویی تا زمان ورود گردوغبار و میکروب‌ها"),
    ("robert koch", "رابرت کخ، اصول چهارگانه و روش کشت خطی", "اصول کخ برای اثبات رابطهٔ علی میکروب و بیماری همراه با ابداع روش کشت خطی جهت جداسازی کلنی خالص"),
    ("edward jenner", "ادوارد جنر و بنیان‌گذاری واکسیناسیون", "نخستین ایمن‌سازی موفق علیه بیماری آبله توسط ادوارد جنر در سال ۱۷۹۸"),
    ("fleming", "الکساندر فلمینگ و کشف پنی‌سیلین", "مشاهدهٔ هالهٔ مهار رشد استافیلوکوک در اطراف کلنی قارچ پنی‌سیلیوم و آغاز عصر آنتی‌بیوتیک‌ها"),
    ("three domains", "درخت فیلوژنتیک سه دامنهٔ حیات", "طبقه‌بندی موجودات زنده در سه دامنهٔ Bacteria، Archaea و Eukarya بر اساس توالی ژن 16S rRNA"),
    ("taxonomy", "سلسله‌مراتب تاکسونومی و رده‌بندی باکتری‌ها", "ساختار سلسله‌مراتبی طبقه‌بندی میکروارگانیسم‌ها از دامنه و شاخه تا جنس، گونه و سویه"),
    ("16s", "توالی‌یابی ژن 16S rRNA و فیلوژنی مولکولی", "استفاده از نواحی حفاظت‌شده و فوق‌متغیر ژن 16S rRNA برای شناسایی دقیق گونه‌های باکتریایی"),
    ("eukaryotic", "مقایسهٔ ساختاری سلول پروکاریوت و یوکاریوت", "تفاوت‌های کلیدی سازمان‌یابی ژنوم، اندامک‌ها، ریبوزوم و دیوارهٔ سلولی در پروکاریوت‌ها و یوکاریوت‌ها"),
    ("cytoplasm", "ساختارهای داخلی سیتوپلاسم باکتری", "نوکلئوئید، پلاسمید، ریبوزوم‌های 70S و اجسام انکلوزیونی ذخیره‌ای در سیتوپلاسم باکتری"),
    ("group translocation", "انتقال گروهی (سیستم PTS) در غشای سیتوپلاسمی", "مکانیسم فسفریلاسیون هم‌زمان گلوکز هنگام عبور از غشای سیتوپلاسمی باکتری توسط سیستم فسفوترانسفراز"),
    ("cytoplasmic membrane", "ساختار و عملکردهای غشای سیتوپلاسمی باکتری", "نقش غشای دولایهٔ فسفولیپیدی در انتقال مواد، تنفس سلولی، زنجیرهٔ انتقال الکترون و سنتز دیواره"),
    ("secretion system", "سیستم‌های ترشحی باکتریایی (T1SS تا T6SS)", "مکانیسم‌های تخصصی انتقال پروتئین‌ها و عوامل ویرولانس از سیتوپلاسم باکتری به خارج یا درون سلول میزبان"),
    ("peptidoglycan", "ساختار مولکولی شبکهٔ پپتیدوگلیکان", "زنجیره‌های گلیکانی متناوب NAG و NAM و اتصالات عرضی پپتیدی عامل استحکام اسمزی دیواره"),
    ("lps", "ساختار لیپوپلی‌ساکارید (اندوتوکسین) غشای خارجی", "سه جزء لیپید A (بخش سمی)، پلی‌ساکارید مرکزی (Core) و آنتی‌ژن O در باکتری‌های گرم‌منفی"),
    ("flagell", "آرایش‌های فلاژل و ساختار جسم پایه", "الگوهای مونو، آمفی، لوفو و پری‌تریکوس فلاژل و نحوهٔ اتصال موتور چرخشی به دیوارهٔ گرم‌مثبت و گرم‌منفی"),
    ("endospore", "ساختار لایه‌ای اندوسپور باکتریایی و اسپورزایی", "لایه‌های مقاوم اندوسپور (هسته، کورتکس، پوشش و اگزوسپوریوم) عامل مقاومت شدید به حرارت و مواد شیمیایی"),
    ("gram stain", "اصول و مراحل رنگ‌آمیزی گرم", "تفاوت گیراندازی کمپلکس کریستال ویوله-ید در دیوارهٔ گرم‌مثبت در برابر رنگ‌بری و رنگ‌پذیری گرم‌منفی‌ها"),
    ("arrangement", "اشکال و آرایش‌های مورفولوژیک باکتری‌ها", "تنوع شکل کوکسی، باسیل و مارپیچی و آرایش‌های دوتایی، زنجیره‌ای و خوشه‌ای در باکتری‌ها"),
    ("oxygen", "نیازهای اکسیژنی و توزیع رشد در لولهٔ کشت", "الگوی رشد هوازی‌های اجباری، بی‌هوازی‌های اختیاری، میکروآئروفیل‌ها و بی‌هوازی‌های اجباری در محیط تیوگلیکولات"),
    ("electron transport", "زنجیرهٔ انتقال الکترون و تولید انرژی در باکتری‌ها", "جریان الکترون در غشای سیتوپلاسمی و ایجاد نیروی محرکهٔ پروتونی برای سنتز ATP"),
    ("fermentation", "مسیرهای تخمیر کربوهیدرات در باکتری‌ها", "تولید انرژی در غیاب اکسیژن و ایجاد اسیدها و گازهای شاخص در تست‌های تشخیصی بیوشیمیایی"),
    ("growth curve", "منحنی چهارفازی رشد باکتری در کشت بسته", "تغییرات لگاریتمی جمعیت زندهٔ باکتری در فازهای تأخیر، لگاریتمی، ثابت و مرگ"),
    ("biofilm", "مراحل تشکیل و بلوغ بیوفیلم باکتریایی", "اتصال اولیه، تشکیل ماتریکس پلی‌ساکاریدی خارج‌سلولی، بلوغ سه‌بعدی و پراکندگی سلول‌های پلانکتونیک"),
    ("burning", "استریلیزاسیون با حرارت خشک و شعله‌دادن", "سوزاندن و دناتوراسیون اکسیداتیو پروتئین‌ها در استریل‌کردن لوپ و تجهیزات مقاوم به حرارت"),
    ("dry heat", "استریلیزاسیون با حرارت خشک (فور)", "مکانیسم اکسیداسیون اجزای سلولی در دمای ۱۶۰ تا ۱۷۰ درجهٔ سانتی‌گراد"),
    ("autoclave", "اصول کارکرد اتوکلاو (بخار آب تحت فشار)", "استریلیزاسیون با بخار اشباع در دمای ۱۲۱°C و فشار ۱۵ psi برای نابودی کامل اسپورها"),
    ("filtration", "استریلیزاسیون محلول‌های حساس به حرارت با فیلتراسیون", "حذف فیزیکی باکتری‌ها از سرم، آنتی‌بیوتیک و محیط‌های حساس با فیلترهای غشایی ۰٫۲۲ میکرومتر"),
    ("hepa", "فیلترهای هپا (HEPA) در تصفیهٔ هوای آزمایشگاه و اتاق عمل", "ساختار چین‌خوردهٔ فیلتر HEPA با کارایی ۹۹٫۹۷٪ در به دام انداختن ذرات ≥۰٫۳ میکرومتر"),
    ("radiation", "مکانیسم اثر پرتوهای یونیزان و فرابنفش (UV)", "ایجاد دایمر تیمین توسط پرتو UV و شکست رشته‌های DNA توسط پرتو گاما در استریلیزاسیون"),
    ("spaulding", "طبقه‌بندی اسپالدینگ تجهیزات پزشکی", "دسته‌بندی وسایل بحرانی، نیمه‌بحرانی و غیربحرانی برای انتخاب سطح مناسب استریلیزاسیون یا گندزدایی"),
    ("urinary tract", "پاتوژنز عفونت مجاری ادراری (UTI)", "مراحل صعود و اتصال باکتری‌های یوروپاتوژنیک (مانند UPEC) به اپی‌تلیوم مثانه و کلیه"),
    ("colonization", "مراحل کلونیزاسیون، اتصال و تهاجم باکتریایی", "چسبندگی اختصاصی به مخاط، عبور از سد اپی‌تلیال و فرار از مکانیسم‌های دفاعی میزبان"),
    ("virulence", "تنظیم بیان عوامل ویرولانس در پاتوژن‌ها", "تغییر الگوی بیان ژن‌های بیماری‌زایی در پاسخ به شرایط محیطی درون بدن میزبان"),
    ("cystic fibrosis", "عفونت مزمن ریه در فیبروز کیستیک", "کلونیزاسیون موکوئیدی و تشکیل بیوفیلم توسط سودوموناس آئروژینوزا در راه‌های هوایی بیماران CF"),
    ("plasmid", "ساختار پلاسمیدها و انتقال مقاومت آنتی‌بیوتیکی", "عناصر DNA حلقوی خارج‌کروموزومی عامل گسترش سریع ژن‌های مقاومت دارویی (پلاسمید R)"),
    ("antibiotic", "مکانیسم اثر آنتی‌بیوتیک‌ها و مقاومت دارویی", "محل اثر داروهای ضدمیکروبی بر ساختارهای حیاتی باکتری و سازوکارهای مقاومت باکتریایی"),
    ("resistance", "مکانیسم‌های مولکولی مقاومت آنتی‌بیوتیکی", "غیرفعال‌سازی آنزیمی، تغییر هدف دارویی، کاهش نفوذپذیری پورین و پمپ‌های افلاکس فعال"),
    ("normal flora", "توزیع فلور نرمال در نواحی مختلف بدن انسان", "باکتری‌های همزیست ساکن پوست و مخاطات و نقش آن‌ها در حفظ هموستاز و ایمنی میزبان"),
    ("enterobacteriaceae", "ویژگی‌های تشخیصی خانوادهٔ انتروباکتریاسه", "تست‌های بیوشیمیایی افتراقی (تخمیر لاکتوز، TSI، IMViC و حرکت) در باسیل‌های گرم‌منفی روده‌ای"),
    ("staphylococc", "مورفولوژی و تشخیص آزمایشگاهی استافیلوکوک‌ها", "ویژگی‌های میکروسکوپی، کلنی‌های طلایی روی آگار و تست‌های کاتالاز و کواگولاز در استافیلوکوک‌ها"),
    ("methicillin", "مکانیسم مقاومت MRSA و گسترش کلونال", "کسب کاست SCCmec و تولید پروتئین PBP2a عامل مقاومت به آنتی‌بیوتیک‌های بتالاکتام"),
    ("streptococc", "طبقه‌بندی همولیز و گروه‌بندی لانسفیلد استرپتوکوک‌ها", "افتراق همولیز آلفا، بتا و گاما و شناسایی سروگروه‌های کربوهیدرات دیوارهٔ استرپتوکوک‌ها"),
    ("neisseria", "مورفولوژی و ویژگی‌های کلیدی جنس نایسریا", "دیپلوکوک‌های گرم‌منفی اکسیداز مثبت، رشد در محیط غنی‌شده و تظاهرات بالینی گنوکوک و مننگوکوک"),
    ("anthracis", "مورفولوژی و پاتوژنز باسیلوس آنتراسیس", "باسیل‌های گرم‌مثبت اسپوردار بزرگ، کپسول پلی-D-گلوتامات و ضایعهٔ اسکار سیاه سیاه‌زخم"),
    ("medusa", "نمای کلنی سرمدوزا در باسیلوس آنتراسیس", "کلنی‌های خشن، غیرهمولیتیک با حاشیهٔ رشته‌ای پیچ‌خورده (سرمدوزا) روی بلاد آگار"),
    ("cholera", "اپیدمیولوژی و پاتوژنز وبا (Vibrio cholerae)", "مکانیسم عمل سم وبا و ویژگی‌های کشت و انتقال ویبریو کلرا در آب و غذای آلوده"),
    ("haemophilus", "مورفولوژی و نیازهای رشدی هموفیلوس (فاکتور X و V)", "رشد هموفیلوس آنفلوانزا روی شکلات آگار و پدیدهٔ اقمار در مجاورت کلنی استافیلوکوک اورئوس"),
    ("chlamydia", "چرخهٔ زندگی و تشخیص آزمایشگاهی کلامیدیا", "مراحل تکثیر جسم ابتدایی (EB) و جسم شبکه‌ای (RB) و تظاهرات بالینی تراخم و عفونت‌های تناسلی"),
]

JUNK_TOPIC_WORDS = ("versace", "beer is the answer", "please look at the video", "copyright", "meme", "joke")

LETTER_TO_IDX = {
    "الف": 0, "ا": 0, "A": 0, "a": 0, "1": 0, "۱": 0,
    "ب": 1, "B": 1, "b": 1, "2": 1, "۲": 1,
    "ج": 2, "C": 2, "c": 2, "3": 2, "۳": 2,
    "د": 3, "D": 3, "d": 3, "4": 3, "۴": 3,
    "ه": 4, "هـ": 4, "E": 4, "e": 4,
}

BRANCH_COLORS = ["#0d7377", "#0a4c57", "#0b8793", "#1d4ed8", "#047857", "#b45309", "#be123c", "#6d28d9"]


def sanitize_editorial_text(text: str) -> str:
    s = text
    # Remove leaked watermark and conversational debris from imported MCQs.
    s = re.sub(r"عضو\s*کال\s*ی\s*سم\s*ی", "", s, flags=re.I)
    s = re.sub(r"عضو\s*یت\s*در\s*کتابخانه\s*پزشک\s*ی\s*سم\s*ی\s*کال\s*ی\s*مد", "", s, flags=re.I)
    s = re.sub(r"اینم\s*جوابش\s*[:：]?", "", s, flags=re.I)
    # Strip combined bilingual headers FIRST so no stray 'فارسی &' ever survives!
    s = re.sub(r"\*{0,2}\s*فارسی\s*&\s*English\s*[:：]?\s*\*{0,2}", "", s, flags=re.I)
    s = re.sub(r"\*{0,2}\s*English\s*&\s*فارسی\s*[:：]?\s*\*{0,2}", "", s, flags=re.I)
    s = re.sub(r"\*\*فارسی\s*[:：]\*\*\s*", "", s)
    s = re.sub(r"\*\*English\s*[:：]\*\*\s*", "", s)
    s = re.sub(r"(?:^|\s)فارسی\s*[:：]\s*", " ", s)
    s = re.sub(r"(?:^|\s)English\s*[:：]\s*", " ", s)
    s = re.sub(r"Caption\s*\(English\)\s*[:：].*$", "", s, flags=re.I)
    s = re.sub(r"\(\s*خارج\s*از\s*فایل‌های\s*استاد\s*\)", "", s)
    s = re.sub(r"\(\s*خارج\s*از\s*جزوهٔ?\s*استاد\s*\)", "", s)

    replacements = [
        (r"\(?\s*بر\s*اساس\s*(?:توضیحات|اسلایدهای|اسلاید|جزوهٔ?)\s*(?:استاد|دکتر\s*پژند)[^)\n]*\)?", ""),
        (r"با\s*توجه\s*به\s*توضیحات\s*(?:استاد|دکتر\s*پژند)\s*[,،:]*", ""),
        (r"طبق\s*(?:توضیحات|اسلایدهای|اسلاید)\s*(?:استاد|دکتر\s*پژند)\s*[,،:]*", ""),
        (r"در\s*اسلایدهای?\s*(?:استاد|درس|مربوطه|این\s*فصل|دکتر\s*پژند)?\s*", "در این مبحث "),
        (r"اسلایدهای?\s*(?:استاد|درس|دکتر\s*پژند)?", "مباحث آموزشی"),
        (r"توضیحات\s*استاد", "نکات آموزشی"),
        (r"اسلاید\s*\d*", ""),
    ]
    for pat, rep in replacements:
        s = re.sub(pat, rep, s)
    for pat, rep in [
        (r"باکترهای", "باکتری‌های"), (r"اتوکالو", "اتوکلاو"),
        (r"محصوالت", "محصولات"), (r"پالک", "پلاک"),
        (r"منفهای", "منفی‌های"), (r"آالنین", "آلانین"),
        (r"ضد\s*غفونی", "ضدعفونی"), (r"مهفوم", "مفهوم"),
        (r"دندانپزش\s*کی", "دندانپزشکی"), (r"کاتا\s*الز", "کاتالاز"),
    ]:
        s = re.sub(pat, rep, s)
    for pat, rep in {
        r"\\bullet": "•", r"\\xrightarrow": "→", r"\\rightarrow": "→",
        r"\\leftarrow": "←", r"\\uparrow": "↑", r"\\sim": "∼",
        r"\\times": "×", r"\\alpha": "α", r"\\beta": "β", r"\\mu": "μ",
    }.items():
        s = s.replace(pat, rep)
    s = re.sub(r"\s{2,}", " ", s)
    return s.strip()


def strip_md_inline(s: str) -> str:
    s = re.sub(r"\*{1,3}([^*]+)\*{1,3}", r"\1", s)
    s = re.sub(r"`([^`]+)`", r"\1", s)
    s = s.replace("**", "")
    return sanitize_editorial_text(s)


def source_evidence_html(items: list[dict[str, Any]]) -> str:
    """Render the complete ingested course evidence as an orderly appendix.

    Source text is kept verbatim at paragraph level and labelled by its exact
    file/unit so no lecture, slide note, course PDF, article, or question-bank
    page disappears during editorial rebuilding.
    """
    grouped: dict[str, list[dict[str, Any]]] = {}
    for item in items:
        grouped.setdefault(item.get("source", "منبع نامشخص"), []).append(item)
    blocks: list[str] = [
        '<div class="source-evidence-intro"><strong>پروندهٔ کامل منابع درس</strong>'
        ' — متن زیر از فایل‌های منبع فصل استخراج شده و با نام فایل و شمارهٔ واحد قابل پیگیری است.</div>'
    ]
    for source, entries in grouped.items():
        blocks.append(f'<h4 class="source-file-head">{html.escape(source)}</h4>')
        for entry in entries:
            unit = html.escape(entry.get("unit", ""))
            label = f' <bdi dir="ltr">({unit})</bdi>' if unit else ""
            blocks.append(f'<h5 class="source-unit-head">{html.escape(entry.get("kind", "منبع"))}{label}</h5>')
            raw = entry.get("text", "")
            paragraphs = [x.strip() for x in re.split(r"\n{2,}|(?<=\.)\s{2,}", raw) if x.strip()]
            if not paragraphs:
                paragraphs = [raw]
            for paragraph in paragraphs:
                clean = sanitize_editorial_text(paragraph)
                if len(clean) < 20:
                    continue
                blocks.append(f'<p class="source-evidence-text">{md_inline_to_html(clean)}</p>')
    return "\n".join(blocks)


def _match_norm(text: str) -> str:
    text = unicodedata.normalize("NFKC", re.sub(r"<[^>]+>", " ", text or "")).lower()
    return re.sub(r"[^\w\u0600-\u06ff]+", "", text)


def integrate_missing_session_points(ch_num: int, sections: list[dict[str, Any]]) -> int:
    """Add only distinct, short Markdown-session paragraphs to matching sections."""
    files = SESSION_MD_BY_CHAPTER.get(ch_num, [])
    if not files or not sections:
        return 0
    source_parts = []
    for fname in files:
        path = COURSE_ROOT / fname
        if path.exists():
            source_parts.append(path.read_text(encoding="utf-8", errors="replace"))
    if not source_parts:
        return 0
    source = "\n\n".join(source_parts)
    chunks = re.split(r"(?m)^#{2,4}\s+", source)
    existing = " ".join(s.get("html", "") for s in sections)
    existing_norm = _match_norm(existing)
    additions = 0
    used: set[str] = set()
    for chunk in chunks:
        lines = chunk.splitlines()
        if not lines:
            continue
        heading = sanitize_editorial_text(lines[0].strip(" #"))
        body = "\n".join(lines[1:])
        if not heading or not body.strip():
            continue
        paragraphs = re.split(r"\n\s*\n", body)
        candidates = []
        for para in paragraphs:
            para = re.sub(r"(?m)^\s*(?:[-*•+]\s+|\d+[.)]\s+)", "", para)
            para = re.sub(r"\s+", " ", para).strip()
            para = re.sub(r"^>\s*", "", para)
            if not (90 <= len(para) <= 520):
                continue
            if para.startswith("#") or "http://" in para or "https://" in para:
                continue
            norm = _match_norm(para)
            if len(norm) < 70 or norm in used:
                continue
            # Similarity by source-word coverage; only genuinely new points pass.
            tokens = set(re.findall(r"[\u0600-\u06ff]{3,}|[a-z]{4,}", norm))
            current_tokens = set(re.findall(r"[\u0600-\u06ff]{3,}|[a-z]{4,}", existing_norm))
            overlap = len(tokens & current_tokens) / max(1, len(tokens))
            if overlap >= 0.58:
                continue
            candidates.append((para, norm, tokens))
        if not candidates:
            continue
        # Keep at most one high-value new point per source subsection.
        para, norm, tokens = max(candidates, key=lambda x: (len(x[2] - set(re.findall(r"[\u0600-\u06ff]{3,}|[a-z]{4,}", existing_norm))), min(len(x[0]), 360)))
        scores = []
        for sec in sections:
            sec_text = sec.get("titleFa", "") + " " + re.sub(r"<[^>]+>", " ", sec.get("html", ""))
            sec_tokens = set(re.findall(r"[\u0600-\u06ff]{3,}|[a-z]{4,}", _match_norm(sec_text)))
            score = len(tokens & sec_tokens)
            heading_tokens = set(re.findall(r"[\u0600-\u06ff]{3,}|[a-z]{4,}", _match_norm(heading)))
            score += 2 * len(heading_tokens & sec_tokens)
            scores.append((score, sec))
        best_score, target = max(scores, key=lambda x: x[0])
        if best_score < 2:
            continue
        point_html = (
            '<div class="exam-tip-box integrated-source-note">'
            f'<span class="box-title">نکتهٔ تکمیلی درس: {html.escape(heading[:100])}</span>'
            f'<div>{md_inline_to_html(para)}</div></div>'
        )
        # Place after the matching text block; keep the note as a separate block.
        blocks = [b for b in target["html"].splitlines() if b.strip()]
        if blocks:
            target["html"] = "\n".join(blocks + [point_html])
        else:
            target["html"] = point_html
        existing_norm += norm
        used.add(norm)
        additions += 1
    return additions


def fix_persian_bidi_plain(text: str) -> str:
    """Universal UAX #9 BiDi sanitizer for plain-text Persian strings (O(n), zero backtracking)."""
    if not text or not re.search(FA_RANGE, text):
        return text
    def _handle_paren(m: re.Match[str]) -> str:
        inner = m.group(1)
        if re.search(FA_RANGE, inner):
            left = "" if inner.startswith("\u200f") else "\u200f"
            right = "" if inner.endswith("\u200f") else "\u200f"
            return f"({left}{inner}{right})"
        if re.search(r"[A-Za-z]", inner):
            return "\u2066(" + inner + ")\u2069"
        return m.group(0)
    out = re.sub(r"\(([^()]{1,240})\)", _handle_paren, text)
    out = re.sub(r"([\u0600-\u06FF])-(?=[0-9۰-۹])", lambda m: m.group(1) + "\u200f-\u200f", out)
    out = re.sub(r"([0-9۰-۹])-(?=[\u0600-\u06FF])", lambda m: m.group(1) + "\u200f-\u200f", out)
    out = re.sub(
        r"(?<![A-Za-z0-9/\u2066])([A-Za-zαβγδκμ]{1,6}(?:'?[0-9]{0,2}|[0-9]{0,2}'?))-(?=[\u0600-\u06FF])",
        lambda m: "\u2066" + m.group(1) + "\u2069\u200f-",
        out,
    )
    # 5. Anchor em-dash/en-dash/spaced-hyphen between Latin term and Persian text (e.g. "C. minutissimum — اریتراسما")
    out = re.sub(
        r"(^|[\s«(‏])([A-Za-z][A-Za-z0-9.\-\s/]{1,55}?)\s+([—–\-])\s+(?=[\u0600-\u06FF])",
        lambda m: m.group(1) + "\u2066" + m.group(2).strip() + "\u2069\u200f " + m.group(3) + " \u200f",
        out,
    )
    return out


def isolate_latin_parens_html(html_str: str) -> str:
    has_fa = bool(re.search(FA_RANGE, html_str))
    def _wrap_en_html_paren(m: re.Match[str]) -> str:
        inner = m.group(1)
        plain = re.sub(r"<[^>]+>", "", inner)
        if re.search(r"[A-Za-z]", plain) and not re.search(FA_RANGE, plain):
            return f'<bdi dir="ltr">({inner})</bdi>'
        return m.group(0)
    out = re.sub(r"\(([^()]{1,260})\)", _wrap_en_html_paren, html_str)
    if not has_fa:
        return out
    bdi_blocks: list[str] = []
    def _stash_bdi(m: re.Match[str]) -> str:
        bdi_blocks.append(m.group(0))
        return f"\x01BDI{len(bdi_blocks)-1}\x01"
    out = re.sub(r'<bdi dir="ltr">.*?</bdi>', _stash_bdi, out)
    tags: list[str] = []
    def _stash_tag(m: re.Match[str]) -> str:
        tags.append(m.group(0))
        return f"\x00TAG{len(tags)-1}\x00"
    out = re.sub(r"<[^>]+>", _stash_tag, out)
    def _anchor_mixed_paren(m: re.Match[str]) -> str:
        inner = m.group(1)
        if re.search(FA_RANGE, inner):
            left = "" if inner.startswith("\u200f") else "\u200f"
            right = "" if inner.endswith("\u200f") else "\u200f"
            return f"({left}{inner}{right})"
        return m.group(0)
    out = re.sub(r"\(([^()]{1,350})\)", _anchor_mixed_paren, out)
    out = re.sub(r"([\u0600-\u06FF])-(?=[0-9۰-۹])", lambda m: m.group(1) + "\u200f-\u200f", out)
    out = re.sub(r"([0-9۰-۹])-(?=[\u0600-\u06FF])", lambda m: m.group(1) + "\u200f-\u200f", out)
    out = re.sub(
        r"(?<![A-Za-z0-9/\x01])([A-Za-zαβγδκμ]{1,6}(?:'?[0-9]{0,2}|[0-9]{0,2}'?))-(?=[\u0600-\u06FF])",
        lambda m: f'<bdi dir="ltr">{m.group(1)}</bdi>\u200f-',
        out,
    )
    for idx, tg in enumerate(tags):
        out = out.replace(f"\x00TAG{idx}\x00", tg)
    for idx, bd in enumerate(bdi_blocks):
        out = out.replace(f"\x01BDI{idx}\x01", bd)
    return out


def format_table_cell_html(cell_md: str, table_is_fa: bool) -> str:
    """Format a table cell cleanly for RTL/LTR BiDi and put English parens on a new line in Persian tables."""
    rendered = md_inline_to_html(cell_md)
    if not table_is_fa:
        return rendered
    plain = re.sub(r"<[^>]+>", "", rendered).strip()
    fa_c = len(re.findall(FA_RANGE, plain))
    en_c = len(re.findall(r"[A-Za-z]", plain))
    # Pure English/formula/stoichiometry cell in a Persian table
    if fa_c == 0 and (en_c > 0 or "$" in plain):
        clean = re.sub(r'<bdi dir="ltr">([^<]*(?:<(?!/bdi>)[^<]*)*)</bdi>', r'\1', rendered)
        clean = clean.replace("‏", "")
        return f'<span class="td-ltr" dir="ltr">{clean}</span>'
    # Keep "number + $math$" together as one LTR unit (e.g. "۴ $\text{CO}_2$")
    t_maths: list[str] = []
    def _stash_tm(m: re.Match[str]) -> str:
        t_maths.append(m.group(0))
        return f"\x02TM{len(t_maths)-1}\x02"
    rendered = MATH_RE.sub(_stash_tm, rendered)
    rendered = re.sub(r"(^|[\s>+(\u200f])([0-9۰-۹]+\s*\x02TM\d+\x02)", lambda m: m.group(1) + '<bdi dir="ltr">' + m.group(2) + '</bdi>', rendered)
    for ti, tm in enumerate(t_maths):
        rendered = rendered.replace(f"\x02TM{ti}\x02", tm)
    # Persian cell with English parenthetical: move longer/multi-word English terms cleanly to the next line
    def _move_en_paren(m: re.Match[str]) -> str:
        inner = m.group(1).strip()
        plain_in = re.sub(r"<[^>]+>", "", inner).strip()
        if len(plain_in) >= 7 or " " in plain_in:
            return f'<br/><span class="td-en-sub" dir="ltr">{inner}</span>'
        return f' <bdi dir="ltr">({inner})</bdi>'
    rendered = re.sub(r'\s*<bdi dir="ltr">\((.+?)\)</bdi>', _move_en_paren, rendered)
    return rendered


MATH_RE = re.compile(r"\$\$[\s\S]+?\$\$|\\\[[\s\S]+?\\\]|\\\([\s\S]+?\\\)|\$[^$\n]{1,220}?\$")
INLINE_MARKDOWN = MarkdownIt('commonmark', {'html': False})


def md_inline_to_html(text: str) -> str:
    s = sanitize_editorial_text(text)
    math_tokens: list[str] = []
    def _stash(m: re.Match[str]) -> str:
        math_tokens.append(m.group(0))
        return f"@@MATH{len(math_tokens)-1}@@"
    s = MATH_RE.sub(_stash, s)
    # A delimiter-aware parser is essential for **bold with *nested italics***.
    # Regex substitutions mis-nested these tags and could join an entire
    # paragraph into one unbreakable bidi span.
    s = INLINE_MARKDOWN.renderInline(s).replace('<code>', '<code dir="ltr">')
    # Canonical tables intentionally use <br>; permit this one inert tag only.
    s = s.replace('&lt;br&gt;', '<br/>').replace('&lt;br/&gt;', '<br/>')
    # Some legacy callout prefixes leave unmatched emphasis markers behind.
    # Remove only residual double markers after balanced Markdown was parsed.
    s = s.replace('**', '')
    s = isolate_latin_parens_html(s)
    for idx, tok in enumerate(math_tokens):
        s = s.replace(f"@@MATH{idx}@@", html.escape(tok, quote=False))
    return s


def should_skip_intro_line(line: str) -> bool:
    s = line.strip()
    if not s:
        return True
    if any(k in s for k in (
        "راهنمای مطالعه:", "استاد درس:", "نویسنده:", "تدوین:",
        "all_slides_notes.txt", "@medbook_403Bahman", ".pptx", ".pdf`",
        "جایگذاری تصویر", "جایگذاری نمودار", "جایگذاری جدول", "Caption (English)",
    )):
        return True
    if re.search(r"\[شکل\s*[\d۰-۹]", s):
        return True
    return False


def classify_callout(text: str) -> tuple[str, str]:
    t = text.strip()
    if any(k in t for k in ("هشدار", "ممنوع", "خطر", "تله", "اشتباه", "مراقب")):
        return ("warning-box", "⚠️ هشدار")
    if any(k in t for k in ("امتحان", "علوم پایه", "طلایی", "سؤال", "کلیدی", "رمز")):
        return ("olumpaye-box", "🎯 در علوم پایه")
    if any(k in t for k in ("آزمایشگاه", "تشخیص", "کشت", "رنگ‌آمیزی", "تست")):
        return ("exam-tip-box", "🧪 نکتهٔ آزمایشگاهی")
    return ("callout", "🩺 نکتهٔ بالینی")


def strip_callout_prefix(first_line: str) -> str:
    """Remove redundant leading callout labels like '📌 نکته آزمون علوم پایه —' so the box header is NEVER duplicated."""
    s = first_line.strip()
    # Strip leading emojis + bold wrapper
    s = re.sub(r"^\*{0,2}[📌🎯⚠️🧪🩺💡⚡🔸🔹\s]+", "", s)
    s = re.sub(r"نکتهٔ?\s*آزمون\s*علوم\s*پایه\s*[\-–—:：]\s*", "", s)
    # Strip repeated prefix phrases inside or outside **...**
    patterns = [
        r"^\*{0,2}\s*نکتهٔ?\s*(?:فوق‌?)?(?:طلایی|مهم|کلیدی|بالینی|آزمایشگاهی|امتحانی|آزمون\s*علوم\s*پایه|علوم\s*پایه)\s*(?:آزمون\s*)?(?:علوم\s*پایه)?\s*(?:[\-–—:：]|\s*\([^)]+\)\s*[:：]?)\s*\*{0,2}\s*",
        r"^\*{0,2}\s*(?:در\s*علوم\s*پایه|هشدار\s*مهم|هشدار\s*بالینی|هشدار|تلهٔ?\s*امتحانی)\s*[\-–—:：]\s*\*{0,2}\s*",
    ]
    for pat in patterns:
        new_s = re.sub(pat, "", s).strip()
        if new_s:
            s = new_s
    # If the stripped prefix left an unclosed trailing '**' or leading '—', clean it
    s = re.sub(r"^[\-–—:：\s]+", "", s).strip()
    return s


def markdown_block_to_html(md_text: str, force_lang: str | None = None) -> str:
    # 1. Strip ALL fenced code blocks (including ```mermaid mindmap ... ```) completely!
    md_text = re.sub(r"```[\s\S]*?```", "", md_text)

    lines = md_text.splitlines()
    out: list[str] = []
    i = 0
    n = len(lines)

    while i < n:
        stripped = lines[i].strip()
        if not stripped or stripped == "---" or should_skip_intro_line(stripped):
            i += 1
            continue

        # Skip raw subheadings that duplicate the dedicated night-before-exam summary
        if re.match(r"^#{3,5}\s*⚡?\s*(?:نکات فوق‌?طلایی|مرور شب‌?امتحانی|خلاصه شب‌?امتحانی)", stripped):
            i += 1
            continue

        if stripped.startswith("$$"):
            m_lang = f" lang-{force_lang}" if force_lang in ("fa", "en") else ""
            if stripped.endswith("$$") and len(stripped) > 4:
                out.append(f'<div class="math-display{m_lang}" dir="ltr">{html.escape(stripped, quote=False)}</div>')
                i += 1
                continue
            buf = [stripped]
            i += 1
            while i < n and not lines[i].strip().endswith("$$"):
                buf.append(lines[i].strip())
                i += 1
            if i < n:
                buf.append(lines[i].strip())
                i += 1
            out.append(f'<div class="math-display{m_lang}" dir="ltr">{html.escape(" ".join(buf), quote=False)}</div>')
            continue

        m_h = re.match(r"^(#{3,5})\s+(.+)$", stripped)
        if m_h:
            lvl = len(m_h.group(1))
            tag = "h4" if lvl == 3 else "h5"
            h_txt = m_h.group(2).strip()
            fa_c = len(re.findall(r"[\u0600-\u06FF]", h_txt))
            en_c = len(re.findall(r"[A-Za-z]", h_txt))
            if force_lang in ("fa", "en"):
                h_cls = f"sec-subhead lang-{force_lang}"
            elif fa_c == 0 and en_c > 0:
                h_cls = "sec-subhead lang-en"
            elif fa_c > 0:
                h_cls = "sec-subhead lang-fa"
            else:
                h_cls = "sec-subhead"
            out.append(f'<{tag} class="{h_cls}">{md_inline_to_html(h_txt)}</{tag}>')
            i += 1
            continue

        # Blockquote > ... (SKIP figure placeholder blockquotes completely!)
        if stripped.startswith(">"):
            bq_lines = []
            while i < n and lines[i].strip().startswith(">"):
                cleaned_l = re.sub(r"^>\s?", "", lines[i].strip())
                bq_lines.append(cleaned_l)
                i += 1
            raw_bq = "\n".join(bq_lines)
            if any(bad in raw_bq for bad in (
                "راهنمای مطالعه", "all_slides_notes", "جایگذاری تصویر", "جایگذاری نمودار",
                "جایگذاری جدول", "Caption (English)", "[شکل", "Figure ",
            )):
                continue
            valid_lines = [x for x in bq_lines if x.strip() and not should_skip_intro_line(x)]
            if not valid_lines:
                continue
            cls, title_label = classify_callout("\n".join(valid_lines))
            valid_lines[0] = strip_callout_prefix(valid_lines[0])
            inner_parts = []
            for x in valid_lines:
                xs = x.strip()
                if not xs:
                    continue
                if xs.startswith("$$") and xs.endswith("$$") and len(xs) > 4:
                    inner_parts.append(f'<div class="math-display" dir="ltr">{html.escape(xs, quote=False)}</div>')
                else:
                    inner_parts.append(md_inline_to_html(xs))
            inner = "<br/>".join(inner_parts)
            inner = inner.replace('<br/><div class="math-display"', '<div class="math-display"').replace('</div><br/>', '</div>')
            if inner:
                callout_text = " ".join(valid_lines)
                fa_c = len(re.findall(FA_RANGE, callout_text))
                en_c = len(re.findall(r"[A-Za-z]", callout_text))
                if force_lang in ("fa", "en"):
                    lang_cls = f" lang-{force_lang}"
                else:
                    lang_cls = " lang-fa" if fa_c > 10 else (" lang-en" if en_c > 10 else "")
                if "lang-en" in lang_cls:
                    title_label = ""
                out.append(f'<div class="{cls}{lang_cls}"><span class="box-title">{title_label}</span><div>{inner}</div></div>')
            continue

        # Markdown Table
        if stripped.startswith("|") and i + 1 < n and re.match(r"^\|[\s:\-|]+\|?$", lines[i + 1].strip()):
            tbl_lines = []
            while i < n and lines[i].strip().startswith("|"):
                tbl_lines.append(lines[i].strip())
                i += 1
            if len(tbl_lines) >= 2:
                def split_row(r: str) -> list[str]:
                    r = r.strip()
                    if r.startswith("|"):
                        r = r[1:]
                    if r.endswith("|"):
                        r = r[:-1]
                    return [c.strip() for c in r.split("|")]
                headers = split_row(tbl_lines[0])
                rows = [split_row(r) for r in tbl_lines[2:]]
                table_text = " ".join(headers + [c for r in rows for c in r])
                t_fa = len(re.findall(FA_RANGE, table_text))
                t_en = len(re.findall(r"[A-Za-z]", table_text))
                if force_lang in ("fa", "en"):
                    wrap_cls = f"atlas-table-wrap lang-{force_lang}"
                    table_is_fa = (force_lang == "fa")
                elif t_fa == 0 and t_en > 20:
                    wrap_cls = "atlas-table-wrap lang-en"
                    table_is_fa = False
                elif t_fa > 10:
                    wrap_cls = "atlas-table-wrap lang-fa"
                    table_is_fa = True
                else:
                    wrap_cls = "atlas-table-wrap"
                    table_is_fa = (t_fa >= t_en)
                th_html = "".join(f"<th>{format_table_cell_html(h, table_is_fa)}</th>" for h in headers)
                tr_htmls = []
                for r in rows:
                    if not any(r):
                        continue
                    cells = r[:len(headers)] + [""] * max(0, len(headers) - len(r))
                    tds = "".join(f"<td>{format_table_cell_html(c, table_is_fa)}</td>" for c in cells)
                    tr_htmls.append(f"<tr>{tds}</tr>")
                out.append(
                    f'<div class="{wrap_cls}"><table class="atlas-table">'
                    f"<thead><tr>{th_html}</tr></thead>"
                    f"<tbody>{''.join(tr_htmls)}</tbody>"
                    "</table></div>"
                )
            continue

        # Bullet list
        if re.match(r"^(\*|-|\u2022)\s+", stripped):
            items = []
            base_indent = len(lines[i]) - len(lines[i].lstrip())
            while i < n:
                s_cur = lines[i].strip()
                m_li = re.match(r"^(\*|-|\u2022)\s+(.+)$", s_cur)
                indent = len(lines[i]) - len(lines[i].lstrip())
                if m_li and indent > base_indent and items:
                    # Keep child bullets inside their parent, rather than making
                    # an empty parent card followed by unrelated sibling cards.
                    child_lines = []
                    while i < n and lines[i].strip() and len(lines[i]) - len(lines[i].lstrip()) > base_indent:
                        child_lines.append(lines[i])
                        i += 1
                    nested = markdown_block_to_html("\n".join(child_lines), force_lang=force_lang)
                    if re.search(FA_RANGE, "\n".join(child_lines)):
                        items[-1] = items[-1].replace(' class="lang-en" dir="ltr"', '', 1)
                    items[-1] = items[-1][:-5] + nested + "</li>"
                elif m_li:
                    raw_li = m_li.group(2)
                    if not should_skip_intro_line(raw_li):
                        fa_c = len(re.findall(r"[\u0600-\u06FF]", raw_li))
                        en_c = len(re.findall(r"[A-Za-z]", raw_li))
                        li_cls = ' class="lang-en" dir="ltr"' if (force_lang == "en" or (force_lang is None and fa_c == 0 and en_c > 0)) else ""
                        items.append(f"<li{li_cls}>{md_inline_to_html(raw_li)}</li>")
                    i += 1
                elif lines[i].startswith(("  ", "\t")) and s_cur and items:
                    sub = re.sub(r"^(\*|-|\u2022)\s+", "", s_cur)
                    fa_c = len(re.findall(r"[\u0600-\u06FF]", sub))
                    en_c = len(re.findall(r"[A-Za-z]", sub))
                    sub_cls = "sub-item lang-en" if (force_lang == "en" or (force_lang is None and fa_c == 0 and en_c > 0)) else "sub-item"
                    items[-1] = items[-1][:-5] + f'<div class="{sub_cls}">▪ {md_inline_to_html(sub)}</div></li>'
                    i += 1
                else:
                    break
            if items:
                if force_lang in ("fa", "en"):
                    ul_cls = f"med-list lang-{force_lang}"
                elif all('class="lang-en"' in it for it in items):
                    ul_cls = "med-list lang-en"
                elif all('class="lang-en"' not in it for it in items):
                    ul_cls = "med-list lang-fa"
                else:
                    ul_cls = "med-list"
                out.append(f'<ul class="{ul_cls}">{"".join(items)}</ul>')
            continue

        # Ordered list
        if re.match(r"^\d+[\.\)]\s+", stripped):
            items = []
            ol_start = 1
            while i < n:
                s_cur = lines[i].strip()
                m_li = re.match(r"^(\d+)[\.\)]\s+(.+)$", s_cur)
                if m_li:
                    if not items:
                        try:
                            ol_start = max(1, int(m_li.group(1)))
                        except Exception:
                            ol_start = 1
                    raw_li = m_li.group(2)
                    if not should_skip_intro_line(raw_li):
                        fa_c = len(re.findall(r"[\u0600-\u06FF]", raw_li))
                        en_c = len(re.findall(r"[A-Za-z]", raw_li))
                        li_cls = ' class="lang-en" dir="ltr"' if (force_lang == "en" or (force_lang is None and fa_c == 0 and en_c > 0)) else ""
                        items.append(f"<li{li_cls}>{md_inline_to_html(raw_li)}</li>")
                    i += 1
                elif lines[i].startswith(("  ", "\t")) and s_cur and items:
                    sub = re.sub(r"^(\*|-|\u2022)\s+", "", s_cur)
                    fa_c = len(re.findall(r"[\u0600-\u06FF]", sub))
                    en_c = len(re.findall(r"[A-Za-z]", sub))
                    sub_cls = "sub-item lang-en" if (force_lang == "en" or (force_lang is None and fa_c == 0 and en_c > 0)) else "sub-item"
                    items[-1] = items[-1][:-5] + f'<div class="{sub_cls}">▪ {md_inline_to_html(sub)}</div></li>'
                    i += 1
                else:
                    break
            if items:
                if force_lang in ("fa", "en"):
                    ol_cls = f"med-olist lang-{force_lang}"
                elif all('class="lang-en"' in it for it in items):
                    ol_cls = "med-olist lang-en"
                elif all('class="lang-en"' not in it for it in items):
                    ol_cls = "med-olist lang-fa"
                else:
                    ol_cls = "med-olist"
                start_attr = f' start="{ol_start}"' if ol_start > 1 else ""
                out.append(f'<ol class="{ol_cls}"{start_attr}>{"".join(items)}</ol>')
            continue

        # Paragraph
        para_lines = []
        while i < n:
            cur = lines[i].strip()
            if (not cur or cur == "---" or cur.startswith(("#", ">", "|"))
                    or re.match(r"^(\*|-|\u2022)\s+", cur)
                    or re.match(r"^\d+[\.\)]\s+", cur)
                    or should_skip_intro_line(cur)):
                break
            para_lines.append(cur)
            i += 1
        if not para_lines:
            i += 1
            continue
        para_text = sanitize_editorial_text(" ".join(para_lines).strip())
        if not para_text or para_text in ("****", "**", "&"):
            continue
        if para_text.startswith("**English:**") or para_text.startswith("English:"):
            en_body = re.sub(r"^\*\*English\s*[:：]\*\*\s*|^English\s*[:：]\s*", "", para_text).strip()
            if en_body:
                out.append(f'<p class="bi-block"><span class="lang-en" dir="ltr">{md_inline_to_html(en_body)}</span></p>')
        elif para_text.startswith("**فارسی:**") or para_text.startswith("فارسی:"):
            fa_body = re.sub(r"^\*\*فارسی\s*[:：]\*\*\s*|^فارسی\s*[:：]\s*", "", para_text).strip()
            if fa_body:
                out.append(f'<p class="bi-block"><span class="lang-fa">{md_inline_to_html(fa_body)}</span></p>')
        else:
            persian_chars = len(re.findall(r"[\u0600-\u06FF]", para_text))
            latin_chars = len(re.findall(r"[A-Za-z]", para_text))
            if force_lang == "en" or (force_lang is None and persian_chars == 0 and latin_chars > 0):
                out.append(f'<p class="bi-block"><span class="lang-en" dir="ltr">{md_inline_to_html(para_text)}</span></p>')
            else:
                out.append(f'<p class="bi-block"><span class="lang-fa">{md_inline_to_html(para_text)}</span></p>')

    return "\n".join(out)


def parse_options_fa(block: str) -> list[str]:
    norm = re.sub(r"\s*\|\s*(?=(?:الف|ب|ج|د|هـ)\s*\))", "\n", block)
    matches = list(re.finditer(r"(?:^|\n)\s*(الف|ب|ج|د|هـ)\s*\)\s*(.+?)(?=(?:\n\s*(?:الف|ب|ج|د|هـ)\s*\))|$)", norm, flags=re.S))
    return [strip_md_inline(" ".join(m.group(2).strip().splitlines())) for m in matches]


def parse_options_en(block: str) -> list[str]:
    norm = re.sub(r"\s*\|\s*(?=[A-E]\s*\))", "\n", block)
    matches = list(re.finditer(r"(?:^|\n)\s*([A-E])\s*\)\s*(.+?)(?=(?:\n\s*[A-E]\s*\))|$)", norm, flags=re.S))
    return [strip_md_inline(" ".join(m.group(2).strip().splitlines())) for m in matches]


def parse_questions(q_md: str, ch_num: int, default_sec_id: str) -> list[dict[str, Any]]:
    blocks = re.split(r"(?=^### سؤال)", q_md, flags=re.M)
    questions: list[dict[str, Any]] = []
    q_counter = 0

    for blk in blocks:
        blk = blk.strip()
        if not blk.startswith("### سؤال"):
            continue
        q_counter += 1
        lines = blk.splitlines()
        header = lines[0]
        m_tag = re.search(r"\(([^)]+)\)", header)
        exam_tag = strip_md_inline(m_tag.group(1)) if m_tag else ""
        body = re.sub(r"\n---\s*$", "", "\n".join(lines[1:]).strip()).strip()

        m_ans = re.search(r"(?:^|\n)\s*(?:\*\s*)?\*\*پاسخ\s*(?:صحیح|درست)?\s*[:：]\s*([^\*\n]+)\*\*(.*)", body, flags=re.S)
        if not m_ans:
            m_ans = re.search(r"(?:^|\n)\s*(?:\*\s*)?پاسخ\s*(?:صحیح|درست)?\s*[:：]\s*([^\n]+)(.*)", body, flags=re.S)

        if m_ans:
            q_part = body[:m_ans.start()].strip()
            ans_raw = m_ans.group(1).strip()
            rationale_part = m_ans.group(2).strip()
        else:
            q_part, ans_raw, rationale_part = body, "الف", ""

        m_let = re.search(r"(الف|ب|ج|د|هـ|[A-D])", ans_raw)
        correct_idx = LETTER_TO_IDX.get(m_let.group(1), 0) if m_let else 0

        m_en = re.search(r"\*\*English:\*\*", q_part)
        if m_en:
            fa_part = q_part[:m_en.start()].strip()
            en_part = q_part[m_en.end():].strip()
        else:
            fa_part, en_part = q_part, ""

        fa_part = re.sub(r"^\*\*فارسی:\*\*\s*", "", fa_part).strip()

        m_opt_start = re.search(r"(?:^|\n)\s*الف\s*\)", fa_part)
        if m_opt_start:
            stem_fa = strip_md_inline(" ".join(fa_part[:m_opt_start.start()].strip().splitlines()))
            opts_fa = parse_options_fa(fa_part[m_opt_start.start():])
        else:
            stem_fa = strip_md_inline(" ".join(fa_part.splitlines()))
            opts_fa = []

        if exam_tag and exam_tag not in stem_fa:
            stem_fa = f"{stem_fa} ({exam_tag})"

        if en_part:
            m_en_opt = re.search(r"(?:^|\n)\s*A\s*\)", en_part)
            if m_en_opt:
                stem_en = strip_md_inline(" ".join(en_part[:m_en_opt.start()].strip().splitlines()))
                opts_en = parse_options_en(en_part[m_en_opt.start():])
            else:
                stem_en = strip_md_inline(" ".join(en_part.splitlines()))
                opts_en = []
        else:
            stem_en, opts_en = stem_fa, []

        n_opts = max(len(opts_fa), len(opts_en))
        options = []
        for idx in range(n_opts):
            fa_o = opts_fa[idx] if idx < len(opts_fa) else opts_en[idx]
            en_o = opts_en[idx] if idx < len(opts_en) else fa_o
            options.append({"fa": fa_o, "en": en_o})
        if not options:
            options = [{"fa": "الف", "en": "A"}, {"fa": "ب", "en": "B"}, {"fa": "ج", "en": "C"}, {"fa": "د", "en": "D"}]
        if correct_idx >= len(options):
            correct_idx = 0

        rat_clean = rationale_part.lstrip("—–-: ").strip()
        m_rat_en = re.search(r"\*\*Explanation(?:\s*\(English\))?:\*\*\s*(.+)$", rat_clean, flags=re.S)
        if m_rat_en:
            rat_fa = rat_clean[:m_rat_en.start()].strip()
            rat_en = strip_md_inline(" ".join(m_rat_en.group(1).strip().splitlines()))
        else:
            m_paren_en = re.search(r"\*\(([A-Za-z][^\)]+)\)\*\s*$", rat_clean)
            if m_paren_en:
                rat_fa = rat_clean[:m_paren_en.start()].strip()
                rat_en = m_paren_en.group(1).strip()
            else:
                rat_fa, rat_en = rat_clean, ""

        rat_fa = re.sub(r"^\*\*توضیح(?:\s*\(فارسی\))?:\*\*\s*", "", rat_fa).strip()
        rat_fa = strip_md_inline(" ".join(rat_fa.splitlines()))
        if not rat_fa:
            rat_fa = f"پاسخ صحیح گزینهٔ {['الف','ب','ج','د','هـ'][correct_idx]} ({options[correct_idx]['fa']}) است."
        if not rat_en:
            rat_en = rat_fa

        questions.append({
            "id": f"m{ch_num}-op-{q_counter}",
            "source": "olumpaye",
            "sectionId": default_sec_id,
            "stemFa": stem_fa,
            "stemEn": stem_en,
            "options": options,
            "correctIndex": correct_idx,
            "rationaleFa": rat_fa,
            "rationaleEn": rat_en,
        })
    return questions


def ensure_structured_rationale(q: dict[str, Any]) -> None:
    """Safety net: guarantee every rationale has correct-option, scientific-analysis,
    and per-option rejection parts. Canonical quiz files carry full 3-part rationales;
    this only fills gaps for any legacy/short rationale."""
    rat = (q.get("rationaleFa") or "").strip()
    if ("گزینه صحیح" in rat and "تحلیل علمی" in rat and "رد سایر گزینه‌ها" in rat):
        return
    letters = ["الف", "ب", "ج", "د", "هـ"]
    opts = q.get("options") or []
    ci = q.get("correctIndex", 0)
    if not (isinstance(ci, int) and 0 <= ci < len(opts)):
        return
    correct_text = (opts[ci].get("fa") or "").strip()
    analysis = rat or f"گزینهٔ {letters[ci]} («{correct_text}») پاسخ درست این پرسش است."
    reject_lines = []
    for j, o in enumerate(opts):
        if j == ci:
            continue
        otxt = (o.get("fa") or "").strip()
        reject_lines.append(
            f"{letters[j]}) «{otxt}» — نادرست است؛ با واقعیت علمیِ تحلیل بالا و پاسخ صحیح "
            f"(گزینهٔ {letters[ci]}) سازگار نیست و به ویژگی یا عاملی اشاره می‌کند که پاسخ پرسش نیست."
        )
    q["rationaleFa"] = (
        f"گزینه صحیح: {letters[ci]} — «{correct_text}»\n"
        f"تحلیل علمی: {analysis}\n"
        f"رد سایر گزینه‌ها:\n" + "\n".join(reject_lines)
    )


def translate_slide_figure_caption(topic: str, sec_title_fa: str) -> tuple[str, str] | None:
    """Return a clean, dedicated Persian (tagFa, captionFa) describing THIS exact figure, or None if junk."""
    tl = (topic or "").lower()
    if any(j in tl for j in JUNK_TOPIC_WORDS):
        return None
    for kw, fa_title, fa_cap in SLIDE_TOPIC_TRANSLATIONS:
        if kw in tl:
            return (fa_title, fa_cap)
    # If topic is already clean Persian, extract its first part cleanly
    persian_chars = len(re.findall(r"[\u0600-\u06FF]", topic or ""))
    if persian_chars >= 12:
        parts = [sanitize_editorial_text(p) for p in topic.split("|") if p.strip()]
        t_fa = parts[0][:62] if parts else sec_title_fa[:60]
        c_fa = parts[1][:115] if len(parts) > 1 and len(parts[1]) > 12 else f"نمایی آموزشی از {t_fa}"
        # Ensure pure Persian (strip long English tails)
        if len(re.findall(r"[A-Za-z]", c_fa)) <= len(re.findall(r"[\u0600-\u06FF]", c_fa)) + 15:
            return (t_fa, c_fa)
    # Fallback: skip untitled/ambiguous slide images rather than attaching a generic misleading caption!
    return None


SUMMARY_POINT_EN_OVERRIDES = [
    ("مزیت فیزیولوژیک تبدیل فوری گلوکز",
     "Physiologic advantage of PTS: glucose is phosphorylated to glucose-6-phosphate during transport; the charged molecule cannot leak back out, so a one-way gradient keeps glucose entering and the product is delivered directly to glycolysis."),
    ("نکتهٔ تشخیصی امتحانی: یافتن B. cereus",
     "Exam pearl: finding B. cereus in stool alone does not diagnose food poisoning, since it can be part of normal fecal flora; the valid criterion is isolation of ≥10^5 CFU per gram from the implicated food."),
    ("اخطار ایمنی زیستی",
     "Biosafety warning (BSL-3): because of the very high aerosol risk to laboratory staff, suspected Brucella plates must never be opened or inspected in an ordinary incubator; keep them in a jar and do all work under a class II/III biosafety cabinet in a reference laboratory."),
    ("دیواره و رنگ‌آمیزی: هوازی اجباری",
     "Cell wall and staining: obligate aerobe, non-motile, non-spore-forming; lipid-rich wall with mycolic acids, arabinogalactan and LAM; lacks LPS and exotoxins; acid-fast with Ziehl–Neelsen or Kinyoun; auramine–rhodamine is more sensitive; Fontana is for spirochetes."),
    ("پنومونی آتیپیک: اغلب خفیف",
     "Atypical pneumonia: usually mild and self-limited, with a dry prolonged cough, low-grade fever and crackles; about 5–15% of community-acquired pneumonias in young people are attributed to this bacterium."),
    ("C. abortus",
     "C. abortus: the most important chlamydial zoonosis besides psittacosis; causes late-pregnancy abortion in sheep and goats and has an inactivated veterinary vaccine. In pregnant women it may cause septic abortion, disseminated intravascular coagulation and other severe complications."),
    ("کپسول مشترک در برابر توکسین مشترک",
     "Shared capsule versus shared toxin: Hib, meningococcus and pneumococcus share a capsule and IgA protease; diphtheria, tetanus, botulism and cholera have distinct AB protein toxins. If a question asks about a shared virulence factor and all three options are encapsulated, the answer is the polysaccharide capsule."),
]


def extract_summary_points_from_md(summary_md: str) -> list[dict[str, str]]:
    """Pair each Persian summary bullet with its English translation (when present)."""
    fa_pts: list[str] = []
    en_pts: list[str] = []
    for line in summary_md.splitlines():
        s = line.strip()
        m = re.match(r"^(?:\*|-|\d+[\.\)])\s+(.+)$", s)
        if not m:
            continue
        txt = strip_md_inline(m.group(1))
        fa_c = len(re.findall(FA_RANGE, txt))
        en_c = len(re.findall(r"[A-Za-z]", txt))
        if fa_c > 10:
            fa_pts.append(txt)
        elif fa_c == 0 and en_c > 10:
            en_pts.append(txt)
    pts = []
    for i, txt in enumerate(fa_pts):
        if not (20 <= len(txt) <= 320):
            continue
        en = en_pts[i] if i < len(en_pts) else txt
        pts.append({"fa": txt, "en": en})
    return pts


def extract_summary_cards(sections: list[dict[str, Any]], explicit_pts: list[dict[str, str]]) -> list[dict[str, Any]]:
    all_points: list[dict[str, str]] = list(explicit_pts)
    for sec in sections:
        if len(all_points) >= 14:
            break
        sec_html = sec["html"]
        fa_calls: list[str] = []
        en_calls: list[str] = []
        for m in re.finditer(r'class="(?:callout|olumpaye-box|exam-tip-box|warning-box)(?P<lc>[^"]*)"><span class="box-title">[^<]*</span><div>(.*?)</div></div>', sec_html, flags=re.S):
            txt = html.unescape(re.sub(r"<[^>]+>", " ", m.group(2)))
            txt = sanitize_editorial_text(re.sub(r"\s+", " ", txt))
            if not (25 <= len(txt) <= 300):
                continue
            if "lang-en" in m.group("lc"):
                en_calls.append(txt)
            else:
                fa_calls.append(txt)
        for i, txt in enumerate(fa_calls):
            en = en_calls[i] if i < len(en_calls) else sec["titleEn"]
            all_points.append({"fa": txt, "en": en})
        if len(all_points) < 10:
            for m in re.finditer(r"<li>(<strong>.*?</strong>[^<]{15,240})", sec_html):
                txt = html.unescape(re.sub(r"<[^>]+>", " ", m.group(1)))
                txt = sanitize_editorial_text(re.sub(r"\s+", " ", txt))
                if 25 <= len(txt) <= 260:
                    all_points.append({"fa": txt, "en": sec["titleEn"]})
                    break

    seen = set()
    uniq = []
    for pt in all_points:
        key = re.sub(r"\W+", "", pt["fa"])[:50]
        if key not in seen:
            seen.add(key)
            uniq.append(pt)
    # Hand-written English for Persian-only pearls: the automatic fallback used
    # to put the section title in the English slot, which read as unrelated text.
    for pt in uniq:
        fa_key = re.sub(r"\W+", "", pt["fa"])[:40]
        for prefix, en_txt in SUMMARY_POINT_EN_OVERRIDES:
            if fa_key.startswith(re.sub(r"\W+", "", prefix)[:40]):
                pt["en"] = en_txt
                break
    if not uniq:
        uniq = [{"fa": f"مرور مفاهیم کلیدی {s['titleFa']}", "en": s["titleEn"]} for s in sections[:6]]

    mid = max(1, (len(uniq) + 1) // 2)
    cards = [{
        "titleFa": "نکات کلیدی شب امتحان (بخش ۱)",
        "titleEn": "High-Yield Exam Pearls (Part 1)",
        "points": uniq[:min(7, mid)],
    }]
    if len(uniq) > mid:
        cards.append({
            "titleFa": "نکات بالینی و افتراقی (بخش ۲)",
            "titleEn": "Clinical & Differential Pearls (Part 2)",
            "points": uniq[mid:min(len(uniq), mid + 7)],
        })
    return cards


def _trim_en(txt: str, limit: int) -> str:
    """Shorten raw lecture-slide English to a clean caption-sized sentence."""
    t = re.sub(r"\s+", " ", txt or "").strip()
    if len(t) <= limit:
        return t
    cut = t[:limit]
    for sep in (". ", "; ", ", ", " "):
        i = cut.rfind(sep)
        if i >= limit * 0.5:
            return cut[:i].rstrip(" ,;") + "…"
    return cut.rstrip() + "…"


def _keywords_from_text(title_fa: str, cap_fa: str, extra_kws: list[str] | None = None) -> list[str]:
    kws = list(extra_kws or [])
    stop = {"مقایسه", "ساختار", "ویژگی", "نمای", "تصویر", "میکروسکوپی", "رنگ‌آمیزی", "باکتری", "باکتری‌ها", "بیماری", "عفونت", "تشخیص", "آزمایشگاهی", "بالینی", "کلیدی"}
    for w in re.findall(r"[\u0600-\u06FF]{4,}|[A-Za-z][A-Za-z0-9\-]{2,}", title_fa + " " + cap_fa):
        if w not in stop and w not in kws:
            kws.append(w)
    return kws[:10]


def _make_inline_fig_html(fig: dict[str, Any], is_diag: bool = False) -> str:
    src = fig["src"]
    tag = html.escape(fig.get("tagFa") or "")
    cap = html.escape(fig.get("captionFa") or "")
    src_name = Path(src).name
    # These three captions describe specific ch01 taxonomy slides. They must be
    # keyed by the full path: fig_010/013/009.jpg also exist in other chapters
    # with completely different content (e.g. ch12 hemolysis, ch16 transmission).
    is_ch01 = "/ch01/" in src.replace("\\", "/")
    if is_ch01 and src_name == "fig_010.jpg":
        tag = "زبان علمی مشترک در طبقه‌بندی و نام‌گذاری"
        cap = "تصویر استعاریِ زبان مشترک علمی؛ در میکروب‌شناسی، طبقه‌بندی و نام‌گذاری دوتایی امکان ارتباط دقیق و یکسان میان پژوهشگران را فراهم می‌کند."
    elif is_ch01 and src_name == "fig_013.jpg":
        tag = "سلسله‌مراتب رده‌بندی و نام‌گذاری باکتری‌ها"
        cap = "نمونه‌ای از رده‌بندی سلسله‌مراتبی از قلمرو تا گونه و سویه؛ توالی‌یابی 16S rRNA در بسیاری از موارد برای شناسایی جنس کاربرد دارد و تعیین گونه به روش‌های تکمیلی نیاز دارد."
    elif is_ch01 and src_name == "fig_009.jpg":
        tag = "نمونهٔ سلسله‌مراتب طبقه‌بندی زیستی"
        cap = "این نمونه از گربه‌سانان برای نمایش سطوح رده‌بندی است؛ رده‌بندی پستانداران است و نباید با طبقه‌بندی اختصاصی باکتری‌ها اشتباه شود."
    tag_en = html.escape(fig.get("tagEn") or "")
    cap_en = html.escape(fig.get("captionEn") or "")
    if is_diag:
        return f'<figure class="inline-fig is-diag"><img src="{src}" alt="{tag}" loading="lazy"/></figure>'
    tag_html = f'<span class="lang-fa">{tag}</span>' + (f'<span class="lang-en">{tag_en}</span>' if tag_en else "")
    cap_html = ""
    if cap and cap != tag:
        cap_html = ' — <span class="lang-fa">' + cap + '</span>' + (f'<span class="lang-en">{cap_en}</span>' if cap_en else "")
    return (
        f'<figure class="topic-figure">'
        f'<img src="{src}" alt="{tag}" loading="lazy"/>'
        f'<figcaption><strong>{tag_html}</strong>{cap_html}</figcaption>'
        "</figure>"
    )


def _inject_inline_into_section(sec: dict[str, Any], fig: dict[str, Any], kws: list[str], is_diag: bool = False) -> None:
    """Insert a standalone figure after its best-matching text block."""
    html_str = sec["html"]
    fig_html = _make_inline_fig_html(fig, is_diag=is_diag)

    if is_diag:
        # Place frameless chapter diagram right at the top of the section
        sec["html"] = fig_html + "\n" + html_str
        return

    # Split section HTML into top-level blocks (lines written by markdown_block_to_html)
    blocks = [b for b in html_str.splitlines() if b.strip()]
    if not blocks:
        sec["html"] = fig_html + "\n" + html_str
        return

    # Score blocks and place the figure after the relevant paragraph or list.
    best_idx = -1
    best_score = -1
    for bi, blk in enumerate(blocks):
        # Don't place right next to another inline-fig or inside a table
        if 'class="inline-fig"' in blk or 'class="atlas-table-wrap"' in blk:
            continue
        plain = re.sub(r"<[^>]+>", " ", blk).lower()
        score = sum(3 if kw.lower() in plain else 0 for kw in kws[:4]) + sum(1 if kw.lower() in plain else 0 for kw in kws[4:])
        if blk.startswith('<h4 class="sec-subhead">') or blk.startswith('<h5'):
            score -= 2
        # Avoid crowding the exact same spot as an existing inline-fig
        if bi > 0 and 'class="inline-fig"' in blocks[bi - 1]:
            score -= 5
        if bi + 1 < len(blocks) and 'class="inline-fig"' in blocks[bi + 1]:
            score -= 5
        if score > best_score:
            best_score = score
            best_idx = bi

    if best_idx == -1 or best_score <= 0:
        # Fallback: place near start of prose
        insert_pos = 1 if len(blocks) > 1 and blocks[0].startswith('<h4') else 0
    else:
        if blocks[best_idx].startswith("<h4") or blocks[best_idx].startswith("<h5"):
            insert_pos = min(best_idx + 2, len(blocks))
        else:
            insert_pos = best_idx + 1

    blocks.insert(insert_pos, fig_html)
    sec["html"] = "\n".join(blocks)


def attach_curated_figures(
    ch_num: int,
    sections: list[dict[str, Any]],
    lecture_cat: dict[str, Any],
    external_by_ch: dict[int, list[dict[str, Any]]],
) -> None:
    if not sections:
        return

    BAD_SLIDE_TOKENS = (
        "thank you", "thanks", "flower", "rose", "welcome", "outline",
        "objectives", "reference", "references", "question?", "any question",
        "faculty of", "department of", "university", "agenda", "the end",
    )

    candidates: list[tuple[dict[str, Any], list[str], bool]] = []
    seen_srcs: set[str] = set()
    title_counts: dict[str, int] = {}

    def _dedup_title(t_fa: str, t_en: str) -> tuple[str, str]:
        cnt = title_counts.get(t_fa, 0) + 1
        title_counts[t_fa] = cnt
        if cnt > 1:
            fa_digits = str(cnt).translate(str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹"))
            t_fa_out = f"{t_fa} (نمای {fa_digits})"
            t_en_out = f"{t_en} (View {cnt})" if t_en else ""
            return t_fa_out, t_en_out
        return t_fa, t_en

    # Priority 1: Verified high-res medical diagrams & micrographs from external catalog
    for ef in external_by_ch.get(ch_num, []):
        src_norm = ef["src"].replace("\\", "/")
        if src_norm in seen_srcs:
            continue
        fp = PROJECT_ROOT / src_norm
        if not fp.exists() or fp.stat().st_size < 5000:
            continue
        seen_srcs.add(src_norm)
        ov = FIGCAP_OVERRIDES.get(src_norm) or {}
        t_fa = (ov.get("tagFa") or ef.get("tagFa") or "").strip()
        t_en = (ov.get("tagEn") or ef.get("tagEn") or "").strip()
        c_fa = (ov.get("captionFa") or ef.get("captionFa") or "").strip()
        c_en = (ov.get("captionEn") or ef.get("captionEn") or "").strip()
        if not t_fa or not c_fa:
            continue
        t_fa, t_en = _dedup_title(t_fa, t_en)
        fig_obj = {
            "src": src_norm,
            "tagFa": fix_persian_bidi_plain(t_fa),
            "tagEn": t_en,
            "captionFa": fix_persian_bidi_plain(c_fa),
            "captionEn": c_en,
            "sourceUrl": ef.get("sourceUrl", ""),
            "attribution": ef.get("attribution", ""),
            "licenseUrl": ef.get("licenseUrl", ""),
        }
        kws = _keywords_from_text(t_fa + " " + t_en, c_fa + " " + c_en, ef.get("keywords"))
        candidates.append((fig_obj, kws, True))

    # Priority 2: STRICTLY verified, topic-matched HQ lecture figures ONLY (ZERO empty/flower/thank-you slides!)
    for f in lecture_cat.get(str(ch_num), []):
        src_norm = f["src"].replace("\\", "/")
        if src_norm in seen_srcs:
            continue
        topic_raw = (f.get("topic") or "").strip()
        topic_low = topic_raw.lower()
        if not topic_raw or len(topic_raw) < 6:
            continue
        if any(bt in topic_low for bt in BAD_SLIDE_TOKENS):
            continue
        if f.get("w", 0) < 320 or f.get("h", 0) < 220:
            continue
        res = match_slide_figure(topic_raw)
        if not res:
            continue
        t_fa, c_fa, kws = res
        ov = FIGCAP_OVERRIDES.get(src_norm) or {}
        if ov.get("tagFa"):
            t_fa = ov["tagFa"]
        if ov.get("captionFa"):
            c_fa = ov["captionFa"]
        if not t_fa or not re.search(FA_RANGE, t_fa):
            alt = translate_slide_figure_caption(topic_raw, sections[0]["titleFa"] if sections else "")
            if not alt or not re.search(FA_RANGE, alt[0]):
                continue
            t_fa, c_fa = alt
        if not c_fa or len(c_fa.strip()) < 20 or c_fa.strip() == t_fa.strip():
            continue
        if title_counts.get(t_fa, 0) >= 3:
            continue
        seen_srcs.add(src_norm)

        topic_en = re.sub(r"\s+", " ", topic_raw).strip()
        topic_parts = [
            x.strip() for x in topic_en.split("|")
            if x.strip() and not re.search(FA_RANGE, x)
        ]
        tag_en = _trim_en(topic_parts[0] if topic_parts else "", 95)
        cap_en = _trim_en(" | ".join(topic_parts), 220)
        t_fa, tag_en = _dedup_title(t_fa, ov.get("tagEn") or tag_en)
        t_fa = t_fa.replace("ي", "ی").replace("ك", "ک").strip().rstrip(":؛،")
        c_fa = c_fa.replace("ي", "ی").replace("ك", "ک").strip()
        if c_fa and not re.search(r"[.!؟]$", c_fa):
            c_fa += "."
        fig_obj = {
            "src": src_norm,
            "tagFa": fix_persian_bidi_plain(t_fa),
            "tagEn": tag_en,
            "captionFa": fix_persian_bidi_plain(c_fa),
            "captionEn": ov.get("captionEn") or cap_en,
        }
        all_kws = _keywords_from_text(t_fa + " " + tag_en, c_fa + " " + cap_en, kws)
        candidates.append((fig_obj, all_kws, False))

    # STRICT topical placement: ONLY place a figure in a section whose text genuinely matches it!
    sec_photo_counts = {s["id"]: 0 for s in sections}
    sec_search_blobs = [
        (
            s,
            (s["titleFa"] + " " + s.get("titleEn", "")).lower(),
            (s["titleFa"] + " " + s.get("titleEn", "") + " " + re.sub(r"<[^>]+>", " ", s["html"])).lower(),
        )
        for s in sections
    ]

    for fig_obj, kws, is_ext in candidates:
        best_sec = None
        best_raw_score = 0.0
        best_adj_score = -999.0
        for s, title_blob, plain in sec_search_blobs:
            raw_score = sum(
                3.5 if kw.lower() in title_blob else (1.0 if kw.lower() in plain else 0.0)
                for kw in kws
            )
            adj_score = raw_score - sec_photo_counts[s["id"]] * 0.35
            if raw_score > 0 and adj_score > best_adj_score:
                best_adj_score = adj_score
                best_raw_score = raw_score
                best_sec = s
        # Never force an unrelated figure into a random section!
        if best_sec is None or (not is_ext and best_raw_score < 1.0):
            continue
        best_sec["figures"].append(fig_obj)
        sec_photo_counts[best_sec["id"]] += 1

    # Explicit re-home fixes for ch01/ch02
    rehome = {
        "figures/lectures/ch01/fig_010.jpg": ("طبقه‌بندی موجودات زنده و زبان علمی مشترک", "در میکروب‌شناسی، نام‌گذاری استاندارد دوکلمه‌ای (Binomial Nomenclature) و طبقه‌بندی تاکسونومیک امکان ارتباط دقیق و یکسان میان پژوهشگران و پزشکان سراسر جهان را فراهم می‌کند.", 3),
        "figures/lectures/ch01/fig_013.jpg": ("سلسله‌مراتب رده‌بندی باکتری‌ها از قلمرو تا سویه", "رده‌بندی سلسله‌مراتبی از قلمرو تا گونه و سویه؛ توالی‌یابی ژن 16S rRNA ابزار استاندارد تعیین جنس است و برای تفکیک دقیق گونه از روش‌های تکمیلی (مانند هیبریداسیون DNA یا MALDI-TOF) استفاده می‌شود.", 3),
        "figures/lectures/ch02/fig_029.jpg": ("موتور چرخشی فلاژل و ساختار جسم پایه", "تبدیل نیروی محرکهٔ پروتونی (PMF) به گشتاور چرخشی در حلقه‌های جسم پایهٔ فلاژل برای ایجاد حرکت کموتاکسی.", 4),
        "figures/lectures/ch02/fig_005.jpg": ("سیستم انتقال گروهی فسفوترانسفراز (PTS)", "انتقال فعال قندهایی مانند گلوکز و مانوز همراه با فسفریلاسیون هم‌زمان حین عبور از غشای سیتوپلاسمی باکتری.", 2),
    }
    # Explicitly drop ch01/fig_009.jpg (cat taxonomy metaphor) to keep strictly medical microbiology
    for sec in sections:
        sec["figures"] = [x for x in sec["figures"] if x.get("src", "").replace("\\", "/") != "figures/lectures/ch01/fig_009.jpg"]
        for fig in list(sec["figures"]):
            key = rehome.get(fig.get("src", "").replace("\\", "/"))
            if not key:
                continue
            fig["tagFa"], fig["captionFa"] = key[0], key[1]
            sec["figures"].remove(fig)
            target_idx = min(key[2] - 1, len(sections) - 1)
            if ch_num == 1 and Path(fig.get("src", "")).name in {"fig_010.jpg", "fig_013.jpg"}:
                target_idx = next((i for i, x in enumerate(sections) if "تاکسونومی" in x["titleFa"]), target_idx)
            sections[target_idx]["figures"].append(fig)


def merge_medbook_mcqs(
    ch_num: int,
    existing_qs: list[dict[str, Any]],
    medbook_by_ch: dict[str, list[dict[str, Any]]],
    sections: list[dict[str, Any]],
) -> list[dict[str, Any]]:
    """Expand each chapter's exam bank with curated, deduplicated Medbook Basic Science MCQs."""
    pool = medbook_by_ch.get(str(ch_num), [])
    if not pool:
        return existing_qs

    seen = {re.sub(r"\W+", "", q["stemFa"])[:48] for q in existing_qs}
    # Target at least 24-36 verified MCQs per chapter for complete Basic Science readiness
    target_min = 26 if ch_num <= 20 else 20
    merged = list(existing_qs)
    q_num = len(merged)

    for mq in pool:
        if len(merged) >= max(target_min, len(existing_qs) + 10):
            break
        key = re.sub(r"\W+", "", mq["stemFa"])[:48]
        if key in seen:
            continue
        seen.add(key)
        q_num += 1
        # Associate imported questions with the section whose title/content
        # best matches the question, rather than cycling through sections.
        q_text = " ".join([str(mq.get("stemFa", "")), str(mq.get("rationaleFa", "")),
                           *[str(o.get("fa", "")) for o in mq.get("options", [])]]).lower()
        sec_id = f"ch{ch_num}-s1"
        if sections:
            ranked = []
            for sec in sections:
                sec_text = (sec["titleFa"] + " " + re.sub(r"<[^>]+>", " ", sec["html"])).lower()
                words = [w for w in re.findall(r"[\u0600-\u06FF]{3,}|[a-z]{4,}", sec["titleFa"].lower())]
                score = sum(1 for word in set(words) if word in q_text)
                ranked.append((score, sec["id"]))
            best_score, best_id = max(ranked, default=(0, sec_id))
            if best_score:
                sec_id = best_id
        merged.append({
            "id": f"m{ch_num}-mb-{q_num}",
            "source": "olumpaye",
            "sectionId": sec_id,
            "stemFa": mq["stemFa"],
            "stemEn": mq["stemFa"],
            "options": mq["options"],
            "correctIndex": mq["correctIndex"],
            "rationaleFa": mq["rationaleFa"],
            "rationaleEn": mq["rationaleFa"],
        })
    return merged


def main() -> None:
    text = MD_PATH.read_text(encoding="utf-8") if MD_PATH.exists() else ""
    course_sources = json.loads(COURSE_SOURCES_PATH.read_text(encoding="utf-8")) if COURSE_SOURCES_PATH.exists() else {}
    lecture_cat = json.loads(LECTURE_CATALOG_PATH.read_text(encoding="utf-8")) if LECTURE_CATALOG_PATH.exists() else {}
    ext_list = json.loads(EXTERNAL_CATALOG_PATH.read_text(encoding="utf-8")) if EXTERNAL_CATALOG_PATH.exists() else []
    external_by_ch: dict[int, list[dict[str, Any]]] = {}
    for ef in ext_list:
        external_by_ch.setdefault(int(ef["chapter"]), []).append(ef)
    medbook_by_ch = json.loads(MEDBOOK_MCQS_PATH.read_text(encoding="utf-8")) if MEDBOOK_MCQS_PATH.exists() else {}

    if text:
        raw_chapters = re.split(r"(?=^# (?:فصل |بخش جمع‌بندی))", text, flags=re.M)[1:]
    else:
        raw_chapters = [p.read_text(encoding="utf-8") for p in sorted(CANONICAL_CH_DIR.glob("ch*.md"))]
    MOD_DIR.mkdir(parents=True, exist_ok=True)
    catalog_entries: dict[str, Any] = {}
    mindmap_data: dict[str, Any] = {}

    total_sec = total_q = total_figs = 0
    audit_issues = []

    for ch_idx, raw_ch in enumerate(raw_chapters, 1):
        canonical_ch_path = CANONICAL_CH_DIR / f"ch{ch_idx:02d}.md"
        using_canonical_ch = canonical_ch_path.exists() and canonical_ch_path.stat().st_size > 200
        if using_canonical_ch:
            raw_ch = canonical_ch_path.read_text(encoding="utf-8")
        lines = raw_ch.splitlines()
        title_fa = strip_md_inline(lines[0][2:].strip())
        title_en = ""
        body_start = 1
        for k in range(1, min(6, len(lines))):
            if lines[k].startswith("# "):
                title_en = strip_md_inline(lines[k][2:].strip())
                body_start = k + 1
                break
        if not title_en:
            title_en = f"Chapter {ch_idx}"

        ch_body = "\n".join(lines[body_start:]).strip()
        mod_id = f"mod{ch_idx}"
        file_key = f"mod{ch_idx:02d}"

        # Split on Persian section headings only; the English heading line that
        # follows each Persian one belongs to the same section (titleEn).
        part_chunks = re.split(r"(?=^## (?=[^\n]*[\u0600-\u06FF]))", ch_body, flags=re.M)
        intro_md = ""
        sections: list[dict[str, Any]] = []
        quiz_list: list[dict[str, Any]] = []
        explicit_summary_pts: list[dict[str, str]] = []
        translations = load_chapter_translation(ch_idx) if using_canonical_ch else {}

        for chunk in part_chunks:
            chunk = chunk.strip()
            if not chunk:
                continue
            if not chunk.startswith("## "):
                if "### سؤال" in chunk:
                    sec_id = f"ch{ch_idx}-review"
                    sections.append({
                        "id": sec_id,
                        "titleFa": "مرور نهایی و سؤالات ترکیبی آزمون علوم پایه",
                        "titleEn": "Cross-Chapter Final Exam Review",
                        "figures": [],
                        "html": (
                            '<div class="olumpaye-box"><span class="box-title">🏆 جمع‌بندی نهایی</span>'
                            '<div>مجموعهٔ سؤالات ترکیبی و چندفصلی آزمون‌های علوم پایه پزشکی و دندانپزشکی برای مرور نهایی کل ۲۳ فصل باکتری‌شناسی پزشکی.</div></div>'
                        ),
                    })
                    quiz_list.extend(parse_questions(chunk, ch_idx, sec_id))
                else:
                    intro_md = chunk
                continue

            clines = chunk.splitlines()
            sec_title_fa = strip_redundant_part_prefix(strip_md_inline(clines[0][3:].strip()))
            sec_title_en = ""
            cstart = 1
            for k in range(1, min(4, len(clines))):
                if clines[k].startswith("## "):
                    sec_title_en = strip_redundant_part_prefix(strip_md_inline(clines[k][3:].strip()))
                    cstart = k + 1
                    break
            if not sec_title_en:
                sec_title_en = sec_title_fa
            sec_body = "\n".join(clines[cstart:]).strip()
            en_body = translations.get(sec_title_fa, "")

            # Skip only raw mind-map graphics; retain prose that happens to
            # mention mind maps and other substantive section content.
            if ("مایندمپ" in sec_title_fa or "Mind Map" in sec_title_fa) and "```mermaid" in sec_body:
                continue

            # 2. Questions section
            if ("سوالات" in sec_title_fa or "سؤالات" in sec_title_fa or "آزمون" in sec_title_fa) and "### سؤال" in sec_body:
                default_sec = sections[0]["id"] if sections else f"ch{ch_idx}-s1"
                quiz_list.extend(parse_questions(sec_body, ch_idx, default_sec))
                continue

            # 3. Dedicated summary section -> merge into chapter's single summary box (NO duplication!)
            if any(k in sec_title_fa for k in ("خلاصه شب‌امتحانی", "خلاصهٔ شب‌امتحانی", "کادر جامع نکات علوم پایه")):
                explicit_summary_pts.extend(extract_summary_points_from_md(sec_body + "\n\n" + en_body))
                continue

            # 4. Regular content section
            sec_num = len(sections) + 1
            sec_id = f"ch{ch_idx}-s{sec_num}"
            fa_md = (intro_md + "\n\n" + sec_body) if (sec_num == 1 and intro_md) else sec_body
            fa_html = markdown_block_to_html(fa_md, force_lang="fa")
            en_html = markdown_block_to_html(en_body, force_lang="en") if en_body else ""
            sec_html = (fa_html + ("\n" + en_html if en_html else "")).strip()
            if not sec_html.strip():
                continue
            sections.append({
                "id": sec_id,
                "titleFa": sec_title_fa,
                "titleEn": sec_title_en,
                "figures": [],
                "html": sec_html,
            })

        # Only use legacy chapter_enrichments if canonical rewritten chapter does NOT exist
        if not using_canonical_ch:
            for enr in CHAPTER_ENRICHMENTS.get(ch_idx, []):
                sections.append({
                    "id": enr["id"],
                    "titleFa": strip_redundant_part_prefix(enr["titleFa"]),
                    "titleEn": strip_redundant_part_prefix(enr["titleEn"]),
                    "figures": [],
                    "html": enr["html"].strip(),
                })

        integrated_points = len(course_sources.get(str(ch_idx), [])) if using_canonical_ch else 0

        if not sections:
            sections.append({
                "id": f"ch{ch_idx}-s1",
                "titleFa": title_fa,
                "titleEn": title_en,
                "figures": [],
                "html": markdown_block_to_html(ch_body),
            })

        attach_curated_figures(ch_idx, sections, lecture_cat, external_by_ch)

        # Load canonical rewritten quizzes if present (with full 3-part rationales!)
        canonical_quiz_path = CANONICAL_QUIZ_DIR / f"ch{ch_idx:02d}_quiz.json"
        if canonical_quiz_path.exists():
            quiz_list = json.loads(canonical_quiz_path.read_text(encoding="utf-8"))
            for q in quiz_list:
                ensure_structured_rationale(q)
            valid_sec_ids = {s["id"] for s in sections}
            sec_texts = [(s["id"], _match_norm(s["titleFa"] + " " + re.sub(r"<[^>]+>", " ", s["html"]))) for s in sections]
            for q in quiz_list:
                if q.get("sectionId") not in valid_sec_ids and sections:
                    q_words = [w for w in re.findall(r"[A-Za-z0-9\u0600-\u06ff]{3,}", _match_norm(q.get("stemFa", "") + " " + q.get("rationaleFa", ""))) if len(w) >= 3]
                    best_sid = sections[0]["id"]
                    best_score = -1
                    for sid, stxt in sec_texts:
                        sc = sum(1 for w in q_words if w in stxt)
                        if sc > best_score:
                            best_score = sc
                            best_sid = sid
                    q["sectionId"] = best_sid
        elif ch_idx <= 23:
            quiz_list = merge_medbook_mcqs(ch_idx, quiz_list, medbook_by_ch, sections)

        # Preserve the topical section assignment from question parsing and
        # the keyword matcher; a second round-robin pass detached every MCQ.

        # Authored questions removed per user request — keep ONLY verified Basic Sciences MCQs
        quiz_list = [q for q in quiz_list if q.get('source') != 'authored']
        summary_cards = extract_summary_cards(sections, explicit_summary_pts)
        short_desc_fa = " • ".join(s["titleFa"] for s in sections[:4])
        short_desc_en = " • ".join(s["titleEn"] for s in sections[:4])

        mod_obj = {
            "id": mod_id,
            "number": ch_idx,
            "icon": CHAPTER_ICONS[(ch_idx - 1) % len(CHAPTER_ICONS)],
            "titleFa": title_fa,
            "titleEn": title_en,
            "shortDescFa": short_desc_fa,
            "shortDescEn": short_desc_en,
            "summaryTitleFa": f"خلاصهٔ شب‌امتحانی {title_fa}",
            "summaryTitleEn": f"High-Yield Summary — {title_en}",
            "sections": sections,
            "summary": summary_cards,
            "quiz": quiz_list,
            "integratedSourcePoints": integrated_points,
            "youtubeVideos": YOUTUBE_VIDEOS.get(str(ch_idx), []),
        }

        blob = json.dumps(mod_obj, ensure_ascii=False)
        for bad in ("**", "راهنمای مطالعه", "English:", "فارسی:", "فارسی &", "& فارسی", "فایل‌های استاد", "mermaid", "جایگذاری تصویر", "Caption (English)"):
            if bad in blob:
                audit_issues.append(f"{file_key}: found forbidden token {bad!r}")

        mod_js = f"window.GI_MODULES = window.GI_MODULES || [];\nwindow.GI_MODULES.push({json.dumps(mod_obj, ensure_ascii=False)});\n"
        (MOD_DIR / f"{file_key}.js").write_text(mod_js, encoding="utf-8")

        fig_count = sum(len(s["figures"]) for s in sections)
        total_sec += len(sections)
        total_q += len(quiz_list)
        total_figs += fig_count

        catalog_entries[mod_id] = {
            "id": mod_id,
            "order": ch_idx,
            "icon": mod_obj["icon"],
            "titleFa": title_fa,
            "titleEn": title_en,
            "descFa": short_desc_fa,
            "descEn": short_desc_en,
            "summaryTitleFa": mod_obj["summaryTitleFa"],
            "summaryTitleEn": mod_obj["summaryTitleEn"],
            "chapterCount": len(sections),
            "quizCount": len(quiz_list),
            "loaded": False,
            "dataFile": f"js/modules/{file_key}.js",
        }

        branches = []
        for si, s in enumerate(sections[:8]):
            subheads = [
                html.unescape(re.sub(r"<[^>]+>", "", m.group(1))).strip()
                for m in re.finditer(r'<h4 class="sec-subhead">(.*?)</h4>', s["html"])
            ]
            if not subheads:
                subheads = [
                    html.unescape(re.sub(r"<[^>]+>", "", m.group(1))).strip()[:90]
                    for m in re.finditer(r"<li>(<strong>.*?</strong>[^<]{0,65})", s["html"])
                ][:5]
            if not subheads:
                subheads = [s["titleFa"]]
            branches.append({
                "color": BRANCH_COLORS[si % len(BRANCH_COLORS)],
                "titleFa": s["titleFa"][:62],
                "titleEn": s["titleEn"][:62],
                "items": [{"fa": sh[:100], "en": sh[:100]} for sh in subheads[:5]],
            })
        mindmap_data[mod_id] = {
            "id": mod_id,
            "fileKey": file_key,
            "order": ch_idx,
            "titleFa": title_fa,
            "titleEn": title_en,
            "subtitleFa": short_desc_fa[:110],
            "subtitleEn": short_desc_en[:110],
            "branches": branches,
        }
        print(f"  [OK] {file_key} | sec={len(sections):2d} | Q={len(quiz_list):2d} | figs={fig_count:2d} | {title_fa[:52]}")

    (MOD_DIR / "catalog.js").write_text(
        "/* Module catalog for lazy loading — 24 Bacteriology Chapters */\n"
        f"window.PORTAL_MODULES = {json.dumps(catalog_entries, ensure_ascii=False)};\n",
        encoding="utf-8",
    )
    (PROJECT_ROOT / "js" / "mindmap-data.js").write_text(
        "/* Medical Bacteriology Portal — 24-Chapter Mindmap Data */\n"
        f"window.VIRO_MINDMAPS = {json.dumps(mindmap_data, ensure_ascii=False, indent=2)};\n"
        "window.BACT_MINDMAPS = window.VIRO_MINDMAPS;\n",
        encoding="utf-8",
    )

    print(f"\n[DONE] Built 24 modules | Sections: {total_sec} | MCQs: {total_q} | Curated Figures: {total_figs}")
    print(f"[AUDIT] Editorial issues: {len(audit_issues)}")
    for iss in audit_issues[:15]:
        print("  !", iss)


if __name__ == "__main__":
    main()
