#!/usr/bin/env bash
# Publie une release depuis le terminal : bash scripts/release.sh 1.3.0
# Relançable : si une étape échoue, corrigez puis relancez la même commande.
set -euo pipefail
cd "$(dirname "$0")/.."

die() { echo "ERREUR : $*" >&2; exit 1; }

version=${1:-}
[[ $version =~ ^[0-9]+\.[0-9]+\.[0-9]+$ ]] || die "usage : bash scripts/release.sh X.Y.Z"
tag="v$version"

command -v gh >/dev/null || die "gh n'est pas installé"
gh auth status >/dev/null 2>&1 || die "lancez d'abord : gh auth login"
[ "$(git branch --show-current)" = main ] || die "placez-vous sur la branche main"
[ -z "$(git status --porcelain)" ] || die "des changements ne sont pas commités"
git pull --ff-only
gh release view "$tag" >/dev/null 2>&1 && die "la release $tag existe déjà"
grep -q "^## \[$version\]" CHANGELOG.md || die "section [$version] absente de CHANGELOG.md"

read -r -p "Publier $tag ? [o/N] " answer
[[ $answer =~ ^[oOyY]$ ]] || die "annulé"

# Date du jour dans le CHANGELOG
if grep -q "^## \[$version\] - non publiée" CHANGELOG.md; then
  sed -i "s/^## \[$version\] - non publiée/## [$version] - $(date +%F)/" CHANGELOG.md
  git commit -m "Release $tag" CHANGELOG.md
fi
git push origin main

# Attendre que GitHub Actions soit vert sur ce commit
sha=$(git rev-parse HEAD)
run=""
for _ in $(seq 1 30); do
  run=$(gh run list --workflow build.yml --commit "$sha" --limit 1 \
        --json databaseId --jq '.[0].databaseId // empty')
  [ -n "$run" ] && break
  sleep 5
done
[ -n "$run" ] || die "aucune exécution GitHub Actions trouvée pour ce commit"
gh run watch "$run" --exit-status || die "les tests ont échoué : gh run view $run --log-failed"

# Tag (réutilisé s'il pointe déjà sur ce commit)
if git rev-parse -q --verify "refs/tags/$tag" >/dev/null; then
  [ "$(git rev-list -n 1 "$tag")" = "$sha" ] || die "le tag $tag désigne un autre commit"
else
  git tag -a "$tag" -m "$tag"
fi
git push origin "$tag"

# Archive avec main.tex à la racine (utilisée par le lien Overleaf)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
git archive --format=zip -o "$tmp/ats-latex-cv-themes.zip" "$tag"
awk -v v="## [$version]" 'index($0, v) == 1 {on=1; next} /^## \[/ {on=0} on' \
  CHANGELOG.md > "$tmp/notes.md"
gh release create "$tag" "$tmp/ats-latex-cv-themes.zip" \
  --title "$tag" --notes-file "$tmp/notes.md" --verify-tag
echo "Release $tag publiée."
