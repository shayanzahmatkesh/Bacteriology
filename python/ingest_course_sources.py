from __future__ import annotations

import json
import re
import shutil
import tempfile
import zipfile
from pathlib import Path
from typing import Any

import pymupdf
from pptx import Presentation

ROOT = Path(__file__).resolve().parent.parent
SOURCE = Path(r"C:\Users\Shayan\Videos\باکتری\باکتری تئوری")
QUESTIONS = Path(r"C:\Users\Shayan\Videos\باکتری\نمونه سوال")
OUT = ROOT / "python" / "course_sources_by_chapter.json"
REPORT = ROOT / "python" / "course_source_manifest.json"

DECK_MAP = {
    "history": 1, "classification": 1, "eukaryotic": 2, "growth": 3,
    "pathogenesis": 5, "methods for study": 5, "normal flora": 8,
    "antibiotic": 7, "biocides": 4, "enterobacteriaceae": 10,
    "staphylococci": 11, "streptococcaceae": 12, "neisseria": 13,
    "gram positive bacilli-nonspore": 14, "gram positive bacilli-spore": 14,
    "haemophilus": 17, "pseudomonaceae": 16, "vibrios": 15,
    "chlamydiaceae": 19, "genetics": 6,
}
PDF_MAP = {
    "جلسه 1 باکتری": 1, "جلسه 2 باکتری": 2, "جلسه 3 باکتری": 3,
    "جلسه 4 باکتری": 4, "جلسه 5 باکتری": 5, "جلسه 6 باکتری": 8,
    "جلسه 7 باکتری": 9, "جلسه ۸ باکتری": 10, "جلسه 9 باکتری": 11,
    "جلسه 10 باکتری": 12, "جلسه 11 باکتری": 13, "جلسه 12 باکتری": 14,
    "جلسه 13 باکتری": 15, "جلسه یک و دو": 1, "جلسه 3 و 4": 7,
    "جلسه_5_باکتری": 5, "جلسه 6 - استافیلوکوک": 11,
    "جلسه 7 و 8": 12, "جلسه 9 - باسیل": 14,
    "جلسه 10 - انتروباکتریاسه": 10, "جلسه_11_ویبریو": 15,
    "جلسه_12_کوکسی": 13, "جلسه_13_و_14": 17,
    "جلسه 15- باسیل": 14, "جلسه 16 - مایکوباکتریوم": 18,
}
KEYWORDS = {
    1: "microbe history taxonomy classification nomenclature identification تکامل taxonomy تاریخچه میکروب تاکسونومی",
    2: "prokaryotic bacterial structure gram staining cell wall peptidoglycan flagella pili endospore مورفولوژی رنگ آمیزی دیواره",
    3: "growth oxygen biofilm fermentation growth curve رشد اکسیژن بیوفیلم",
    4: "sterilization disinfection antisepsis biocide autoclave استریل ضدعفونی گندزدا",
    5: "pathogenesis virulence toxin immunity diagnosis microscopy تشخیص پاتوژنز سم ایمنی",
    6: "genetics DNA RNA plasmid transduction conjugation transformation ژنتیک",
    7: "antibiotic resistance beta lactam aminoglycoside tetracycline آنتی بیوتیک مقاومت",
    8: "normal flora microbiome microbiota probiotic gut فلور میکروبیوم",
    9: "escherichia coli E coli UPEC ETEC EHEC اشرشیا کلای",
    10: "enterobacteriaceae salmonella shigella klebsiella proteus انتروباکتریاسه سالمونلا شیگلا",
    11: "staphylococcus staphylococci استافیلوکوک",
    12: "streptococcus enterococcus استرپتوکوک انتروکوک",
    13: "neisseria moraxella نایسریا موراکسلا",
    14: "bacillus clostridium listeria corynebacterium gram positive bacilli باسیل گرم مثبت",
    15: "vibrio campylobacter helicobacter ویبریو کمپیلوباکتر هلیکوباکتر",
    16: "pseudomonas acinetobacter non fermenter سودوموناس",
    17: "haemophilus bordetella brucella francisella legionella بوردتلا هموفیلوس",
    18: "mycobacterium tuberculosis leprae مایکوباکتریوم سل",
    19: "chlamydia chlamydiaceae کلامیدیا",
    20: "treponema borrelia leptospira spirochetes اسپیروکت سیفلیس",
    21: "mycoplasma ureaplasma مایکوپلاسما",
    22: "rickettsia coxiella ehrlichia anaplasma bartonella ریکتزیا",
    23: "anaerobes bacteroides actinomyces anaerobic بی هوازی",
    24: "comprehensive questions exam آزمون ترکیبی",
}

