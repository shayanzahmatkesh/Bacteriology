#!/usr/bin/env python3
"""Regenerate content/ from the live modules in js/modules/.

The live site source of truth is js/modules/mod*.js. The content/ tree is a
generated export ONLY: never edit it by hand and never build the site from it.
Regenerating from the live modules guarantees pruned content (e.g. removed
chapters/organisms) cannot be resurrected by a rebuild.

Usage: python3 scripts/regenerate_content.py
"""
import glob
import json
import os
import re
import sys

SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PREFIX = "window.BACT_MODULES = window.BACT_MODULES || [];\nwindow.BACT_MODULES.push("
SUFFIX = ");\n"


def load_modules():
    modules = []
    for path in sorted(glob.glob(os.path.join(SITE, "js", "modules", "mod*.js"))):
        text = open(path, encoding="utf-8").read()
        if not (text.startswith(PREFIX) and text.endswith(SUFFIX)):
            sys.exit(f"unexpected module format: {path}")
        modules.append(json.loads(text[len(PREFIX):-len(SUFFIX)]))
    return modules


def chapter_no(module_id):
    return int(re.search(r"\d+", module_id).group())


def split_langs(html):
    """Return (fa_html, en_html) from a section's bilingual html.

    Structure: <div class="bi-block"><span class="lang-fa">..</span>
    <span class="lang-en">..</span></div>, possibly several bi-blocks.
    Spans nest, so match by depth counting rather than a lazy regex.
    """
    fa, en = [], []
    for m in re.finditer(r'<span class="lang-(fa|en)">', html):
        depth, pos = 1, m.end()
        for t in re.finditer(r'<span\b[^>]*>|</span>', html[pos:]):
            depth += -1 if t.group(0).startswith('</') else 1
            if depth == 0:
                inner = html[pos:pos + t.start()]
                (fa if m.group(1) == "fa" else en).append(inner)
                break
    if not fa and not en:  # fallback: whole html is Persian body
        return html, ""
    return "\n".join(fa), "\n".join(en)


def main():
    modules = load_modules()
    chapters_dir = os.path.join(SITE, "content", "chapters")
    trans_dir = os.path.join(chapters_dir, "translations")
    quiz_dir = os.path.join(SITE, "content", "quizzes")
    for d in (chapters_dir, trans_dir, quiz_dir):
        os.makedirs(d, exist_ok=True)

    expected = set()
    total_q = total_fig = total_sec = 0
    for mod in modules:
        n = chapter_no(mod["id"])
        tag = f"ch{n:02d}"
        # Chapter markdown: generated export of the live bilingual sections.
        lines = [
            f"# {mod.get('titleFa', '')}",
            f"# {mod.get('titleEn', '')}",
            "",
            "<!-- GENERATED from js/modules/ by scripts/regenerate_content.py — do not edit. "
            "Live source of truth: js/modules/mod*.js -->",
            "",
        ]
        translations = []
        for sec in mod["sections"]:
            total_sec += 1
            fa_html, en_html = split_langs(sec["html"])
            lines += [f"## {sec.get('titleFa', '')} ({sec['id']})", "", fa_html, ""]
            for fig in sec.get("figures", []):
                total_fig += 1
                lines.append(f"![{fig.get('tagFa', '')}]({fig.get('src', '')})")
                # V11 H: <em> not *...* — no markdown asterisks in content/
                lines.append(f"<em>{fig.get('captionFa', '')}</em>")
                lines.append("")
            translations.append({
                "id": sec["id"],
                "titleEn": sec.get("titleEn", ""),
                "htmlEn": en_html,
            })
        md_path = os.path.join(chapters_dir, f"{tag}.md")
        open(md_path, "w", encoding="utf-8").write("\n".join(lines))
        expected.add(os.path.abspath(md_path))

        tr_path = os.path.join(trans_dir, f"{tag}_en.json")
        with open(tr_path, "w", encoding="utf-8") as fh:
            json.dump({"chapter": n, "module": mod["id"], "sections": translations},
                      fh, ensure_ascii=False, indent=1)
        expected.add(os.path.abspath(tr_path))

        quiz = mod.get("quiz", [])
        total_q += len(quiz)
        q_path = os.path.join(quiz_dir, f"{tag}_quiz.json")
        with open(q_path, "w", encoding="utf-8") as fh:
            json.dump(quiz, fh, ensure_ascii=False, indent=1)
        expected.add(os.path.abspath(q_path))

    # Remove stale generated files for chapters that no longer exist live
    # (prevents resurrecting pruned chapters on rebuild).
    removed = []
    for pattern in (os.path.join(chapters_dir, "ch*.md"),
                    os.path.join(trans_dir, "ch*_en.json"),
                    os.path.join(quiz_dir, "ch*_quiz.json")):
        for path in glob.glob(pattern):
            if os.path.abspath(path) not in expected:
                os.remove(path)
                removed.append(os.path.relpath(path, SITE))

    print(f"regenerated content/: {len(modules)} chapters, {total_sec} sections, "
          f"{total_fig} figures, {total_q} questions")
    if removed:
        print("removed stale files:", ", ".join(sorted(removed)))


if __name__ == "__main__":
    main()
