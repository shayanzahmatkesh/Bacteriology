#!/usr/bin/env python3
"""Validate that every downloadable PDF under exports/ is Persian-only.

Policy (audit §0.1 / §2.5 / §9.4): no parallel English headings, captions,
paragraphs, table columns, cover/TOC/footer text in any PDF, whatever the
site UI language is. Allowed Latin: scientific genus/species names, standard
abbreviations/symbols, parenthetical specialised terms inside Persian text,
bibliographic data (authors, journal, year, DOI), URLs/handles.

This is deliberately NOT a "zero Latin letters" test. A line is flagged as
parallel English only when it is a pure-Latin line (no Persian on the line)
that reads as English prose/a heading/a caption, or matches a known
parallel-text marker. Latin terms embedded in a Persian line never flag.

Also checks: exact A4 portrait on every page, blank pages (no text AND no
image), raw LaTeX leaks, Persian font embedded (text PDFs), and image-only
PDFs (mindmaps: no text layer -> language is unverifiable from the PDF
itself; the sibling .docx in the same folder is scanned for English
markers as evidence, and the PDF is reported WARN/FAIL accordingly).

Usage:  python3 scripts/validate_pdf_language.py [--exports DIR] [--json OUT]
Exit:   0 = all PASS/WARN, 1 = at least one FAIL, 2 = tooling error.
Requires poppler: pdfinfo, pdftotext, pdffonts, pdfimages.
"""
import argparse, json, pathlib, re, subprocess, sys, zipfile

FA_RE = re.compile(r"[؀-ۿ]")
WORD_RE = re.compile(r"[A-Za-z][A-Za-z\-']+")
EN_STOP = set(
    "the and of to in is are was were for with on as by an be this that from "
    "or it at which can may also not but have has been will would their these "
    "those than then when where while into between through during before "
    "after each other more most such only over under about a".split())

# Known parallel-English furniture (cover / divider / footer / quiz labels).
# NOTE: the page header «۱۴ 🦠 ۴» + SEMUMS is correct per Shayan and is
# allowlisted below; do not flag or "fix" it.
MARKERS = [
    r"\bChapter\s+\d+\s*:", r"\bMEDICAL BACTERIOLOGY\b",
    r"\bMedical Bacteriology\b", r"\bBILINGUAL\b",
    r"\bSemnan University of Medical Sciences\b",
    r"\bDepartment of Microbiology\b", r"\bSchool of Medicine\b",
    r"\bDr\.\s+Omid Pajand\b", r"\bShayan Zahmatkesh\s*&\s*Aryan Dehini\b",
    r"\bExplanation\s*:", r"\bComplete Guide\b",
    r"\bMedical Bacteriology Mindmap\b", r"\bFigure\s+\d+\s*[.:]",
    r"\bTable\s+\d+\s*[.:]", r"\bExam Summary\b", r"\bReferences\b",
]
MARKER_RE = re.compile("|".join(MARKERS))

