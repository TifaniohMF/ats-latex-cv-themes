# Personnalisation

Dans `main.tex`, juste avant `\begin{document}` :

```latex
\definecolor{cvaccent}{HTML}{7A1F1F}                     % couleur
\geometry{margin=1.8cm}                                  % marges
\cvorder{summary,skills,experience,education,languages}  % ordre, sans espaces
```

Une section remplie mais absente de `\cvorder` déclenche un avertissement.

## Créer un thème

1. Copiez `themes/classic` vers `themes/mon-theme`.
2. Renommez le style en `theme-mon-theme.sty`.
3. Mettez à jour `\ProvidesPackage{themes/mon-theme/theme-mon-theme}` et `\def\cvmytheme{mon-theme}` dans `main.tex`.
4. Lancez `make test` : le nouveau thème est détecté automatiquement.
