.PHONY: validate build clean install fmt test ci

PY := python3
ONTOLOGY_FILES := $(shell find ontology -name "*.ttl")
DATA_FILES := $(shell find jurisdictions tokens -name "*.ttl" 2>/dev/null)

install:
	$(PY) -m pip install -r ingest/requirements.txt

validate:
	$(PY) ingest/validate.py $(ONTOLOGY_FILES) $(DATA_FILES)

build: validate
	$(PY) ingest/build.py \
		--ontology ontology/ \
		--data jurisdictions/ tokens/ \
		--out build/

fmt:
	$(PY) -m ruff format ingest/

test:
	$(PY) -m pytest ingest/tests

ci: validate test

clean:
	rm -rf build/* site/build site/.svelte-kit
