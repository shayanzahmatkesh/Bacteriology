#!/usr/bin/env python3
"""
Lossless, CRC-safe extraction of ALL course sources into per-chapter source bundles.
Covers 100% of:
  - All 22 PPTX slide decks + speaker notes (direct XML extraction, bypasses corrupt media CRC)
  - Slide PDFs (L2 - Normal flora.pdf, teicoic roles.pdf)
  - All 13 دوره 52 lecture PDFs
  - All 12 دوره 57 lecture PDFs
  - Both research articles (intera&extra bacteria lifestyle.pdf, s13613-021-00976-5.pdf)
  - All 8 متن جلسه اول..هشتم.md transcripts
  - all_slides_notes.txt
  - ویس اسلاید.txt (cleanly segmented by exact topic boundaries)
  - Existing chapter text & enrichments (as reference baseline so zero facts are lost)
"""
from __future__ import annotations

import json
import os
import re
import sys
import unicodedata
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

PROJECT_ROOT = Path(r"C:\Users\Shayan\Desktop\پروژه باکتری")
THEORY_ROOT = Path(r"C:\Users\Shayan\Videos\باکتری\باکتری تئوری")
SLIDES_DIR = THEORY_ROOT / "اسلاید"
D52_DIR = THEORY_ROOT / "جزوه" / "دوره 52"
D57_DIR = THEORY_ROOT / "جزوه" / "دوره 57"
ARTICLES_DIR = THEORY_ROOT / "مقاله"
OUT_DIR = PROJECT_ROOT / "python" / "extracted_sources"
QUIZ_DIR = PROJECT_ROOT / "content" / "quizzes"
CH_DIR = PROJECT_ROOT / "content" / "chapters"

import pymupdf


def norm(txt: str) -> str:
    txt = unicodedata.normalize("NFKC", txt)
    txt = txt.replace("\u200f", "").replace("\u200e", "").replace("\ufeff", "")
    txt = re.sub(r"[ \t]+", " ", txt)
    txt = re.sub(r"\n{3,}", "\n\n", txt)
    return txt.strip()


def extract_pptx_xml(pptx_path: Path) -> str:
    """Extract all slide & notes text directly from PPTX XML without reading media blobs (CRC-safe)."""
    ns = {"a": "http://schemas.openxmlformats.org/drawingml/2006/main"}
    out = []
    with zipfile.ZipFile(pptx_path, "r") as z:
        slides = sorted(
            [n for n in z.namelist() if re.match(r"ppt/slides/slide\d+\.xml$", n)],
            key=lambda x: int(re.search(r"slide(\d+)\.xml$", x).group(1)),
        )
        notes_map = {}
        for n in z.namelist():
            m = re.match(r"ppt/notesSlides/notesSlide(\d+)\.xml$", n)
            if m:
                notes_map[int(m.group(1))] = n

        for sname in slides:
            snum = int(re.search(r"slide(\d+)\.xml$", sname).group(1))
            root = ET.fromstring(z.read(sname))
            paras = []
            for p in root.findall(".//a:p", ns):
                t = "".join(el.text for el in p.findall(".//a:t", ns) if el.text)
                t = norm(t)
                if t:
                    paras.append(t)
            note_txt = ""
            if snum in notes_map:
                nroot = ET.fromstring(z.read(notes_map[snum]))
                np = []
                for p in nroot.findall(".//a:p", ns):
                    t = "".join(el.text for el in p.findall(".//a:t", ns) if el.text)
                    t = norm(t)
                    if t and not re.fullmatch(r"\d+", t):
                        np.append(t)
                note_txt = "\n".join(np)
            if paras or note_txt:
                block = f"--- Slide {snum} ---\n" + "\n".join(paras)
                if note_txt:
                    block += f"\n[Notes Slide {snum}]: {note_txt}"
                out.append(block)
    return "\n\n".join(out)


