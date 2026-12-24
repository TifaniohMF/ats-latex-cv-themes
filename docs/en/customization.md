# Customization

In `main.tex`, after `\atstheme{...}` and before `\begin{document}`:

```latex
\definecolor{cvaccent}{HTML}{7A1F1F}                     % color
\geometry{margin=1.8cm}                                  % margins
\cvorder{summary,skills,experience,education,languages}  % order, no spaces
```

## New theme

1. Copy `themes/classic` to `themes/my-theme`.
2. Rename the style to `theme-my-theme.sty`.
3. Update `\ProvidesPackage{themes/my-theme/theme-my-theme}` and `\atstheme{my-theme}`.
4. Run `make test`; the theme is picked up automatically.