# Lines that are allowed Latin even when pure-Latin and multi-word:
# DOI / URL / handle / e-mail only, abbreviation clusters, bibliographic
# author+journal+year lines (articles PDF), the SEMUMS header wordmark.
ALLOW_RES = [
    re.compile(r"^(DOI\s*:?\s*)?10\.\d{4,9}/\S+$", re.I),
    re.compile(r"^(\S+\.)+(io|com|org|net|edu|ir)(/\S*)?$", re.I),
    re.compile(r"^@[\w.]+$"),
    re.compile(r"^SEMUMS$"),
    re.compile(r"^[A-Z0-9][A-Z0-9 ,./+\-]*$"),          # abbrev/symbol cluster
    re.compile(r"—.*\b(19|20)\d\d\b"),                    # authors — journal — year
    re.compile(r"\b(Annual Review|Nature Reviews|Frontiers in|Annals of)\b.*\b(19|20)\d\d\b"),
    # bibliographic author list — journal (year may wrap to next line)
    re.compile(r"&.*—\s*(Annual Review|Annals of|Nature|Frontiers|Journal|Reviews?)\b"),
    # chemical / pathway formula chains (audit §0.1: symbols allowed)
    re.compile(r"(⟶|→).*([+×=]|\b(PEP|ATP|ADP|NAD|DNA|mRNA|DHPS|DHFR|THF|PABA|CFTR|Gs)\b)"),
    re.compile(r"^[A-Z][A-Za-z0-9α-ω+\-]*\s*(\+|⟶|→|=)"),
    re.compile(r"^(EI|HPr|EIIA|EIIB|IIC|NAG|NAM)[,\s]"),
    re.compile(r"\b(NAG|NAM)\b.*⟶.*\b(NAG|NAM)\b"),   # peptidoglycan chain
    # table row of scientific names / specialised terms only
    re.compile(r"(Klebsiella granulomatis|Treponema pallidum|HSV-1)"),
    re.compile(r"^\W*Adenylyl cyclase \(activated by Gs-"),
]
# Scientific names / single specialised terms: <=3 capitalised-or-lowercase
# Latin words with no English stopword (Escherichia coli, S. aureus, LPS).
def is_scientific(words):
    return len(words) <= 3 and not any(w.lower() in EN_STOP for w in words)

LATEX_RE = re.compile(
    r"\\(?:frac|dfrac|text|mathrm|mathbf|mathit|textit|textbf|alpha|beta|"
    r"gamma|delta|mu|times|rightarrow|leftarrow|begin|end|sqrt|sum|int)\b"
    r"|\$\$|\\\(|\\\[|&(?:amp|lt|gt|quot);")

def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True,
                          errors="ignore").stdout

def clean(line):
    return re.sub(r"[‪‫‬‭‮⁦-⁩]", "", line).strip(" \t|")

def flag_line(line):
    """Return reason string if line is parallel English, else None."""
    s = clean(line)
    if not s or FA_RE.search(s):
        return None                      # Latin inside Persian text: allowed
    words = WORD_RE.findall(s)
    if not words:
        return None
    if any(r.search(s) for r in ALLOW_RES) and not MARKER_RE.search(s):
        return None
    if MARKER_RE.search(s):
        return "marker"
    if is_scientific(words):
        return None
    stops = sum(1 for w in words if w.lower() in EN_STOP)
    titlecase = sum(1 for w in words if w[:1].isupper()) / len(words)
    if len(words) >= 4 and (stops >= 1 or titlecase >= 0.6):
        return "en-line"
    if len(words) >= 3 and stops >= 2:
        return "en-line"
    return None

