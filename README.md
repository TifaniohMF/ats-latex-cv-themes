# ats-latex-cv-themes

[![Build](https://github.com/TifaniohMF/ats-latex-cv-themes/actions/workflows/build.yml/badge.svg)](https://github.com/TifaniohMF/ats-latex-cv-themes/actions/workflows/build.yml)
[![MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

**Français** | [English](README.en.md)

Un CV et une lettre de motivation en LaTeX, créés en répondant à des questions.
Neuf thèmes sur une colonne, pensés pour que les ATS extraient le texte proprement.

## Démarrage rapide

```bash
git clone https://github.com/TifaniohMF/ats-latex-cv-themes.git
cd ats-latex-cv-themes
python3 scripts/assistant.py
mkdir -p build
pdflatex -output-directory=build main.tex
```

Votre CV est dans `build/main.pdf`. Pour la lettre, compilez `letter.tex` de la même façon.
[Installer les outils](docs/fr/installation.md) · [Ouvrir dans Overleaf](https://www.overleaf.com/docs?snip_uri=https://github.com/TifaniohMF/ats-latex-cv-themes/releases/latest/download/ats-latex-cv-themes.zip)

Vos données restent dans `mon-cv/`, ignoré par Git. L'assistant sauvegarde l'ancienne version avant d'écrire.

## Thèmes

| `classic` | `modern-minimal` | `compact` |
|---|---|---|
| ![classic](docs/previews/classic-fr.jpg) | ![modern-minimal](docs/previews/modern-minimal-fr.jpg) | ![compact](docs/previews/compact-fr.jpg) |
| Candidature formelle | Numérique, conseil | Une page bien remplie |

| `academic` | `tech` | `bilingual` |
|---|---|---|
| ![academic](docs/previews/academic-fr.jpg) | ![tech](docs/previews/tech-fr.jpg) | ![bilingual](docs/previews/bilingual-fr.jpg) |
| Master, recherche | Développeur, data | Une source, FR et EN |

| `quantitative` | `early-career` | `international` |
|---|---|---|
| ![quantitative](docs/previews/quantitative-fr.jpg) | ![early-career](docs/previews/early-career-fr.jpg) | ![international](docs/previews/international-fr.jpg) |
| Mathématiques, data | Stage, premier emploi | Candidature à l'étranger |

Changer de thème : modifiez `\cvmytheme` dans `mon-cv/settings.tex`, ou dans `main.tex` et `letter.tex`
si vous n'utilisez pas l'assistant.

Exemples fictifs malgaches : [examples/madagascar](examples/madagascar/README.md).

## Commandes

| Commande | Effet |
|---|---|
| `make assistant` | créer ou recréer votre CV |
| `make cv` / `make letter` | compiler le CV ou la lettre |
| `make test` | compiler les exemples et vérifier le texte extrait |
| `make previews` | régénérer les aperçus |

## Limite

Aucun CV ne peut garantir de passer tous les ATS. Les tests vérifient l'extraction du texte.

## Documentation

[Installation](docs/fr/installation.md) · [Utilisation](docs/fr/utilisation.md) · [ATS](docs/fr/ats.md) ·
[Personnalisation](docs/fr/personnalisation.md) · [FAQ](docs/fr/faq.md) · [Contribuer](CONTRIBUTING.md) ·
[Licence MIT](LICENSE)

## Crédits

Développé avec l'aide de Claude (IA d'Anthropic) pour le code et la documentation.
