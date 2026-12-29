# Medical Bacteriology Portal — Build & Maintenance Makefile
# Live source of truth: js/modules/mod*.js. The content/ tree is a generated
# export (see content/README.md); never build the site from it, so pruned
# content cannot be resurrected by a rebuild.
#
# Standard workflow (audit §9.3 / §14 order):
#   1. edit content (js/modules/*, css/*, js/app.js, ...)
#   2. make validate          JS syntax + JSON + export-assets freshness
#   3. make pdf-fa            rebuild ALL site PDFs in Persian only + QA
#   4. make export-assets     repack js/export-assets.js (LAST, after edits)
#   5. re-measure PDF pages/sizes into index.html + README, then zip
#
# PDF rule (audit §0.1, absolute): every downloadable PDF is Persian-only.
# `make pdf-fa` therefore passes --mode fa for every kind. Never add a
# faen/EN PDF target here, and do not use ../pdf-engine/build_all.py as-is:
# it still builds complete/questions/chapters as faen (bilingual).
PYTHON ?= python3
PORT ?= 8000
# Real PDF generator lives outside the site tree (not in the release zip):
PDF_ENGINE ?= ../pdf-engine
# Its venv carries weasyprint/playwright/pymupdf (see requirements.txt);
# override PDF_PY=python3 only if those are installed system-wide.
PDF_PY ?= $(PDF_ENGINE)/.venv/bin/python

.PHONY: all content serve validate export-assets check-export-assets pdf-fa help

all: content

help:
	@echo "make validate       JS syntax (node --check), JSON, export-assets hash check"
	@echo "make pdf-fa         FA-only PDFs (handout+questions+articles+19 chapters) + QA gate"
	@echo "make export-assets  regenerate js/export-assets.js from current css/js (run last)"
	@echo "make content        regenerate content/ export from live modules"
	@echo "make serve          local preview on PORT=$(PORT)"

content:
	$(PYTHON) scripts/regenerate_content.py

serve:
	$(PYTHON) -m http.server $(PORT)

# Syntax/JSON/freshness gate. Does NOT check PDF language (audit §9.4):
# that gate is pdf-engine/qa.py inside `make pdf-fa`, plus the §13 checklist
# in docs/V10_QA_REPORT_FA.md (parallel-EN scan still to be added there).
validate:
	@for f in js/modules/*.js js/*.js; do node --check $$f || exit 1; done
	$(PYTHON) -c "import glob, json; [json.load(open(f)) for f in glob.glob('content/**/*.json', recursive=True)+['manifest.json']]; print('JSON valid')"
	$(PYTHON) scripts/build_export_assets.py --check

# Regenerate the file:// asset pack from the real local css/js (audit §9.1).
# Run after ANY css/js/module edit, as the final step before zipping.
export-assets:
	$(PYTHON) scripts/build_export_assets.py

check-export-assets:
	$(PYTHON) scripts/build_export_assets.py --check

# Single command: Persian-only PDF build + QA (audit §9.3).
# Steps: refresh pdf data from live modules -> engine.py --mode fa for the
# handout (complete 19 chapters), question bank, articles and each chapter
# -> qa.py gate on every stamped output. Outputs land in
# $(PDF_ENGINE)/build/*-stamped.pdf; the coordinator copies the QA-passed
# files into exports/ (handout/questions/articles) and exports/chapters/,
# deletes any old bilingual PDF there, and re-measures pages/sizes.
# NOT covered: exports/mindmaps/* — their generator is
# ../work/make_portrait_mindmaps.py (outside site/ and pdf-engine/);
# coordinator runs it separately after removing EN titles (audit §2.4).
pdf-fa:
	$(PDF_PY) $(PDF_ENGINE)/regen_pdf_data.py
	$(PDF_PY) $(PDF_ENGINE)/engine.py --course bacteriology --kind handout --mode fa --chapters 1-19 --renderer playwright --out bacteriology_handout_fa.pdf
	$(PDF_PY) $(PDF_ENGINE)/engine.py --course bacteriology --kind questions --mode fa --chapters 1-19 --renderer playwright --out bacteriology_questions.pdf
	$(PDF_PY) $(PDF_ENGINE)/engine.py --course bacteriology --kind articles --mode fa --chapters 1 --renderer playwright --out bacteriology_articles_fa.pdf
	@for n in $$(seq 1 19); do nn=$$(printf '%02d' $$n); \
	  $(PDF_PY) $(PDF_ENGINE)/engine.py --course bacteriology --kind chapters --mode fa --chapters $$n --renderer playwright --out ch$$nn.pdf || exit 1; \
	done
	@for f in bacteriology_handout_fa bacteriology_questions bacteriology_articles_fa $$(for n in $$(seq 1 19); do printf 'ch%02d ' $$n; done); do \
	  echo "QA $$f"; $(PDF_PY) $(PDF_ENGINE)/qa.py $(PDF_ENGINE)/build/$$f-stamped.pdf || exit 1; \
	done
	@echo "pdf-fa done: QA-passed FA PDFs in $(PDF_ENGINE)/build/*-stamped.pdf"
