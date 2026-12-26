# ats-latex-cv-themes

[![Build](https://github.com/TifaniohMF/ats-latex-cv-themes/actions/workflows/build.yml/badge.svg)](https://github.com/TifaniohMF/ats-latex-cv-themes/actions/workflows/build.yml)
[![MIT License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

[Français](README.md) | **English**

Nine single-column, pure LaTeX CV themes designed for clean text extraction by applicant tracking systems.
Write your CV once, switch themes by editing one line.

| classic | modern-minimal | compact |
|---|---|---|
| ![classic](docs/previews/classic-fr.jpg) | ![modern-minimal](docs/previews/modern-minimal-fr.jpg) | ![compact](docs/previews/compact-fr.jpg) |
| Formel Candidate | Numeric, advice | A page full well |

| academic | tech | bilingual |
|---|---|---|
| ![academic](docs/previews/academic-fr.jpg) | ![tech](docs/previews/tech-fr.jpg) | ![bilingual](docs/previews/bilingual-fr.jpg) |
| Master, search | Développeur, data | A source, FR et EN |

| quantitative | early-career | international |
| --- | --- | --- |
| ![quantitative](docs/previews/quantitative-fr.jpg) | ![early-career](docs/previews/early-career-fr.jpg) | ![international](docs/previews/international-fr.jpg) |
| Math Profile | Occupation | International Scholarship |

## Install

A recent TeX Live. On Debian or Ubuntu:

```bash
sudo apt install texlive-latex-recommended texlive-latex-extra \
  texlive-fonts-recommended texlive-xetex texlive-luatex \
  lmodern fonts-lmodern tex-gyre poppler-utils make python3
git clone https://github.com/TifaniohMF/ats-latex-cv-themes.git
cd ats-latex-cv-themes
```

## Build your CV

```bash
mkdir -p mon-cv
cp examples/en/cv-content.tex mon-cv/   # then replace the fictional data
pdflatex main.tex                       # set [en] in main.tex first
```

`my-cv/` takes priority over `cv-content.tex` and ignored by git, just like the pdf at the root. 

## Choose a theme 
In `Main.Tex`: 
```Latex
 \atstheme{Classic} 
```

English version: `\DocumentClass[en]{common/atscv}` with English content or written with `\CVTR`. 

## Overleaf

[Open in Overleaf](https://www.overleaf.com/docs?snip_uri=https://github.com/TifaniohMF/ats-latex-cv-themes/releases/latest/download/ats-latex-cv-themes.zip) (active after release v1.0.0).

 Import the repository in ZIP format (*New Project > Upload Project*), keep `Main.Tex` as the main document and the PDFLatex compiler. 

## Deposit Orders 

| Order | Effect | 
|---|---| 
| `Make CV` | Your CV in `build/main.pdf` | 
| `Make Themes` | All examples, FR and en | 
| `Make Test` | compilation then verification of extracted text | 
| `Make Previews` | catches png | 
| `Make Themes Engine=XelateX` | Other motor (`LualateX` too) | 

## Limit

 No CV can guarantee to pass all ATS. `Make test` checks the text extraction, not the behavior of a given recruitment software.

## Documentation

[Usage](docs/en/usage.md) · [ATS good practices](docs/en/ats.md) ·
[Customization](docs/en/customization.md) · [FAQ](docs/en/faq.md) ·
[Contributing](CONTRIBUTING.md) · [MIT License](LICENSE)

## Cover letter

Matches every theme: `pdflatex letter.tex` (see [Usage](docs/en/usage.md)).
