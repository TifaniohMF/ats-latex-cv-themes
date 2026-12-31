# Changelog

## [1.3.0] - non publiée

### Ajouté
- Exemples malgaches fictifs (stage étudiant, premier emploi), FR et EN, avec lettres.
- `scripts/release.sh` pour publier une release depuis le terminal.
- Crédits dans les README.

### Modifié
- L'assistant compile les PDF à la fin.

### Corrigé
- La lettre fictive n'est plus imprimée avec un CV personnel.

## [1.2.0] - 2026-12-26

### Ajouté
- Assistant bilingue `scripts/assistant.py` (CV et lettre), avec sauvegarde de l'ancienne version.
- `mon-cv/settings.tex` pour le thème et la langue.
- Test de l'assistant, guides d'installation PC et Termux.

### Modifié
- README réécrits, avec démarrage rapide et galerie.

## [1.1.0] - 2026-12-26

### Ajouté
- Lettre de motivation assortie à tous les thèmes (FR, EN, bilingue), `make letter`.

### Modifié
- early-career, quantitative et international ont chacun leur ordre de sections et leur style.

### Corrigé
- Avertissements LaTeX des trois derniers thèmes, titre du CV d'exemple, aperçus du Makefile.
- Suppression de `latexmkrc`.

## [1.0.0] - 2026-12-24

### Ajouté
- Classe commune `atscv` et neuf thèmes : classic, modern-minimal, compact, academic, tech, bilingual, early-career, quantitative, international.
- Exemples fictifs en français, anglais et bilingue.
- Makefile, test d'extraction `pdftotext` et workflow GitHub Actions.
- Documentation en français et en anglais.
