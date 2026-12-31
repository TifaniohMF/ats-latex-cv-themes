# Cibles : make assistant | cv | letter | letters | themes | test | previews | clean
# Autre moteur : make themes ENGINE=xelatex (ou lualatex)
ENGINE ?= pdflatex
THEMES := $(notdir $(wildcard themes/*))
LANGS  := fr en

.PHONY: release assistant cv letter letters themes test previews clean

assistant:     ## crée votre CV en répondant à des questions
	python3 scripts/assistant.py

cv:            ## votre CV (main.tex) -> build/main.pdf
	@mkdir -p build
	$(ENGINE) -halt-on-error -interaction=nonstopmode -output-directory=build main.tex

letter:        ## votre lettre (letter.tex) -> build/letter.pdf
	@mkdir -p build
	$(ENGINE) -halt-on-error -interaction=nonstopmode -output-directory=build letter.tex

letters:       ## lettres d'exemple, tous les thèmes, FR et EN
	@set -e; for t in $(THEMES); do for l in $(LANGS); do \
	bash scripts/build.sh $$t $$l $(ENGINE) letter; done; done

themes:        ## tous les exemples, FR et EN
	@set -e; for t in $(THEMES); do for l in $(LANGS); do \
	bash scripts/build.sh $$t $$l $(ENGINE); done; done

test: themes letters   ## compile puis vérifie l'extraction du texte
	python3 scripts/test_ats.py
	python3 scripts/test_assistant.py $(ENGINE)
	python3 scripts/test_examples.py $(ENGINE)

previews: themes   ## captures PNG pour le README
	@mkdir -p docs/previews
	@for t in $(THEMES); do pdftoppm -r 60 -jpeg -singlefile build/$$t-fr.pdf docs/previews/$$t-fr; done

release:       ## make release V=1.3.0
	bash scripts/release.sh $(V)

clean:
	rm -rf build
