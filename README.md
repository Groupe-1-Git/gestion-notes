# gestion-notes

Petit outil en Python qui calcule les moyennes, les mentions et le classement d'une promotion à partir d'un fichier CSV (dépôt de départ du TP « Versionning avec Git et GitHub », Bachelor 3, KEYCE).

## Prérequis
* **Python 3.10+** et **Git** installés.

## Installation

### 1. Cloner le dépôt
```bash
git clone https://github.com/Groupe-1-Git/gestion-notes.git
cd gestion-notes
```

### 2. Créer l'environnement virtuel et installer les dépendances
* **Windows (PowerShell / Invite de commandes)** :
  ```powershell
  python -m venv .venv
  .venv\Scripts\activate
  pip install -e ".[dev]"
  ```
* **Windows (Git Bash)** :
  ```bash
  python -m venv .venv
  source .venv/Scripts/activate
  pip install -e ".[dev]"
  ```
* **macOS / Linux** :
  ```bash
  python3 -m venv .venv
  source .venv/bin/activate
  pip install -e ".[dev]"
  ```

### 3. Activer les hooks Git partagés
```bash
git config core.hooksPath .githooks
```

## Utilisation & Tests
* Afficher le classement : `python -m gestion_notes donnees/exemple.csv`
* Exporter en CSV : `python -m gestion_notes donnees/exemple.csv --export classement.csv`
* Lancer les tests : `pytest`
* Vérifier le style (Ruff) : `ruff check .`

## Organisation du dépôt
* `gestion_notes/` : Code source
* `tests/` : Tests unitaires `pytest`
* `donnees/` : Fichier de notes d'exemple (`exemple.csv`)
* `site/` & `outils/` : Modèle GitHub Pages et scripts d'initialisation
* Consultez `EQUIPE.md` et `CONTRIBUTING.md` pour les règles de contribution.

## Exemple de sortie
```text
\$ python -m gestion_notes donnees/exemple.csv
  1  Carine        17.00  Très bien   Admis
  2  Emmanuel      15.00  Bien        Admis
  3  Abena         13.00  Assez bien  Admis
  4  Bella         13.00  Assez bien  Admis
  5  Fanta         11.00  Passable    Admis
  6  Daouda         9.33  Ajourné     Ajourné
```

## Site du projet
* Documentation et notes de version en ligne : https://github.io

Site déployé : https://groupe-1-git.github.io/gestion-notes/
