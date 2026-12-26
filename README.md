# ats-latex-cv-themes

[![Build](https://github.com/TifaniohMF/ats-latex-cv-themes/actions/workflows/build.yml/badge.svg)](https://github.com/TifaniohMF/ats-latex-cv-themes/actions/workflows/build.yml)
[![Licence MIT](https://img.shields.io/badge/licence-MIT-blue.svg)](LICENSE)

**Français** | [English](README.en.md)

Neuf thèmes de CV 100 % LaTeX, sur une colonne, pensés pour une extraction de texte propre par les ATS.
Vous écrivez votre CV une fois, puis changez de thème en modifiant une ligne.

| classic | modern-minimal | compact |
|---|---|---|
| ![classic](docs/previews/classic-fr.jpg) | ![modern-minimal](docs/previews/modern-minimal-fr.jpg) | ![compact](docs/previews/compact-fr.jpg) |
| Candidatures formelles | Numérique, conseil | Une page bien remplie |

| academic | tech | bilingual |
|---|---|---|
| ![academic](docs/previews/academic-fr.jpg) | ![tech](docs/previews/tech-fr.jpg) | ![bilingual](docs/previews/bilingual-fr.jpg) |
| Master, recherche | Développeur, data | Une source, FR et EN |

| quantitative | early-career | international |
| --- | --- | --- |
| ![quantitative](docs/previews/quantitative-fr.jpg) | ![early-career](docs/previews/early-career-fr.jpg) | ![international](docs/previews/international-fr.jpg) |
| Profil mathématiques | Profession | Bourse internationale |

## Installation

TeX Live récent. Sous Debian ou Ubuntu :

```bash
sudo apt install texlive-latex-recommended texlive-latex-extra \
  texlive-fonts-recommended texlive-xetex texlive-luatex \
  lmodern fonts-lmodern tex-gyre poppler-utils make python3
git clone https://github.com/TifaniohMF/ats-latex-cv-themes.git
cd ats-latex-cv-themes
```

## Créer votre CV

```bash
mkdir -p mon-cv
cp cv-content.tex mon-cv/          # puis remplacez les données fictives
pdflatex main.tex                  # produit main.pdf
```

`mon-cv/` est prioritaire sur `cv-content.tex` et ignoré par Git, tout comme les PDF à la racine.

## Choisir un thème

Dans `main.tex` :

```latex
\atstheme{classic}
```

Version anglaise : `\documentclass[en]{common/atscv}` avec un contenu en anglais ou écrit avec `\cvtr`.

## Overleaf

[Ouvrir dans Overleaf](https://www.overleaf.com/docs?snip_uri=https://github.com/TifaniohMF/ats-latex-cv-themes/releases/latest/download/ats-latex-cv-themes.zip) (actif après la release v1.0.0).

Importez le dépôt au format ZIP (*New Project > Upload Project*), gardez `main.tex` comme document principal
et le compilateur pdfLaTeX.

## Commandes du dépôt

| Commande | Effet |
|---|---|
| `make cv` | votre CV dans `build/main.pdf` |
| `make themes` | tous les exemples, FR et EN |
| `make test` | compilation puis vérification du texte extrait |
| `make previews` | captures PNG |
| `make themes ENGINE=xelatex` | autre moteur (`lualatex` aussi) |

## Limite

Aucun CV ne peut garantir de passer tous les ATS. `make test` vérifie l'extraction du texte, pas le
comportement d'un logiciel de recrutement donné.

## Documentation

[Utilisation](docs/fr/utilisation.md) · [Bonnes pratiques ATS](docs/fr/ats.md) ·
[Personnalisation](docs/fr/personnalisation.md) · [FAQ](docs/fr/faq.md) ·
[Contribuer](CONTRIBUTING.md) · [Licence MIT](LICENSE)

## Lettre de motivation

Assortie à chaque thème : `pdflatex letter.tex` (voir [Utilisation](docs/fr/utilisation.md)).
