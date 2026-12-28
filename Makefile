# Medical Bacteriology Portal — Build & Maintenance Makefile
# Live source of truth: js/modules/mod*.js. The content/ tree is a generated
# export (see content/README.md); never build the site from it, so pruned
# content cannot be resurrected by a rebuild.
PYTHON ?= python3
PORT ?= 8000

.PHONY: all content serve validate

all: content

content:
	$(PYTHON) scripts/regenerate_content.py

serve:
	$(PYTHON) -m http.server $(PORT)

validate:
	@for f in js/modules/*.js js/app.js js/flashcards.js; do node --check $$f || exit 1; done
	$(PYTHON) -c "import glob, json; [json.load(open(f)) for f in glob.glob('content/**/*.json', recursive=True)]; print('content JSON valid')"
