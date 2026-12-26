# Utilisation

Tout le contenu se trouve dans un seul fichier : `mon-cv/cv-content.tex`.

## Identité

`\cvname`, `\cvheadline`, `\cvlocation`, `\cvphone`, `\cvemail`, `\cvlinkedin`, `\cvgithub`.
Pour LinkedIn et GitHub, écrivez seulement l'identifiant. Une commande absente n'affiche rien.

## Sections

Chaque section s'écrit `\cvblock{clé}{contenu}`. Clés : `summary`, `experience`, `education`, `skills`,
`projects`, `languages`, `certifications`, `research`, `publications`. Une section absente est omise.

| Commande | Arguments |
|---|---|
| `\cventry` | poste, organisme, lieu, dates |
| `\cvproject` | nom, technologies, dates |
| `\cvrepo` | nom du dépôt GitHub (après `\cvproject`) |
| `\cvskill` | catégorie, liste |
| `\cvlanguage` | langue, niveau |
| `\cvcert` | intitulé, organisme, date |
| `\cvpub` | auteurs, titre, support, année |

Les listes à puces utilisent `\begin{cvitems} \item ... \end{cvitems}`.

## Caractères spéciaux

Écrivez `\%`, `\&`, `\#`, `\$` et `\_` dans le texte courant.

## Bilingue

`\cvtr{texte français}{English text}` affiche la version correspondant à `[fr]` ou `[en]`.
Voir `examples/bilingual/cv-content.tex`.

## Lettre de motivation

Remplissez `mon-cv/letter-content.tex` (modèle : `letter-content.tex`), choisissez dans `letter.tex`
le même thème que le CV, puis lancez `pdflatex letter.tex` ou `make letter`.
Commandes : `\cvrecipient`, `\cvdate`, `\cvsubject`, `\cvopening`, `\cvletterbody`, `\cvclosing`.
Les coordonnées sont reprises du CV.
