# ats-latex-cv-themes

[![Build](https://github.com/TifaniohMF/ats-latex-cv-themes/actions/workflows/build.yml/badge.svg)](https://github.com/TifaniohMF/ats-latex-cv-themes/actions/workflows/build.yml)
[![MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

[Français](README.md) | **English**

A LaTeX CV and cover letter, built by answering questions.
Nine single-column themes designed so that applicant tracking systems extract the text cleanly.

## Quick start

```bash
git clone https://github.com/TifaniohMF/ats-latex-cv-themes.git
cd ats-latex-cv-themes
python3 scripts/assistant.py
mkdir -p build
pdflatex -output-directory=build main.tex
```

Your CV is in `build/main.pdf`. Compile `letter.tex` the same way for the letter.
[Install the tools](docs/en/install.md) · [Open in Overleaf](https://www.overleaf.com/docs?snip_uri=https://github.com/TifaniohMF/ats-latex-cv-themes/releases/latest/download/ats-latex-cv-themes.zip)

Your data stays in `mon-cv/`, ignored by Git. The assistant backs up the previous version before writing.

## Themes

| `classic` | `modern-minimal` | `compact` |
|---|---|---|
| ![classic](docs/previews/classic-fr.jpg) | ![modern-minimal](docs/previews/modern-minimal-fr.jpg) | ![compact](docs/previews/compact-fr.jpg) |
| Formal applications | Digital, consulting | One full page |

| `academic` | `tech` | `bilingual` |
|---|---|---|
| ![academic](docs/previews/academic-fr.jpg) | ![tech](docs/previews/tech-fr.jpg) | ![bilingual](docs/previews/bilingual-fr.jpg) |
| Master, research | Developers, data | One source, FR and EN |

| `quantitative` | `early-career` | `international` |
|---|---|---|
| ![quantitative](docs/previews/quantitative-fr.jpg) | ![early-career](docs/previews/early-career-fr.jpg) | ![international](docs/previews/international-fr.jpg) |
| Mathematics, data | Internship, first job | Applying abroad |

To switch themes, edit `\cvmytheme` in `mon-cv/settings.tex`, or in `main.tex` and `letter.tex`
if you do not use the assistant.

Fictional Malagasy examples: [examples/madagascar](examples/madagascar/README.md).

## Commands

| Command | Effect |
|---|---|
| `make assistant` | create or recreate your CV |
| `make cv` / `make letter` | build the CV or the letter |
| `make test` | build the examples and check the extracted text |
| `make previews` | regenerate previews |

## Limit

No CV can guarantee to pass every ATS. The tests check text extraction.

## Documentation

[Installation](docs/en/install.md) · [Usage](docs/en/usage.md) · [ATS](docs/en/ats.md) ·
[Customization](docs/en/customization.md) · [FAQ](docs/en/faq.md) · [Contributing](CONTRIBUTING.md) ·
[MIT License](LICENSE)

## Credits

Built with the help of Claude (an AI by Anthropic) for code and documentation.