def extract_pdf(pdf_path: Path, page_range: tuple[int, int] | None = None) -> str:
    doc = pymupdf.open(str(pdf_path))
    start = (page_range[0] - 1) if page_range else 0
    end = page_range[1] if page_range else len(doc)
    pages = []
    for i in range(max(0, start), min(len(doc), end)):
        t = norm(doc[i].get_text("text"))
        if t:
            pages.append(f"--- Page {i+1} ---\n{t}")
    doc.close()
    return "\n\n".join(pages)


def parse_all_slides_notes() -> dict[str, str]:
    p = THEORY_ROOT / "all_slides_notes.txt"
    txt = p.read_text(encoding="utf-8", errors="replace")
    parts = re.split(r"={10,}\s*فایل:\s*(.+?)\s*={10,}", txt)
    res = {}
    for i in range(1, len(parts), 2):
        fname = parts[i].strip()
        body = parts[i + 1].strip() if i + 1 < len(parts) else ""
        res[fname] = body
    return res


def get_voice_segments() -> dict[int, list[tuple[str, str]]]:
    """Exact line-range mapping of ویس اسلاید.txt to chapters."""
    lines = (THEORY_ROOT / "ویس اسلاید.txt").read_text(encoding="utf-8", errors="replace").splitlines()

    def sl(a: int, b: int) -> str:
        return "\n".join(lines[a - 1 : b]).strip()

    return {
        1: [
            ("ویس اسلاید — تاکسونومی باکتری‌ها (L412-469)", sl(412, 469)),
            ("ویس اسلاید — مقدمه و تاریخچه میکروب‌شناسی (L1194-1363)", sl(1194, 1363)),
        ],
        2: [
            ("ویس اسلاید — ساختار سلول پروکاریوت/یوکاریوت و رنگ‌آمیزی (L602-721)", sl(602, 721)),
            ("ویس اسلاید — میکروسکوپی و روش‌های مطالعه (L1531-1615)", sl(1531, 1615)),
        ],
        3: [
            ("ویس اسلاید — رشد باکتری‌ها و نیازمندی‌های اتمسفری (L1086-1179)", sl(1086, 1179)),
        ],
        4: [
            ("ویس اسلاید — استریل‌سازی، ضدعفونی‌کننده‌ها و بیوسیدها (L262-411)", sl(262, 411)),
        ],
        5: [
            ("ویس اسلاید — مکانیسم‌های بیماری‌زایی باکتری‌ها (L1364-1530)", sl(1364, 1530)),
            ("ویس اسلاید — روش‌های مطالعه و تشخیص آزمایشگاهی باکتری‌ها (L1531-1695)", sl(1531, 1695)),
        ],
        6: [
            ("ویس اسلاید — ژنتیک باکتری‌ها (L722-848)", sl(722, 848)),
        ],
        7: [
            ("ویس اسلاید — آنتی‌بیوتیک‌ها فارسی و انگلیسی (L1-261)", sl(1, 261)),
        ],
        9: [
            ("ویس اسلاید — خانواده انتروباکتریاسه (L470-601)", sl(470, 601)),
        ],
        10: [
            ("ویس اسلاید — خانواده انتروباکتریاسه (L470-601)", sl(470, 601)),
        ],
        12: [
            ("ویس اسلاید — استرپتوکوک‌ها و انتروکوک‌ها (L1886-2037)", sl(1886, 2037)),
        ],
        13: [
            ("ویس اسلاید — نایسریاها (L1696-1885)", sl(1696, 1885)),
        ],
        14: [
            ("ویس اسلاید — باسیل‌های گرم مثبت غیراسپوردار (L849-966)", sl(849, 966)),
            ("ویس اسلاید — باسیل‌های گرم مثبت اسپوردار (L967-1085)", sl(967, 1085)),
        ],
        17: [
            ("ویس اسلاید — بروسلا (L1180-1193)", sl(1180, 1193)),
        ],
    }


