# Medical Bacteriology Portal — Build & Maintenance Makefile
PYTHON ?= python
PORT ?= 8000

.PHONY: all modules mindmaps serve validate clean

all: modules mindmaps

modules:
	$(PYTHON) python/build_bacteriology_modules.py

mindmaps:
	$(PYTHON) python/generate_mindmaps.py

serve:
	$(PYTHON) python/server.py $(PORT)

validate:
	$(PYTHON) python/validate_portal.py
	$(PYTHON) python/validate_bilingual.py
	$(PYTHON) python/validate_content_quality.py

clean:
	rm -rf exports/mindmaps/*
