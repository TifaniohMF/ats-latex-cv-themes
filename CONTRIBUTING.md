# Contribuer / Contributing

## Français

1. Ouvrez une issue pour décrire le problème ou l'idée.
2. Créez une branche, faites un changement ciblé.
3. Lancez `make test` : tous les PDF doivent être conformes.
4. Ouvrez une pull request.

Règles : une colonne, paquets CTAN standards, exemples entièrement fictifs, aucune donnée personnelle.

## English

Open an issue, branch, keep the change focused, run `make test`, then open a pull request.
Keep a single column, standard CTAN packages and fictional sample data only.

## Publier une version

Ajoutez la section `## [X.Y.Z] - non publiée` au CHANGELOG, commitez, puis :

```bash
bash scripts/release.sh X.Y.Z
```