# Authoritative 100% source mapping for all 23 chapters
CHAPTER_SOURCE_MAP: dict[int, dict[str, list]] = {
    1: {
        "slides": ["History of Microbiology_play_farsi.pptx", "Classification_play-farsi (3).pptx"],
        "d52": [("جلسه 1 باکتری‌شناسی.pdf", None)],
        "d57": [("جلسه یک و دو - مقدمات باکتری شناسی.pdf", (1, 15))],
        "sessions": ["متن جلسه اول.md"],
        "articles": [],
    },
    2: {
        "slides": ["Eukaryotic vs prokaryotic cells_play-farsi.pptx", "teicoic roles.pdf"],
        "d52": [("جلسه 1 باکتری‌شناسی.pdf", None), ("جلسه 2 باکتری‌شناسی.pdf", None)],
        "d57": [("جلسه یک و دو - مقدمات باکتری شناسی.pdf", (10, 33))],
        "sessions": ["متن جلسه دوم.md"],
        "articles": [],
    },
    3: {
        "slides": ["Growth of bacteria_play_farsi.pptx"],
        "d52": [("جلسه 2 باکتری‌شناسی.pdf", (10, 18)), ("جلسه 3 باکتری‌شناسی.pdf", None), ("جلسه 4 باکتری‌شناسی.pdf", (1, 3))],
        "d57": [("جلسه یک و دو - مقدمات باکتری شناسی.pdf", (22, 33))],
        "sessions": ["متن جلسه سوم.md"],
        "articles": [],
    },
    4: {
        "slides": ["biocides_play_farsi.pptx"],
        "d52": [("جلسه 4 باکتری‌شناسی.pdf", (2, 5))],
        "d57": [],
        "sessions": [],
        "articles": [],
    },
    5: {
        "slides": ["Mechanisms of bacterial pathogenesis 2_voice farsi.pptx", "Methods for study of the bacteria_play_farsi.pptx"],
        "d52": [],
        "d57": [("جلسه_5_باکتری_مکانیسم_بیماری_زایی_باکتری_ها.pdf", None)],
        "sessions": ["متن جلسه چهارم.md"],
        "articles": ["intera&extra bacteria lifestyle.pdf"],
    },
    6: {
        "slides": ["Genetics of bacteria_play_farsi.pptx"],
        "d52": [],
        "d57": [],
        "sessions": [],
        "articles": [],
    },
    7: {
        "slides": ["Antibiotics and mechanisms of resistance_play.pptx", "antibiotics_play.pptx"],
        "d52": [("جلسه 4 باکتری‌شناسی.pdf", (5, 8)), ("جلسه 5 باکتری‌شناسی.pdf", None)],
        "d57": [("جلسه 3 و 4 -  آنتی بیوتیک.pdf", None)],
        "sessions": ["متن جلسه پنجم.md"],
        "articles": [],
    },
    8: {
        "slides": ["normal flora.pptx", "L2 - Normal flora.pdf"],
        "d52": [("جلسه 6 باکتری‌شناسی.pdf", None)],
        "d57": [],
        "sessions": ["متن جلسه ششم.md"],
        "articles": ["s13613-021-00976-5.pdf"],
    },
    9: {
        "slides": ["Enterobacteriaceae.pptx", "pracSTOOL.pptx"],
        "d52": [("جلسه ۸ باکتری‌شناسی.pdf", None)],
        "d57": [("جلسه 10 - انتروباکتریاسه.pdf", (1, 24))],
        "sessions": ["متن جلسه هفتم.md"],
        "articles": [],
    },
    10: {
        "slides": ["Enterobacteriaceae.pptx", "pracSTOOL.pptx"],
        "d52": [("جلسه ۸ باکتری‌شناسی.pdf", None), ("جلسه 13 باکتری‌شناسی.pdf", (6, 9))],
        "d57": [("جلسه 10 - انتروباکتریاسه.pdf", (20, 44))],
        "sessions": ["متن جلسه هشتم.md", "متن جلسه چهارم.md"],
        "articles": [],
    },
    11: {
        "slides": ["Staphylococci_ new version.pptx"],
        "d52": [("جلسه 7 باکتری‌شناسی.pdf", (1, 10))],
        "d57": [("جلسه 6 - استافیلوکوک.pdf", None)],
        "sessions": [],
        "articles": [],
    },
    12: {
        "slides": ["Streptococcaceae_voice_farsi.pptx"],
        "d52": [("جلسه 7 باکتری‌شناسی.pdf", (8, 14))],
        "d57": [("جلسه 7 و 8 - استرپتوکوک ها.pdf", None)],
        "sessions": [],
        "articles": [],
    },
    13: {
        "slides": ["Neisseria_play_f.pptx"],
        "d52": [("جلسه 10 باکتری‌شناسی.pdf", None)],
        "d57": [("جلسه_12_کوکسی_های_گرم_مثبتنایسریاسه.pdf", None)],
        "sessions": [],
        "articles": [],
    },
    14: {
        "slides": ["Gram positive bacilli-spore forminf_farsi.pptx", "Gram positive bacilli-nonspore_voice_farsi.pptx"],
        "d52": [("جلسه 2 باکتری‌شناسی.pdf", (1, 6))],
        "d57": [("جلسه 9 - باسیل های گرم مثبت.pdf", None), ("جلسه 15- باسیل های گرم مثبت.pdf", None)],
        "sessions": [],
        "articles": [],
    },
    15: {
        "slides": ["Vibrios.pptx"],
        "d52": [("جلسه 9 باکتری‌شناسی.pdf", None)],
        "d57": [("جلسه_11_ویبریو،_کمپیلوباکتر_ها_و_هلیوباکتر_ها.pdf", None)],
        "sessions": [],
        "articles": [],
    },
    16: {
        "slides": ["Pseudomonaceae.pptx"],
        "d52": [],
        "d57": [],
        "sessions": [],
        "articles": [],
    },
    17: {
        "slides": ["Haemophilus Species1.pptx"],
        "d52": [("جلسه 11 باکتری‌شناسی.pdf", None), ("جلسه 13 باکتری‌شناسی.pdf", (4, 7))],
        "d57": [("جلسه_13_و_14_باسیل_های_گرم_منفی_سخت_رشد.pdf", None)],
        "sessions": [],
        "articles": [],
    },
    18: {
        "slides": [],
        "d52": [("جلسه 12 باکتری‌شناسی.pdf", None)],
        "d57": [("جلسه 16 - مایکوباکتریوم ها.pdf", None)],
        "sessions": [],
        "articles": [],
    },
    19: {
        "slides": ["Chlamydiaceae.pptx"],
        "d52": [("جلسه 13 باکتری‌شناسی.pdf", (8, 10))],
        "d57": [],
        "sessions": [],
        "articles": [],
    },
    20: {"slides": [], "d52": [], "d57": [], "sessions": [], "articles": []},
    21: {
        "slides": [],
        "d52": [("جلسه 13 باکتری‌شناسی.pdf", (1, 5))],
        "d57": [],
        "sessions": [],
        "articles": [],
    },
    22: {"slides": [], "d52": [], "d57": [], "sessions": [], "articles": []},
    23: {"slides": [], "d52": [], "d57": [], "sessions": [], "articles": []},
}


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    QUIZ_DIR.mkdir(parents=True, exist_ok=True)
    CH_DIR.mkdir(parents=True, exist_ok=True)

    slides_notes = parse_all_slides_notes()
    voice_segs = get_voice_segments()

    # Cache extracted slides/PDFs so shared files are parsed once
    cache: dict[str, str] = {}

    def get_slide_file(fname: str) -> str:
        if fname not in cache:
            p = SLIDES_DIR / fname
            if fname.endswith(".pptx"):
                cache[fname] = extract_pptx_xml(p)
            else:
                cache[fname] = extract_pdf(p)
        return cache[fname]

    manifest = {}
    for ch in range(1, 24):
        spec = CHAPTER_SOURCE_MAP[ch]
        chunks = [f"# EXTRACTED SOURCE BUNDLE — CHAPTER {ch:02d}\n"]
        sources_list = []

        for sf in spec["slides"]:
            txt = get_slide_file(sf)
            chunks.append(f"\n{'='*70}\n## SLIDE SOURCE: {sf}\n{'='*70}\n{txt}")
            sources_list.append(f"اسلاید/{sf}")
            if sf in slides_notes and slides_notes[sf]:
                chunks.append(f"\n{'='*70}\n## SLIDE NOTES (all_slides_notes.txt): {sf}\n{'='*70}\n{slides_notes[sf]}")
                sources_list.append(f"all_slides_notes.txt ({sf})")

        for pdf_name, pr in spec["d52"]:
            key = f"d52:{pdf_name}:{pr}"
            if key not in cache:
                cache[key] = extract_pdf(D52_DIR / pdf_name, pr)
            chunks.append(f"\n{'='*70}\n## دوره 52: {pdf_name} (pages={pr or 'ALL'})\n{'='*70}\n{cache[key]}")
            sources_list.append(f"دوره 52/{pdf_name}")

        for pdf_name, pr in spec["d57"]:
            key = f"d57:{pdf_name}:{pr}"
            if key not in cache:
                cache[key] = extract_pdf(D57_DIR / pdf_name, pr)
            chunks.append(f"\n{'='*70}\n## دوره 57: {pdf_name} (pages={pr or 'ALL'})\n{'='*70}\n{cache[key]}")
            sources_list.append(f"دوره 57/{pdf_name}")

        for sess in spec["sessions"]:
            txt = (THEORY_ROOT / sess).read_text(encoding="utf-8", errors="replace")
            chunks.append(f"\n{'='*70}\n## TRANSCRIPT: {sess}\n{'='*70}\n{txt}")
            sources_list.append(sess)

        for art in spec["articles"]:
            key = f"art:{art}"
            if key not in cache:
                cache[key] = extract_pdf(ARTICLES_DIR / art)
            chunks.append(f"\n{'='*70}\n## RESEARCH ARTICLE: {art}\n{'='*70}\n{cache[key]}")
            sources_list.append(f"مقاله/{art}")

        for label, vtxt in voice_segs.get(ch, []):
            chunks.append(f"\n{'='*70}\n## {label}\n{'='*70}\n{vtxt}")
            sources_list.append(label)

        bundle = "\n".join(chunks)
        out_fp = OUT_DIR / f"ch{ch:02d}_sources.txt"
        out_fp.write_text(bundle, encoding="utf-8")
        manifest[ch] = {"sources": sources_list, "chars": len(bundle)}
        print(f"Ch{ch:02d}: {len(sources_list):2d} sources | {len(bundle):7d} chars -> {out_fp.name}")

    # Export existing module baseline text + quizzes (for all 24 chapters!)
    total_q = 0
    for ch in range(1, 25):
        mod_p = PROJECT_ROOT / "js" / "modules" / f"mod{ch:02d}.js"
        raw = mod_p.read_text(encoding="utf-8")
        data = json.loads(raw[raw.find("{") : raw.rfind("}") + 1])

        # Save baseline text (sections stripped of HTML tags for reference, plus original HTML)
        base_lines = [f"# BASELINE MODULE {ch:02d}: {data['titleFa']} | {data['titleEn']}\n"]
        for s in data.get("sections", []):
            base_lines.append(f"\n## {s['titleFa']} ({s.get('titleEn','')})\n")
            base_lines.append(s.get("html", ""))
        (OUT_DIR / f"ch{ch:02d}_baseline.txt").write_text("\n".join(base_lines), encoding="utf-8")

        # Save existing quizzes for full answer-key rewrite
        qs = data.get("quiz", [])
        total_q += len(qs)
        (QUIZ_DIR / f"ch{ch:02d}_quiz.json").write_text(
            json.dumps(qs, ensure_ascii=False, indent=2), encoding="utf-8"
        )

    (OUT_DIR / "_manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\n[OK] Extracted ALL 23 chapter source bundles + 24 baselines + {total_q} quizzes!")


if __name__ == "__main__":
    main()
