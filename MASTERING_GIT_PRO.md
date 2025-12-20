# Mastering Git Pro - Bonnes pratiques Data Engineering

Guide avancé pour une gestion Git professionnelle en équipe Data Engineering.

---

## 1. Protection des secrets

### Ne JAMAIS commit de secrets

```
# Exemples de fichiers à NE JAMAIS commit
.env
.env.local
.env.production
credentials.json
service-account.json
*.pem
*.key
id_rsa
.aws/credentials
.gcp/credentials
```

### Détection automatique avec pre-commit

Ajouter dans `.pre-commit-config.yaml` :

```yaml
  # Détection de secrets
  - repo: https://github.com/Yelp/detect-secrets
    rev: v1.4.0
    hooks:
      - id: detect-secrets
        args: ['--baseline', '.secrets.baseline']
```

Initialiser la baseline :
```bash
detect-secrets scan > .secrets.baseline
```

### Variables d'environnement

```python
# MAUVAIS - Ne jamais faire ça
API_KEY = "sk-1234567890abcdef"

# BON - Utiliser les variables d'environnement
import os
API_KEY = os.environ.get("API_KEY")

# ENCORE MIEUX - Avec validation
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    api_key: str
    database_url: str

    class Config:
        env_file = ".env"
```

---

## 2. Fichier .gitignore complet pour Data Engineering

```gitignore
# =========================
# Python
# =========================
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg

# =========================
# Environnements virtuels
# =========================
.env
.venv
env/
venv/
ENV/
.python-version

# =========================
# IDE
# =========================
.idea/
.vscode/
*.swp
*.swo
*~
.project
.pydevproject
.settings/

# =========================
# Tests & Coverage
# =========================
.pytest_cache/
.coverage
htmlcov/
.tox/
.nox/
coverage.xml
*.cover
.hypothesis/

# =========================
# Jupyter Notebooks
# =========================
.ipynb_checkpoints/
*.ipynb_checkpoints/

# =========================
# Data (NE JAMAIS VERSIONNER)
# =========================
*.csv
*.parquet
*.json
!package.json
!tsconfig.json
*.xlsx
*.xls
*.pickle
*.pkl
*.h5
*.hdf5
*.feather
*.arrow
data/
raw_data/
processed_data/
output/
exports/

# =========================
# Secrets & Credentials
# =========================
.env
.env.*
!.env.example
*.pem
*.key
*.crt
credentials.json
service-account*.json
secrets/
.secrets.baseline

# =========================
# Cloud providers
# =========================
.aws/
.gcp/
.azure/

# =========================
# Logs
# =========================
*.log
logs/
*.log.*

# =========================
# OS
# =========================
.DS_Store
Thumbs.db

# =========================
# Docker
# =========================
.docker/

# =========================
# Terraform
# =========================
.terraform/
*.tfstate
*.tfstate.*
*.tfvars

# =========================
# dbt
# =========================
target/
dbt_packages/
logs/

# =========================
# Airflow
# =========================
airflow.db
airflow.cfg
webserver_config.py
```

---

## 3. Git LFS pour les gros fichiers

### Installation

```bash
# macOS
brew install git-lfs

# Ubuntu
sudo apt install git-lfs

# Initialiser dans le repo
git lfs install
```

### Configuration pour Data Engineering

```bash
# Tracker les fichiers volumineux
git lfs track "*.parquet"
git lfs track "*.pkl"
git lfs track "*.h5"
git lfs track "*.model"
git lfs track "data/models/*"

# Ne pas oublier de commit .gitattributes
git add .gitattributes
git commit -m "chore: configure git lfs for large files"
```

Fichier `.gitattributes` généré :
```
*.parquet filter=lfs diff=lfs merge=lfs -text
*.pkl filter=lfs diff=lfs merge=lfs -text
*.h5 filter=lfs diff=lfs merge=lfs -text
*.model filter=lfs diff=lfs merge=lfs -text
data/models/* filter=lfs diff=lfs merge=lfs -text
```

### Bonnes pratiques Data Engineering

| Type de fichier | Recommandation |
|-----------------|----------------|
| Code source | Git normal |
| Config (< 1MB) | Git normal |
| Modèles ML (> 100MB) | Git LFS ou stockage externe (S3, GCS) |
| Données brutes | NE PAS versionner, utiliser un data lake |
| Données de test (< 10MB) | Git normal dans `tests/fixtures/` |

---

