# Installation

## PC (Debian or Ubuntu)

```bash
sudo apt install git make python3 poppler-utils lmodern fonts-lmodern tex-gyre \
  texlive-latex-recommended texlive-latex-extra texlive-fonts-recommended \
  texlive-xetex texlive-luatex
```

## Android (Termux)

These steps have not been tested for this project yet.

```bash
pkg install git make python poppler texlive-installer
termux-install-tl
```

TeX Live is large: make sure you have space and a stable connection.
If a `.sty` file is missing, run `tlmgr install package-name`.

## Without installing

Open the project on Overleaf with the README link and edit `cv-content.tex`.
Do not put personal data in a shared project.
