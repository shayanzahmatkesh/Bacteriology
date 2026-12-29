#!/usr/bin/env python3
"""Regenerate (or verify) js/export-assets.js — the file:// asset pack.

Why this exists (audit §9.1): under file://, app.js inlineAssets() cannot
fetch sibling files, so it loads js/export-assets.js, which sets
window.PORTAL_ASSETS = { "<site-relative path>": "<file text>", ... }.
If that pack is stale or missing an asset, the standalone-HTML export
silently inlines old code or throws. This script is the single,
deterministic way to rebuild it; run it after ANY change to css/ or js/
(including modules and app.js), as the last build step before zipping.

What is packed: every local stylesheet and script in the site —
css/**/*.css and js/**/*.js — except js/export-assets.js itself.
Discovery is by glob, never a hand-maintained list, so a newly added
file (e.g. a future css/editorial-upgrade.css) is packed automatically.
As a cross-check, every local css/js referenced by index.html,
articles.html and mindmap.html must be in the pack; if a page references
a file that does not exist on disk, the script fails instead of packing
around it.

Usage:
    python3 scripts/build_export_assets.py            # regenerate pack
    python3 scripts/build_export_assets.py --check    # verify only (CI/QA)
    python3 scripts/build_export_assets.py --site-root PATH --out PATH

--check exits 0 only if the existing pack contains exactly the current
asset set and every packed text is byte-identical (SHA-256) to the file
on disk. It prints each missing / extra / stale entry.

Standard library only; no third-party dependencies.
"""
import argparse
import hashlib
import json
import pathlib
import re
import sys

PAGES = ("index.html", "articles.html", "mindmap.html")
PACK_REL = "js/export-assets.js"
PREFIX = "window.PORTAL_ASSETS="


def discover_assets(site_root: pathlib.Path) -> list[str]:
    """All local CSS/JS in the site, site-relative, sorted, pack excluded."""
    found = []
    for pattern in ("css/**/*.css", "js/**/*.js"):
        for path in site_root.glob(pattern):
            rel = path.relative_to(site_root).as_posix()
            if rel != PACK_REL:
                found.append(rel)
    return sorted(found)


def referenced_assets(site_root: pathlib.Path) -> set[str]:
    """Local css/js referenced by the three entry pages (query stripped)."""
    refs = set()
    for page in PAGES:
        text = (site_root / page).read_text(encoding="utf-8")
        for ref in re.findall(r"""(?:href|src)\s*=\s*["']([^"']+)["']""", text):
            ref = ref.split("?")[0].split("#")[0]
            if ref.startswith(("css/", "js/")) and ref != PACK_REL:
                refs.add(ref)
    return refs


def collect(site_root: pathlib.Path) -> dict[str, str]:
    assets = discover_assets(site_root)
    missing_refs = sorted(referenced_assets(site_root) - set(assets))
    if missing_refs:
        raise SystemExit(
            "ERROR: pages reference local assets missing on disk: "
            + ", ".join(missing_refs)
        )
    return {
        rel: (site_root / rel).read_text(encoding="utf-8") for rel in assets
    }


def render(pack: dict[str, str]) -> str:
    body = json.dumps(pack, ensure_ascii=False, sort_keys=True)
    return PREFIX + body + ";\n"


def parse_pack(text: str) -> dict[str, str]:
    text = text.strip()
    if not text.startswith(PREFIX):
        raise ValueError(f"pack does not start with {PREFIX!r}")
    body = text[len(PREFIX):].rstrip()
    if body.endswith(";"):
        body = body[:-1]
    data = json.loads(body)
    if not isinstance(data, dict) or not all(
        isinstance(k, str) and isinstance(v, str) for k, v in data.items()
    ):
        raise ValueError("pack is not a {path: text} object")
    return data


def sha(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def check(site_root: pathlib.Path, out: pathlib.Path) -> int:
    expected = collect(site_root)
    if not out.exists():
        print(f"FAIL: {out} does not exist; run without --check to build it")
        return 1
    try:
        actual = parse_pack(out.read_text(encoding="utf-8"))
    except (ValueError, json.JSONDecodeError) as exc:
        print(f"FAIL: cannot parse {out}: {exc}")
        return 1
    problems = []
    for rel in sorted(set(expected) - set(actual)):
        problems.append(f"missing from pack: {rel}")
    for rel in sorted(set(actual) - set(expected)):
        problems.append(f"extra in pack (not a current asset): {rel}")
    for rel in sorted(set(expected) & set(actual)):
        if sha(expected[rel]) != sha(actual[rel]):
            problems.append(
                f"stale in pack: {rel} "
                f"(pack sha256 {sha(actual[rel])[:12]}…, "
                f"disk sha256 {sha(expected[rel])[:12]}…)"
            )
    if problems:
        print(f"FAIL: {out} is out of date ({len(problems)} problem(s)):")
        for problem in problems:
            print(f"  - {problem}")
        print("Fix: python3 scripts/build_export_assets.py")
        return 1
    print(f"OK: {out} matches all {len(expected)} local css/js assets "
          "(SHA-256 verified)")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--site-root", type=pathlib.Path,
        default=pathlib.Path(__file__).resolve().parent.parent,
        help="site directory (default: parent of scripts/)",
    )
    parser.add_argument(
        "--out", type=pathlib.Path, default=None,
        help=f"pack path (default: <site-root>/{PACK_REL})",
    )
    parser.add_argument(
        "--check", action="store_true",
        help="verify the existing pack against disk; write nothing",
    )
    args = parser.parse_args()
    site_root = args.site_root.resolve()
    out = (args.out or site_root / PACK_REL).resolve()

    if args.check:
        return check(site_root, out)

    pack = collect(site_root)
    tmp = out.with_suffix(out.suffix + ".tmp")
    tmp.write_text(render(pack), encoding="utf-8")
    tmp.replace(out)  # atomic: never leave a half-written pack
    print(f"Wrote {out} ({out.stat().st_size:,} bytes, {len(pack)} assets)")
    return check(site_root, out)


if __name__ == "__main__":
    sys.exit(main())