def check_pdf(path, root):
    rel = str(path.relative_to(root))
    info = run(["pdfinfo", "-f", "1", "-l", "100000", str(path)])
    m = re.search(r"^Pages:\s+(\d+)", info, re.M)
    if not m:
        return {"file": rel, "verdict": "FAIL", "error": "pdfinfo failed"}
    pages = int(m.group(1))
    sizes = re.findall(r"^Page\s+\d+ size:\s+([\d.]+) x ([\d.]+) pts", info, re.M)
    bad_size = [s for s in sizes
                if abs(float(s[0]) - 595.28) > 1.5 or abs(float(s[1]) - 841.89) > 1.5]
    title = (re.search(r"^Title:\s+(.*)$", info, re.M) or [None, ""])[1].strip()

    text = run(["pdftotext", "-layout", str(path), "-"])
    page_texts = text.split("\f")
    if page_texts and not page_texts[-1].strip():
        page_texts = page_texts[:-1]
    img_pages = set()
    for ln in run(["pdfimages", "-list", str(path)]).splitlines()[2:]:
        mm = re.match(r"\s*(\d+)\s+\d+\s+image", ln)
        if mm:
            img_pages.add(int(mm.group(1)))
    blank = [i + 1 for i, t in enumerate(page_texts)
             if len(t.strip()) < 20 and (i + 1) not in img_pages]
    fa_chars = len(FA_RE.findall(text))
    lat_chars = len(re.findall(r"[A-Za-z]", text))
    image_only = fa_chars == 0 and lat_chars == 0 and bool(img_pages)

    flagged = []
    for pg, t in enumerate(page_texts, 1):
        for line in t.splitlines():
            reason = flag_line(line)
            if reason:
                flagged.append({"page": pg, "reason": reason,
                                "text": clean(line)[:140]})
    latex = len(LATEX_RE.findall(text))
    fonts = run(["pdffonts", str(path)])
    fa_font = bool(re.search(r"Vazirmatn|Noto.*(Arabic|Naskh)|XB |B Nazanin", fonts))

    # Image-only (mindmap) PDFs: scan sibling .docx for English evidence.
    docx_en = []
    if image_only:
        for docx in sorted(path.parent.glob("*.docx")):
            try:
                xml = zipfile.ZipFile(docx).read("word/document.xml").decode("utf8", "ignore")
            except Exception:
                continue
            plain = re.sub(r"<[^>]+>", " ", xml)
            docx_en = sorted(set(MARKER_RE.findall(plain))) or \
                [s[:80] for s in re.findall(r"Chapter\s+\d+\s*:[^<]{0,70}", plain)]

    reasons = []
    if flagged:
        reasons.append(f"{len(flagged)} parallel-EN line(s)")
    if bad_size:
        reasons.append(f"{len(bad_size)} non-A4-portrait page(s): {bad_size[:3]}")
    if blank:
        reasons.append(f"blank page(s): {blank[:10]}")
    if latex:
        reasons.append(f"{latex} LaTeX/entity leak(s)")
    if not image_only and not fa_font:
        reasons.append("no embedded Persian font found")
    if image_only and docx_en:
        reasons.append(f"image-only; sibling docx has EN markers: {docx_en[:3]}")

    if reasons:
        verdict = "FAIL"
    elif image_only:
        verdict = "WARN"   # FA-looking raster, but no text layer to verify
        reasons.append("image-only PDF: language unverifiable from text layer")
    else:
        verdict = "PASS"
    return {"file": rel, "verdict": verdict, "pages": pages,
            "a4_portrait": not bad_size, "blank_pages": blank,
            "fa_chars": fa_chars, "latin_chars": lat_chars,
            "en_parallel_lines": len(flagged), "en_samples": flagged[:5],
            "latex_leaks": latex, "fa_font": fa_font,
            "image_only": image_only, "metadata_title": title,
            "reasons": reasons}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--exports", default=None,
                    help="exports dir (default: <site>/exports)")
    ap.add_argument("--json", default=None, help="also write JSON report here")
    a = ap.parse_args()
    site = pathlib.Path(__file__).resolve().parent.parent
    exports = pathlib.Path(a.exports) if a.exports else site / "exports"
    pdfs = sorted(exports.rglob("*.pdf"))
    if not pdfs:
        print(f"no PDFs under {exports}", file=sys.stderr); return 2
    results = [check_pdf(p, site) for p in pdfs]
    for r in results:
        print(f"{r['verdict']:4} {r['file']}  pp={r.get('pages')} "
              f"en_lines={r.get('en_parallel_lines')} "
              f"blank={r.get('blank_pages')} latex={r.get('latex_leaks')} "
              f"{'; '.join(r.get('reasons', []))}")
        for s in r.get("en_samples", [])[:3]:
            print(f"       p{s['page']} [{s['reason']}] {s['text']}")
    n_fail = sum(1 for r in results if r["verdict"] == "FAIL")
    n_warn = sum(1 for r in results if r["verdict"] == "WARN")
    print(f"\n{len(results)} PDFs: {len(results)-n_fail-n_warn} PASS, "
          f"{n_warn} WARN, {n_fail} FAIL")
    if a.json:
        pathlib.Path(a.json).write_text(
            json.dumps(results, ensure_ascii=False, indent=1))
    return 1 if n_fail else 0

if __name__ == "__main__":
    sys.exit(main())
