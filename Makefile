PYTHON ?= python3

# Notes that quote Chinese (the atlas and the cut-measure note, including
# the supplementary-plane character U+230C8) build with XeLaTeX, Noto Serif
# CJK SC and HanaMinB (Ubuntu packages fonts-noto-cjk and fonts-hanazono).
# Detection is automatic: any CJK ideograph in notes/$(NOTE).md selects it.
ifneq ($(NOTE),)
ifneq ($(shell LC_ALL=C.UTF-8 grep -qP '[\x{3000}-\x{9FFF}\x{20000}-\x{2FFFF}]' notes/$(NOTE).md 2>/dev/null && echo cjk),)
PAPER_ENGINE ?= xelatex
PAPER_UNICODE ?= true
ifneq ($(shell LC_ALL=C.UTF-8 grep -q "𣃈" notes/$(NOTE).md 2>/dev/null && echo upper),)
PAPER_CJK_UPPER ?= true
endif
endif
endif
PAPER_ENGINE ?= pdflatex

.PHONY: check paper papers figures programme publication site opening condensed

check:
	$(PYTHON) scripts/check_repository.py
	sha256sum -c docs/SHA256SUMS

programme:
	$(error Programme snapshots are retired; use research/STATE.md)

ifeq ($(NOTE),newton-polygon-cannot-be-halved)
paper: papers/newton-rectangle.svg.pdf
endif

papers/%.svg.pdf: notes/%.svg
	inkscape "$<" --export-type=pdf --export-filename="$@"

paper:
	@test -n "$(NOTE)" || (echo "usage: make paper NOTE=<slug> (builds notes/<slug>.md only)"; exit 1)
	@set -e; title=$$(sed -n '1s/^# //p' notes/$(NOTE).md | cut -c1-90); \
	pandoc notes/$(NOTE).md --standalone --to=latex --top-level-division=section \
	  --template=papers/research-note-template.tex -V "note-title=$$title" \
	  -V "unicode-cjk=$(PAPER_UNICODE)" -V "cjk-upper=$(PAPER_CJK_UPPER)" -o papers/$(NOTE).tex; \
	mkdir -p .build/$(NOTE) out/papers; \
	for i in 1 2; do $(PAPER_ENGINE) -no-shell-escape -halt-on-error -interaction=nonstopmode \
	  -output-directory=.build/$(NOTE) papers/$(NOTE).tex >/dev/null || \
	  { tail -30 .build/$(NOTE)/$(NOTE).log; exit 1; }; done; \
	cp .build/$(NOTE)/$(NOTE).pdf out/papers/$(NOTE).pdf; \
	grep -c "Overfull" .build/$(NOTE)/$(NOTE).log | sed 's/^/overfull boxes: /'

papers:
	$(error Full rebuild disabled: use make paper NOTE=<slug> or scripts/build_papers.py --paper <slug>)

condensed:
	$(PYTHON) scripts/condense_papers.py

figures:
	$(error Disabled: the legacy figure script runs mathematical verification; preserve existing figures and use written proofs)

publication:
	@test -n "$(PAPER)" || (echo "usage: make publication PAPER=<slug>"; exit 1)
	$(PYTHON) scripts/build_papers.py --paper "$(PAPER)"
	$(PYTHON) scripts/package_publication.py --paper "$(PAPER)"

site:
	$(PYTHON) scripts/build_site.py

opening:
	$(PYTHON) scripts/build_site.py --opening-only
