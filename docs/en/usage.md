# Usage

All content lives in one file: `mon-cv/cv-content.tex`.

## Identity

`\cvname`, `\cvheadline`, `\cvlocation`, `\cvphone`, `\cvemail`, `\cvlinkedin`, `\cvgithub`.
For LinkedIn and GitHub, give the handle only. A missing command prints nothing.

## Sections

Each section is `\cvblock{key}{content}`. Keys: `summary`, `experience`, `education`, `skills`,
`projects`, `languages`, `certifications`, `research`, `publications`. Missing sections are skipped.

| Command | Arguments |
|---|---|
| `\cventry` | position, organization, place, dates |
| `\cvproject` | name, technologies, dates |
| `\cvrepo` | GitHub repository name (after `\cvproject`) |
| `\cvskill` | category, list |
| `\cvlanguage` | language, level |
| `\cvcert` | title, issuer, date |
| `\cvpub` | authors, title, venue, year |

Bullet lists use `\begin{cvitems} \item ... \end{cvitems}`.

Escape special characters: `\%`, `\&`, `\#`, `\$`, `\_`.

Bilingual text: `\cvtr{texte français}{English text}` follows the `[fr]` or `[en]` class option.

## Cover letter

Fill in `mon-cv/letter-content.tex` (template: `examples/en/letter-content.tex`), pick the same theme
and `\def\cvmylang{en}` in `letter.tex` (or in `mon-cv/settings.tex`), then run `pdflatex letter.tex` or `make letter`.
Commands: `\cvrecipient`, `\cvdate`, `\cvsubject`, `\cvopening`, `\cvletterbody`, `\cvclosing`.
Contact details come from the CV.
