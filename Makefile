# Skanaus! „Kas šaldytuve?“ – surinkimas ir testai
PY ?= python3

.PHONY: all build validate export zip audit test test-py test-art test-e2e
all: validate build export

validate:        ## Duomenų patikra (receptai, produktai, piešinių specifikacijos)
	$(PY) build/validate.py

build:           ## data/*.json -> site/recipes.js
	$(PY) build/build.py

audit:           ## Automatinė receptų patikra -> docs/AUDITAS.md, data/audit.json
	$(PY) build/audit.py --write

export:          ## site/ -> dist/skanaus/ (savarankiška statinė svetainė)
	$(PY) build/export.py

zip:             ## dist/skanaus-svetaine.zip
	$(PY) build/export.py --zip

test: test-py test-art test-e2e

test-py:
	$(PY) -m unittest discover -s tests -v

test-art:
	node tests/test_art.js

test-e2e: export
	node tests/e2e.js