## 4. Versioning sémantique (SemVer)

### Format

```
v<MAJOR>.<MINOR>.<PATCH>

MAJOR : changements incompatibles (breaking changes)
MINOR : nouvelles fonctionnalités rétrocompatibles
PATCH : corrections de bugs rétrocompatibles
```

### Exemples

```
v1.0.0 → v1.0.1  # Bug fix
v1.0.1 → v1.1.0  # Nouvelle feature
v1.1.0 → v2.0.0  # Breaking change
```

### Créer un tag

**Terminal :**
```bash
# Créer un tag annoté
git tag -a v1.0.0 -m "Release v1.0.0: Initial release"

# Pousser le tag
git push origin v1.0.0

# Pousser tous les tags
git push origin --tags

# Lister les tags
git tag -l

# Supprimer un tag local
git tag -d v1.0.0

# Supprimer un tag distant
git push origin --delete v1.0.0
```

**VS Code :**
1. `Ctrl+Shift+P` → "Git: Create Tag"
2. Entrer le nom du tag (ex: `v1.0.0`)
3. `...` → "Push" → "Push Tags"

### GitHub Releases

1. Aller dans l'onglet "Releases"
2. "Draft a new release"
3. Choisir le tag
4. Rédiger les release notes
5. Publier

---

## 5. CODEOWNERS

Fichier `.github/CODEOWNERS` pour auto-assigner les reviewers :

```
# Syntaxe : <pattern> <@user ou @team>

# Owners par défaut pour tout le repo
* @matthieu

# Data pipelines
/pipelines/ @data-team
/dags/ @data-team

# Infrastructure
/terraform/ @infra-team
/docker/ @infra-team

# ML Models
/models/ @ml-team
/notebooks/ @ml-team

# Documentation
*.md @matthieu
/docs/ @matthieu

# CI/CD
/.github/ @devops-team
.pre-commit-config.yaml @devops-team

# Fichiers critiques - require senior review
/src/core/ @senior-devs
pyproject.toml @senior-devs
requirements.txt @senior-devs
```

### Activer CODEOWNERS

Dans GitHub : **Settings → Branches → Branch protection rules → main**
- [x] Require review from Code Owners

---

## 6. Templates GitHub

### Template de Pull Request

Créer `.github/pull_request_template.md` :

```markdown
## Description

<!-- Décrivez brièvement les changements -->

## Type de changement

- [ ] Bug fix
- [ ] Nouvelle feature
- [ ] Breaking change
- [ ] Refactoring
- [ ] Documentation
- [ ] CI/CD

## Checklist

- [ ] Mon code suit les conventions du projet
- [ ] J'ai ajouté des tests
- [ ] Les tests passent localement
- [ ] J'ai mis à jour la documentation si nécessaire
- [ ] J'ai vérifié qu'il n'y a pas de secrets dans le code

## Tests effectués

<!-- Comment avez-vous testé ces changements ? -->

## Screenshots (si applicable)

<!-- Ajoutez des captures d'écran si pertinent -->

## Notes pour les reviewers

<!-- Informations utiles pour la review -->
```

### Template d'Issue

Créer `.github/ISSUE_TEMPLATE/bug_report.md` :

```markdown
---
name: Bug Report
about: Signaler un bug
title: '[BUG] '
labels: bug
assignees: ''
---

## Description du bug

<!-- Description claire et concise -->

## Étapes pour reproduire

1. Aller sur '...'
2. Cliquer sur '...'
3. Voir l'erreur

## Comportement attendu

<!-- Ce qui devrait se passer -->

## Comportement actuel

<!-- Ce qui se passe réellement -->

## Environnement

- OS: [ex: Ubuntu 22.04]
- Python: [ex: 3.12]
- Version: [ex: v1.2.0]

## Logs / Screenshots

<!-- Ajoutez les logs d'erreur ou captures d'écran -->
```

Créer `.github/ISSUE_TEMPLATE/feature_request.md` :

```markdown
---
name: Feature Request
about: Proposer une nouvelle fonctionnalité
title: '[FEATURE] '
labels: enhancement
assignees: ''
---

## Problème

<!-- Quel problème cette feature résout-elle ? -->

## Solution proposée

<!-- Décrivez la solution souhaitée -->

## Alternatives considérées

<!-- Autres solutions envisagées -->

## Contexte additionnel

<!-- Informations supplémentaires -->
```

---

## 7. Branch Protection Rules

