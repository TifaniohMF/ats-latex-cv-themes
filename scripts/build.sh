#!/usr/bin/env bash
# Compile l'exemple d'un thème : scripts/build.sh THEME LANGUE [pdflatex|xelatex|lualatex] [cv|letter]
# Résultat : build/THEME-LANGUE.pdf
set -euo pipefail
cd "$(dirname "$0")/.."
theme=$1
lang=$2
engine=${3:-pdflatex}
data="examples/$lang/cv-content"
[ "$theme" = bilingual ] && data="examples/bilingual/cv-content"
job="$theme-$lang"
kind=${4:-cv}
body='\makecv'
if [ "$kind" = letter ]; then
  folder=$lang
  [ "$theme" = bilingual ] && folder=bilingual
  body="\\input{examples/$folder/letter-content}\\makecoverletter"
  job="$job-letter"
fi
mkdir -p build/src
cat > "build/src/$job.tex" <<TEX
\\documentclass[$lang]{common/atscv}
\\atstheme{$theme}
\\begin{document}
\\input{$data}
$body
\\end{document}
TEX
if ! "$engine" -interaction=nonstopmode -halt-on-error \
     -output-directory=build "build/src/$job.tex" > "build/$job.out" 2>&1; then
  echo "ECHEC $job ($engine)" >&2
  tail -n 30 "build/$job.out" >&2
  exit 1
fi
echo "OK    build/$job.pdf ($engine)"
