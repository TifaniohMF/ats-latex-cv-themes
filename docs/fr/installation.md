# Installation

## PC (Debian ou Ubuntu)

```bash
sudo apt install git make python3 poppler-utils lmodern fonts-lmodern tex-gyre \
  texlive-latex-recommended texlive-latex-extra texlive-fonts-recommended \
  texlive-xetex texlive-luatex
```

## Android (Termux)

Ces étapes n'ont pas encore été testées pour ce projet.

```bash
pkg install git make python poppler texlive-installer
termux-install-tl
```

L'installation de TeX Live est volumineuse : prévoyez de l'espace et une connexion stable.
Si un fichier `.sty` manque, installez-le avec `tlmgr install nom-du-paquet`.

## Sans rien installer

Créez le dépôt sur Overleaf avec le lien du README, puis modifiez `cv-content.tex`.
Si le projet est partagé, n'y mettez pas vos données.
