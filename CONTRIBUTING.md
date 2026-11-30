# Guide de contribution

## 1. Branches
- Toute nouvelle branche est créée à partir de `develop` sous le format `feature/<num>-<nom>` (ou `fix/...`, `docs/...`, `chore/...`).
- Aucun push direct n'est autorisé sur `main` ou `develop`.

## 2. Conventional Commits
Chaque commit doit suivre le format : `<type>(<portée>): <description>`
Types autorisés : `feat:`, `fix:`, `docs:`, `chore:`, `ci:`, `test:`.

## 3. Hooks Git partagés
Active les hooks locaux dès la récupération du dépôt :
`git config core.hooksPath .githooks`

## 4. Pull Requests et relecture
- Toute modification passe par une Pull Request ciblant `develop`.
- Au moins **1 relecture et approbation** d'un membre de l'équipe est requise avant la fusion.
