from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import Any

from pptx import Presentation

PROJECT_ROOT = Path(__file__).resolve().parent.parent
SOURCE_ROOT = Path(r"C:\Users\Shayan\Videos\باکتری\باکتری تئوری")
OUTPUT = PROJECT_ROOT / "python" / "course_source_audit.json"
NOTES = SOURCE_ROOT / "all_slides_notes.txt"
VOICE = SOURCE_ROOT / "ویس اسلاید.txt"

SESSION_MAP = {
    1: [1, 2], 2: [2], 3: [3], 4: [4, 5], 5: [5], 6: [6],
    7: [7], 8: [8], 9: [9], 10: [10], 11: [11], 12: [12, 13],
    13: [14], 14: [15], 15: [16], 16: [18], 17: [19], 18: [20],
    19: [21], 20: [22], 21: [23], 22: [24], 23: [25],
}

def clean(text: str) -> str:
    text = re.sub(r"\s+", " ", text or "").strip()
    return text

def slide_text(slide: Any) -> str:
    parts = []
    for shape in slide.shapes:
        if getattr(shape, "has_text_frame", False):
            parts.append(shape.text)
        if getattr(shape, "has_table", False):
            parts.extend(cell.text for row in shape.table.rows for cell in row.cells)
    try:
        parts.extend(shape.text for shape in slide.notes_slide.shapes if getattr(shape, "has_text_frame", False))
    except Exception:
        pass
    return clean(" ".join(parts))

def main() -> None:
    if not SOURCE_ROOT.is_dir():
        raise SystemExit(f"Missing source folder: {SOURCE_ROOT}")
    slides: list[dict[str, Any]] = []
    failed: list[str] = []
    for path in sorted((SOURCE_ROOT / "اسلاید").glob("*.pptx")):
        try:
            deck = Presentation(str(path))
        except Exception as exc:
            failed.append(f"{path.name}: {type(exc).__name__}: {exc}")
            continue
        for number, slide in enumerate(deck.slides, 1):
            text = slide_text(slide)
            images = sum(1 for shape in slide.shapes if shape.shape_type == 13)
            slides.append({"file": path.name, "slide": number, "text": text, "images": images})

    notes_text = NOTES.read_text(encoding="utf-8", errors="replace") if NOTES.exists() else ""
    voice_text = VOICE.read_text(encoding="utf-8", errors="replace") if VOICE.exists() else ""
    md_text = "\n".join(p.read_text(encoding="utf-8", errors="replace") for p in SOURCE_ROOT.glob("متن جلسه*.md"))
    modules: dict[str, Any] = {}
    for chapter, session_nums in SESSION_MAP.items():
        path = PROJECT_ROOT / "js" / "modules" / f"mod{chapter:02d}.js"
        match = re.search(r"window\.GI_MODULES\.push\((.*)\);\s*$", path.read_text(encoding="utf-8"), re.S)
        modules[str(chapter)] = json.loads(match.group(1)) if match else {}

    def normalized(s: str) -> str:
        return re.sub(r"[^a-z0-9\u0600-\u06ff]+", "", s.lower())

    report: dict[str, Any] = {"slides": len(slides), "decks": len({x['file'] for x in slides}), "failedDecks": failed, "chapters": {}}
    for chapter, session_nums in SESSION_MAP.items():
        module = modules[str(chapter)]
        session_parts = []
        for session_num in session_nums:
            options = list(SOURCE_ROOT.glob(f"متن جلسه {session_num}*.md"))
            options += list(SOURCE_ROOT.glob(f"متن جلسه {session_num}*.txt"))
            session_parts.extend(p.read_text(encoding="utf-8", errors="replace") for p in options)
        source_session = " ".join(session_parts)
        chapter_slides = slides[max(0, (chapter - 1) * 12): chapter * 12]
        section_blob = normalized(" ".join(s.get("titleFa", "") + " " + s.get("html", "") for s in module.get("sections", [])))
        source_blob = normalized(" ".join([source_session, notes_text, voice_text, *[x["text"] for x in chapter_slides]]))
        words = set(re.findall(r"[\u0600-\u06ff]{5,}|[a-z]{6,}", source_blob))
        represented = sum(1 for word in words if word in section_blob)
        report["chapters"][str(chapter)] = {
            "matchedSlides": len(chapter_slides), "slideImages": sum(x["images"] for x in chapter_slides),
            "uniqueSourceTerms": len(words), "termsFoundInModule": represented,
            "coverageEstimate": round(represented / max(1, len(words)), 3),
            "sessionFiles": [f"متن جلسه {n}.md" for n in session_nums],
        }
    OUTPUT.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Audited {len(slides)} slides across {report['decks']} readable decks; failed decks={len(failed)}")
    print(f"Report: {OUTPUT}")
    if failed:
        print("FAILED DECKS:")
        print("\n".join(failed))

if __name__ == "__main__":
    main()