### Configuration recommandée pour `main`

Dans GitHub : **Settings → Branches → Add rule**

```
Branch name pattern: main

✅ Require a pull request before merging
   ✅ Require approvals: 1
   ✅ Dismiss stale pull request approvals when new commits are pushed
   ✅ Require review from Code Owners

✅ Require status checks to pass before merging
   ✅ Require branches to be up to date before merging
   Status checks:
   - lint
   - test
   - lint-commits

✅ Require conversation resolution before merging

✅ Do not allow bypassing the above settings

❌ Allow force pushes (JAMAIS sur main!)
❌ Allow deletions (JAMAIS sur main!)
```

### Configuration pour `develop` (si utilisée)

```
Branch name pattern: develop

✅ Require a pull request before merging
   ✅ Require approvals: 1

✅ Require status checks to pass before merging
   - lint
   - test

❌ Require review from Code Owners (optionnel)
```

---

## 8. GitHub Actions avancées pour Data Engineering

### Workflow CI complet

```yaml
name: CI

on:
  push:
    branches: [main, develop]
  pull_request:
    branches: [main]

env:
  PYTHON_VERSION: '3.12'

jobs:
  lint:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4

      - name: Setup Python
        uses: actions/setup-python@v5
        with:
          python-version: ${{ env.PYTHON_VERSION }}

      - name: Cache pre-commit
        uses: actions/cache@v4
        with:
          path: ~/.cache/pre-commit
          key: pre-commit-${{ hashFiles('.pre-commit-config.yaml') }}

      - name: Run pre-commit
        run: |
          pip install pre-commit
          pre-commit run --all-files

  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4

      - name: Setup Python
        uses: actions/setup-python@v5
        with:
          python-version: ${{ env.PYTHON_VERSION }}

      - name: Cache pip
        uses: actions/cache@v4
        with:
          path: ~/.cache/pip
          key: pip-${{ hashFiles('requirements.txt') }}

      - name: Install dependencies
        run: pip install -r requirements.txt

      - name: Run tests with coverage
        run: pytest -v --cov=src --cov-report=xml

      - name: Upload coverage
        uses: codecov/codecov-action@v4
        with:
          files: coverage.xml

  security:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4

      - name: Run security scan
        uses: pyupio/safety@v1
        with:
          api-key: ${{ secrets.SAFETY_API_KEY }}

  # Job pour les releases uniquement
  release:
    if: startsWith(github.ref, 'refs/tags/v')
    needs: [lint, test, security]
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4

      - name: Create GitHub Release
        uses: softprops/action-gh-release@v1
        with:
          generate_release_notes: true
```

---

## 9. Commandes Git avancées utiles

### Recherche et debug

```bash
# Trouver qui a modifié une ligne
git blame src/todo.py

# Rechercher dans l'historique
git log -S "fonction_recherchee" --oneline

# Voir l'historique d'un fichier
git log --follow -p -- src/todo.py

# Trouver un commit qui a introduit un bug
git bisect start
git bisect bad HEAD
git bisect good v1.0.0
# Git va chercher le commit problématique
```

### Nettoyage

```bash
# Voir ce qui serait supprimé
git clean -n -d

# Supprimer fichiers non trackés
git clean -f -d

# Reset complet (ATTENTION: perd les changements)
git reset --hard HEAD
git clean -f -d
```

### Réécriture d'historique (avant push uniquement!)

```bash
# Modifier le dernier commit
git commit --amend -m "nouveau message"

# Squash des 3 derniers commits
git rebase -i HEAD~3

# Cherry-pick un commit d'une autre branche
git cherry-pick <commit-hash>
```

---

## 10. Checklist avant chaque PR

```
□ Code formaté (Black)
□ Pas d'erreurs de linting (Ruff)
□ Tests ajoutés/mis à jour
□ Tests passent localement
□ Pas de secrets dans le code
□ .gitignore à jour si nouveaux types de fichiers
□ Documentation mise à jour si nécessaire
□ Message de commit conventionnel
□ Branche à jour avec main (rebase)
□ PR template rempli
```

---

## Résumé des fichiers à créer

```
.github/
├── CODEOWNERS
├── pull_request_template.md
├── ISSUE_TEMPLATE/
│   ├── bug_report.md
│   └── feature_request.md
└── workflows/
    └── ci.yml

.gitignore
.gitattributes (si Git LFS)
.secrets.baseline (si detect-secrets)
```
