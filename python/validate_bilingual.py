#!/usr/bin/env python3
"""
Medical Bacteriology Portal - Bilingual Integrity Validator
===========================================================
Verifies that the Persian/English dual-language content is complete and clean:

  1. Every canonical chapter has a translation file listing each '## ' section
     (except those handled as summaries elsewhere).
  2. No English field contains Persian/Arabic letters (U+0600-U+06FF).
  3. No English field contains a Markdown '# ' / '## ' heading line.
  4. Every '$' formula fragment inside English text is balanced.
  5. Quiz English fields (stemEn, options[].en, rationaleEn) are non-empty,
     pure English and present for all questions.
  6. Built module HTML contains no lang-en element with Persian text and no
     purely-English lang-fa element.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
CH_DIR = PROJECT_ROOT / "content" / "chapters"
TRANS_DIR = CH_DIR / "translations"
QUIZ_DIR = PROJECT_ROOT / "content" / "quizzes"
MOD_DIR = PROJECT_ROOT / "js" / "modules"

FA = re.compile(r"[\u0600-\u06FF]")
H2 = re.compile(r"(?m)^#{1,2} ")


def main() -> int:
    errors: list[str] = []

    # 1-4. Chapter translation files
    trans_count = 0
    for idx in range(1, 25):
        ch_path = CH_DIR / f"ch{idx:02d}.md"
        tr_path = TRANS_DIR / f"ch{idx:02d}_en.json"
        if not ch_path.exists():
            errors.append(f"Missing chapter: {ch_path.name}")
            continue
        if not tr_path.exists():
            errors.append(f"Missing translation: {tr_path.name}")
            continue
        trans_count += 1
        data = json.loads(tr_path.read_text(encoding="utf-8"))
        entries = {e["titleFa"]: e["en"] for e in data.get("sections", [])}
        headings = re.findall(r"(?m)^## ([^\n]*[\u0600-\u06FF][^\n]*)$", ch_path.read_text(encoding="utf-8"))
        for h in headings:
            if h not in entries:
                errors.append(f"ch{idx:02d}: no English entry for section: {h[:60]}")
        for title, en in entries.items():
            if not en.strip():
                errors.append(f"ch{idx:02d}: empty English for: {title[:60]}")
            if FA.search(en):
                errors.append(f"ch{idx:02d}: Persian letters in English section: {title[:60]}")
            if H2.search(en):
                errors.append(f"ch{idx:02d}: '# ' or '## ' heading inside English section: {title[:60]}")
            if en.count("$") % 2:
                errors.append(f"ch{idx:02d}: unbalanced '$' in English section: {title[:60]}")

    # 5. Quiz English fields
    quiz_count = 0
    for idx in range(1, 25):
        qp = QUIZ_DIR / f"ch{idx:02d}_quiz.json"
        if not qp.exists():
            errors.append(f"Missing quiz: {qp.name}")
            continue
        for q in json.loads(qp.read_text(encoding="utf-8")):
            quiz_count += 1
            fields = [("stemEn", q.get("stemEn", "")), ("rationaleEn", q.get("rationaleEn", ""))]
            fields += [(f"options[{i}].en", o.get("en", "")) for i, o in enumerate(q.get("options", []))]
            for name, val in fields:
                if not (val or "").strip():
                    errors.append(f"{q['id']}: empty {name}")
                elif FA.search(val):
                    errors.append(f"{q['id']}: Persian letters in {name}")

    # 6. Built modules
    mod_en = mod_fa = 0
    for idx in range(1, 25):
        mp = MOD_DIR / f"mod{idx:02d}.js"
        if not mp.exists():
            errors.append(f"Missing module: {mp.name}")
            continue
        txt = mp.read_text(encoding="utf-8")
        data = json.loads(txt[txt.find("{") : txt.rfind("}") + 1])
        for card in data.get("summary", []) or []:
            for pt in card.get("points", []):
                if FA.search(pt.get("en", "")):
                    errors.append(f"mod{idx:02d}: Persian letters in summary English point")
        for sec in data.get("sections", []):
            h = sec.get("html", "")
            for m in re.finditer(r'<(span|li|p|h4|h5|ul|ol|div)[^>]*class="[^"]*lang-en[^"]*"[^>]*>(.*?)</\1>', h, re.S):
                mod_en += 1
                if FA.search(m.group(2)):
                    errors.append(f"mod{idx:02d}/{sec.get('id')}: lang-en element contains Persian")
            for m in re.finditer(r'<(span|li|p|h4|h5)[^>]*class="[^"]*lang-fa[^"]*"[^>]*>(.*?)</\1>', h, re.S):
                mod_fa += 1
                plain = re.sub(r"<[^>]+>", " ", m.group(2))
                # Latin species/term lists are legitimately inside Persian blocks;
                # only flag real English prose (it contains English function words).
                if (
                    not FA.search(plain)
                    and len(plain) > 160
                    and re.search(r"\b(the|and|of|is|are|with|that|which|from|this|for)\b", plain, re.I)
                ):
                    errors.append(f"mod{idx:02d}/{sec.get('id')}: lang-fa element is pure English prose")

    print(f"Translations: {trans_count}/24 | Quiz questions: {quiz_count} | Module EN blocks: {mod_en} | FA blocks: {mod_fa}")
    if errors:
        print(f"BILINGUAL VALIDATION FAILED ({len(errors)} errors):")
        for e in errors[:25]:
            print("  -", e)
        return 1
    print("BILINGUAL CHECKS PASSED (0 errors).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