def fa_num(n: int) -> str:
    return str(n).translate(str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹"))

def normalized(s: str) -> str:
    return re.sub(r"\s+", " ", s or "").strip()

def chapter_for(text: str, fallback: int = 1) -> int:
    low = text.lower()
    scores = {}
    for ch, terms in KEYWORDS.items():
        words = terms.lower().split()
        scores[ch] = sum(1 for w in words if len(w) > 3 and w in low)
    best = max(scores, key=scores.get)
    return best if scores[best] else fallback

def add(buckets: dict[str, list[dict[str, Any]]], ch: int, name: str, kind: str, text: str, unit: str = "") -> None:
    text = "\n".join(line.rstrip() for line in (text or "").splitlines()).strip()
    if len(text) < 30:
        return
    buckets[str(ch)].append({"source": name, "kind": kind, "unit": unit, "text": text})

def pptx_deck(path: Path, buckets: dict[str, list[dict[str, Any]]], manifest: list[dict[str, Any]]) -> None:
    deck_path = path
    temp = None
    try:
        prs = Presentation(str(deck_path))
    except Exception:
        # Recover slide XML and media except corrupt embedded audio, without editing the original.
        temp = Path(tempfile.mkstemp(suffix=".pptx")[1])
        try:
            with zipfile.ZipFile(path) as src, zipfile.ZipFile(temp, "w", zipfile.ZIP_DEFLATED) as dst:
                for info in src.infolist():
                    if info.filename.startswith("ppt/media/") and info.filename.lower().endswith((".m4a", ".mp3", ".wav")):
                        continue
                    try:
                        dst.writestr(info, src.read(info.filename))
                    except (zipfile.BadZipFile, RuntimeError):
                        if not info.filename.startswith("ppt/media/"):
                            raise
            prs = Presentation(str(temp))
        except Exception as exc:
            manifest.append({"file": str(path), "status": "unreadable", "error": f"{type(exc).__name__}: {exc}"})
            if temp:
                try:
                    temp.unlink(missing_ok=True)
                except PermissionError:
                    pass
            return
    chapter = next((v for k, v in DECK_MAP.items() if k in path.name.lower()), None)
    total_images = 0
    for i, slide in enumerate(prs.slides, 1):
        parts = []
        images = 0
        for shape in slide.shapes:
            if getattr(shape, "has_text_frame", False):
                parts.append(shape.text)
            if getattr(shape, "has_table", False):
                parts.extend(cell.text for row in shape.table.rows for cell in row.cells)
            if shape.shape_type == 13:
                images += 1
        notes = []
        try:
            notes = [x.text for x in slide.notes_slide.shapes if getattr(x, "has_text_frame", False)]
        except Exception:
            pass
        text = normalized(" ".join(parts + notes))
        target = chapter or chapter_for(text)
        add(buckets, target, str(path.relative_to(SOURCE)), "slide+notes", text, f"slide {i}")
        total_images += images
    manifest.append({"file": str(path), "status": "read", "slides": len(prs.slides), "embeddedImages": total_images, "chapter": chapter})
    if temp:
        try:
            temp.unlink(missing_ok=True)
        except PermissionError:
            pass

def main() -> None:
    buckets: dict[str, list[dict[str, Any]]] = {str(i): [] for i in range(1, 25)}
    manifest: list[dict[str, Any]] = []
    totals = {"pdfPages": 0, "mdFiles": 0, "notesSlides": 0, "voiceChars": 0, "slideNotesChars": 0}

    for p in sorted(SOURCE.rglob("*.md")):
        text = p.read_text(encoding="utf-8", errors="replace")
        ch = chapter_for(p.stem + " " + text[:350])
        add(buckets, ch, str(p.relative_to(SOURCE)), "lecture-transcript", text)
        totals["mdFiles"] += 1
        manifest.append({"file": str(p), "status": "read", "chars": len(text), "chapter": ch})

    # Actual PPTX slide text and per-slide speaker notes.
    for p in sorted((SOURCE / "اسلاید").glob("*.pptx")):
        pptx_deck(p, buckets, manifest)
    for p in sorted((SOURCE / "اسلاید").glob("*.pdf")):
        doc = pymupdf.open(p)
        for i, page in enumerate(doc, 1):
            text = page.get_text()
            ch = chapter_for(p.stem + " " + text[:1800])
            add(buckets, ch, str(p.relative_to(SOURCE)), "slide-pdf", text, f"page {i}")
            totals["pdfPages"] += 1
        manifest.append({"file": str(p), "status": "read", "pages": len(doc)})
        doc.close()

    # Full extracted slide notes file is segmented by exact deck headers.
    notes_path = SOURCE / "all_slides_notes.txt"
    if notes_path.exists():
        raw = notes_path.read_text(encoding="utf-8", errors="replace")
        chunks = re.split(r"(?=^فایل:\s*)", raw, flags=re.M)
        for chunk in chunks:
            if not chunk.strip():
                continue
            header = chunk.splitlines()[0].replace("فایل:", "").strip()
            ch = next((v for k, v in DECK_MAP.items() if k in header.lower()), chapter_for(header))
            add(buckets, ch, "all_slides_notes.txt — " + header, "extracted-slide-notes", chunk)
            totals["slideNotesChars"] += len(chunk)
        manifest.append({"file": str(notes_path), "status": "read", "chars": len(raw), "segments": len(chunks)})

    voice_path = SOURCE / "ویس اسلاید.txt"
    if voice_path.exists():
        raw = voice_path.read_text(encoding="utf-8", errors="replace")
        headers = list(re.finditer(r"(?m)^#{1,4}\s+(.+)$", raw))
        for i, match in enumerate(headers):
            end = headers[i + 1].start() if i + 1 < len(headers) else len(raw)
            part = raw[match.start():end]
            ch = chapter_for(match.group(1) + " " + part[:1800])
            add(buckets, ch, "ویس اسلاید.txt", "lecture-audio-transcript", part, match.group(1).strip())
        if not headers:
            for start in range(0, len(raw), 9000):
                part = raw[start:start + 9000]
                add(buckets, 7, "ویس اسلاید.txt", "lecture-audio-transcript", part, f"chars {start}-{start+len(part)}")
        totals["voiceChars"] = len(raw)
        manifest.append({"file": str(voice_path), "status": "read", "chars": len(raw), "segments": len(headers)})

    # Course-note PDFs from both cohorts, plus all supplied scientific articles.
    for p in sorted([*SOURCE.joinpath("جزوه").rglob("*.pdf"), *SOURCE.joinpath("مقاله").rglob("*.pdf")]):
        try:
            doc = pymupdf.open(p)
        except Exception as exc:
            manifest.append({"file": str(p), "status": "unreadable", "error": str(exc)})
            continue
        fallback = next((v for k, v in PDF_MAP.items() if k in p.name), 5 if "lifestyle" in p.name.lower() else 8 if "00976" in p.name else 2)
        for i, page in enumerate(doc, 1):
            text = page.get_text()
            ch = chapter_for(p.stem + " " + text[:1200], fallback)
            add(buckets, ch, str(p.relative_to(SOURCE)), "course-notes-pdf" if "جزوه" in str(p) else "scientific-article", text, f"page {i}")
            totals["pdfPages"] += 1
        manifest.append({"file": str(p), "status": "read", "pages": len(doc), "mappedChapter": fallback})
        doc.close()

    # Question bank PDF: preserve every page as chapter material and report count.
    for p in sorted(QUESTIONS.rglob("*.pdf")) if QUESTIONS.exists() else []:
        doc = pymupdf.open(p)
        for i, page in enumerate(doc, 1):
            text = page.get_text()
            ch = chapter_for(text[:2600], 24)
            add(buckets, ch, str(p), "basic-science-question-bank", text, f"page {i}")
            totals["pdfPages"] += 1
        manifest.append({"file": str(p), "status": "read", "pages": len(doc), "kind": "question-bank"})
        doc.close()

    for ch, items in buckets.items():
        # exact dedup only; keep distinct units and source attribution.
        seen = set(); unique = []
        for item in items:
            key = re.sub(r"\W+", "", item["text"].lower())
            if not key or key in seen:
                continue
            seen.add(key); unique.append(item)
        buckets[ch] = unique
    OUT.write_text(json.dumps(buckets, ensure_ascii=False), encoding="utf-8")
    REPORT.write_text(json.dumps({"totals": totals, "files": manifest,
                                  "chapterUnits": {k: len(v) for k, v in buckets.items()},
                                  "chapterChars": {k: sum(len(x["text"]) for x in v) for k, v in buckets.items()}},
                                 ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Manifest files={len(manifest)} read={sum(x['status']=='read' for x in manifest)} unreadable={sum(x['status']!='read' for x in manifest)}")
    print(f"Slides={sum(x.get('slides',0) for x in manifest)}; PDF pages={totals['pdfPages']}; MD={totals['mdFiles']}; voice chars={totals['voiceChars']}; notes chars={totals['slideNotesChars']}")
    print("Chapter content units: " + ", ".join(f"{k}:{len(v)}" for k, v in buckets.items()))
    print(f"Wrote {OUT} and {REPORT}")

if __name__ == "__main__":
    main()
