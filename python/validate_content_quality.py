#!/usr/bin/env python3
"""
Medical Bacteriology Portal - content-quality regression checks.

Catches the bug classes that used to slip through visual review:
  * LaTeX commands corrupted by unescaped JSON (TAB + "ext" instead of "\\text",
    backspace + "eta" instead of "\\beta", form feed + "rac" instead of "\\frac").
  * Unbalanced "$" math delimiters in quizzes or modules.
  * Figure captions copied from another chapter (the old basename-keyed
    rehome bug) or English text placed in the Persian slot.
  * Figures without an English caption.
  * A rationale that quotes a different option than correctIndex.
  * Missing figure files referenced by the modules.

Run:  python python/validate_content_quality.py
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
MOD_DIR = PROJECT_ROOT / "js" / "modules"
QUIZ_DIR = PROJECT_ROOT / "content" / "quizzes"
FIG_ROOT = PROJECT_ROOT / "figures"

FA_RANGE = re.compile(r"[\u0600-\u06FF]")
CTRL_IN_MATH = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f]")
TAB_LETTER = re.compile(r"\t(?=[A-Za-z])")
MATH_RE = re.compile(r"\$\$[\s\S]+?\$\$|\\\[[\s\S]+?\\\]|\\\([\s\S]+?\\\)|\$[^$\n]{1,220}?\$")

errors: list[str] = []
warnings: list[str] = []


def err(msg: str) -> None:
    errors.append(msg)


def warn(msg: str) -> None:
    warnings.append(msg)


def load_modules() -> list[dict]:
    mods = []
    for p in sorted(MOD_DIR.glob("mod*.js")):
        raw = p.read_text(encoding="utf-8")
        m = re.search(r"push\((\{[\s\S]*\})\);?\s*$", raw.strip())
        if not m:
            err(f"{p.name}: cannot extract module object")
            continue
        try:
            mods.append(json.loads(m.group(1)))
        except json.JSONDecodeError as exc:
            err(f"{p.name}: module object is not valid JSON: {exc}")
    return mods


def check_math_string(text: str, where: str) -> None:
    if not text:
        return
    for m in CTRL_IN_MATH.finditer(text):
        err(f"{where}: control character {m.group()!r} in text (corrupted LaTeX escape)")
    for m in TAB_LETTER.finditer(text):
        err(f"{where}: TAB before a letter (corrupted '\\t' LaTeX command)")
    if text.count("$") % 2:
        err(f"{where}: unbalanced '$' delimiters ({text.count('$')})")
    for seg in MATH_RE.findall(text):
        if seg.count("{") != seg.count("}"):
            err(f"{where}: unbalanced braces in math segment {seg[:60]!r}")


def check_quizzes() -> None:
    for p in sorted(QUIZ_DIR.glob("*.json")):
        try:
            quiz = json.loads(p.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            err(f"{p.name}: invalid JSON: {exc}")
            continue
        for qi, q in enumerate(quiz):
            qid = q.get("id") or f"#{qi}"
            for field in ("stemFa", "stemEn", "rationaleFa", "rationaleEn"):
                check_math_string(q.get(field) or "", f"{p.name} {qid} {field}")
            for oi, opt in enumerate(q.get("options") or []):
                for field in ("fa", "en"):
                    check_math_string(opt.get(field) or "", f"{p.name} {qid} option{oi} {field}")
            opts = q.get("options") or []
            ci = q.get("correctIndex")
            if isinstance(ci, int) and 0 <= ci < len(opts):
                quoted = re.search(r"گزینه صحیح:\s*[^—\n]+?[—-]\s*«([^»]*)»", q.get("rationaleFa") or "")
                correct = (opts[ci].get("fa") or "").strip()
                if quoted and correct and quoted.group(1).strip() != correct:
                    err(f"{p.name} {qid}: rationale quotes {quoted.group(1)!r} but correctIndex option is {correct!r}")


def check_modules(mods: list[dict]) -> None:
    seen_srcs: dict[str, int] = {}
    for m in mods:
        num = m.get("number")
        for field in ("titleFa", "titleEn", "shortDescFa", "shortDescEn", "summaryTitleFa", "summaryTitleEn"):
            check_math_string(m.get(field) or "", f"mod{num} {field}")
        for s in m.get("sections") or []:
            sid = s.get("id")
            check_math_string(s.get("titleFa") or "", f"mod{num}/{sid} titleFa")
            check_math_string(s.get("titleEn") or "", f"mod{num}/{sid} titleEn")
            html = s.get("html") or ""
            check_math_string(html, f"mod{num}/{sid} html")
            figs = s.get("figures") or []
            for fig in figs:
                src = (fig.get("src") or "").replace("\\", "/")
                tag_fa = (fig.get("tagFa") or "").strip()
                cap_en = (fig.get("captionEn") or "").strip()
                if not src:
                    err(f"mod{num}/{sid}: figure without src")
                    continue
                if src in seen_srcs:
                    err(f"mod{num}/{sid}: figure {src} already used in mod{seen_srcs[src]}")
                seen_srcs[src] = num
                if not FA_RANGE.search(tag_fa):
                    err(f"mod{num}/{sid}: Persian caption slot has no Persian text: {tag_fa[:60]!r}")
                if not cap_en:
                    err(f"mod{num}/{sid}: figure {src} has no English caption")
                if not (PROJECT_ROOT / src).exists():
                    err(f"mod{num}/{sid}: figure file missing on disk: {src}")
                mm = re.search(r"/ch(\d+)", src)
                if mm and int(mm.group(1)) != num:
                    err(f"mod{num}/{sid}: figure {src} belongs to chapter {mm.group(1)}")
        for ci, card in enumerate(m.get("summary") or []):
            for pi, pt in enumerate(card.get("points") or []):
                check_math_string(pt.get("fa") or "", f"mod{num} summary{ci}.{pi} fa")
                check_math_string(pt.get("en") or "", f"mod{num} summary{ci}.{pi} en")
        for q in m.get("quiz") or []:
            qid = q.get("id")
            for field in ("stemFa", "stemEn", "rationaleFa", "rationaleEn"):
                check_math_string(q.get(field) or "", f"mod{num} {qid} {field}")


def main() -> int:
    mods = load_modules()
    check_quizzes()
    check_modules(mods)
    print(f"Modules: {len(mods)} | errors: {len(errors)} | warnings: {len(warnings)}")
    for w in warnings:
        print(f"  [warn] {w}")
    for e in errors:
        print(f"  [ERROR] {e}")
    if errors:
        print("CONTENT QUALITY CHECKS FAILED")
        return 1
    print("CONTENT QUALITY CHECKS PASSED (0 errors)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
