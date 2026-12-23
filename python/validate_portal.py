#!/usr/bin/env python3
"""
Medical Bacteriology Portal — Comprehensive Project Validator
=============================================================
Verifies:
  1. All 24 module JS files parse cleanly & have valid local figure paths
  2. All 24 chapter mindmaps have PNG, PDF (A4 landscape), and DOCX (A4 landscape)
     exports present and non-empty (72 files total)
  3. DOCX page dimensions are exact A4 Landscape (29.7cm x 21.0cm)
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

from docx import Document

PROJECT_ROOT = Path(__file__).resolve().parent.parent
MOD_DIR = PROJECT_ROOT / "js" / "modules"
EXPORT_ROOT = PROJECT_ROOT / "exports" / "mindmaps"


def main() -> int:
    errors: list[str] = []

    # 1. Modules & Figures
    total_sec, total_q, total_figs = 0, 0, 0
    for idx in range(1, 25):
        p = MOD_DIR / f"mod{idx:02d}.js"
        if not p.exists():
            errors.append(f"Missing module file: {p.name}")
            continue
        txt = p.read_text(encoding="utf-8")
        data = json.loads(txt[txt.find("{") : txt.rfind("}") + 1])
        secs = data.get("sections", [])
        qs = data.get("quiz", [])
        total_sec += len(secs)
        total_q += len(qs)
        for s in secs:
            for f in s.get("figures", []):
                total_figs += 1
                src = f.get("src", "")
                if src and not src.startswith(("http://", "https://", "data:")):
                    fp = PROJECT_ROOT / src.replace("/", "\\")
                    if not fp.exists():
                        errors.append(f"Broken local figure in {p.name} ({s.get('id')}): {src}")

    # 2. Mindmap Exports (24 x 3 = 72 files) + A4 Landscape DOCX check
    export_count = 0
    for idx in range(1, 25):
        key = f"mod{idx:02d}"
        for ext in ("png", "pdf", "docx"):
            ep = EXPORT_ROOT / key / f"{key}_mindmap.{ext}"
            if not ep.exists() or ep.stat().st_size < 1000:
                errors.append(f"Missing or tiny export: {ep}")
            else:
                export_count += 1
                if ext == "docx":
                    d = Document(str(ep))
                    sec = d.sections[0]
                    w_cm = round(sec.page_width.cm, 1)
                    h_cm = round(sec.page_height.cm, 1)
                    if not (29.5 <= w_cm <= 29.9 and 20.8 <= h_cm <= 21.2):
                        errors.append(f"DOCX {ep.name} not A4 landscape: {w_cm}x{h_cm}cm")

    print(f"Modules: 24 | Sections: {total_sec} | MCQs: {total_q} | Figures: {total_figs}")
    print(f"Mindmap Exports: {export_count}/72")
    if errors:
        print(f"VALIDATION FAILED ({len(errors)} errors):")
        for e in errors[:20]:
            print("  -", e)
        return 1
    print("ALL CHECKS PASSED (0 errors).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
