# Mastering Git - Workshop

## Objectif

Workshop pratique de 1h30 à 2h pour maîtriser le workflow Git en équipe, les hooks et les GitHub Actions.

## Participants

- 4 personnes
- Niveau : débutant à intermédiaire en Git

---

## Programme

### Partie 1 : Workflow Git en équipe (30 min)

#### 1.1 Stratégie de branches (Git Flow simplifié)

```
main ────●────────●────────●────────●──── (production, protégée)
          \      /          \      /
           \    /            \    /
feature/A ──●──●              \  /
                    feature/B ──●──●
```

| Branche | Rôle | Durée de vie | Protection |
|---------|------|--------------|------------|
| `main` | Production stable | Permanente | Protégée (PR obligatoire) |
| `develop` | Intégration (optionnel) | Permanente | Semi-protégée |
| `feature/*` | Nouvelle fonctionnalité | Courte (jours) | Aucune |
| `fix/*` | Correction de bug | Très courte (heures/jours) | Aucune |
| `hotfix/*` | Correction urgente en prod | Très courte | Aucune |
| `release/*` | Préparation release | Courte | Aucune |

#### 1.2 Cycle de vie des branches

```
1. CRÉATION      2. DÉVELOPPEMENT     3. REVIEW        4. MERGE         5. SUPPRESSION
   git checkout     commits...          PR ouverte       Squash/Merge     Branche supprimée
   -b feature/x                         CI passe         dans main        automatiquement
```

**Règle d'or : Une branche mergée = une branche supprimée**

#### 1.3 Exercice pratique
Chaque participant :
1. Clone le repo
2. Crée une branche `feature/<prenom>-intro`
3. Ajoute un fichier `participants/<prenom>.md` avec une courte présentation
4. Commit et push
5. Ouvre une Pull Request vers `main`

**Commandes Git vs VS Code :**

| Action | Terminal | VS Code |
|--------|----------|---------|
| Cloner | `git clone <url>` | `Ctrl+Shift+P` → "Git: Clone" |
| Créer branche | `git checkout -b <nom>` | Clic sur branche (bas gauche) → "Create new branch" |
| Voir les changements | `git status` | Panneau "Source Control" (`Ctrl+Shift+G`) |
| Ajouter fichiers | `git add .` | Clic sur `+` à côté du fichier |
| Commit | `git commit -m "msg"` | Écrire le message + `Ctrl+Enter` |
| Push | `git push` | `...` → "Push" ou icône sync |
| Créer PR | `gh pr create` | Extension GitHub → "Create Pull Request" |

#### 1.4 Code Review
- Chacun review la PR d'un autre participant
- Approuve ou demande des modifications
- Merge après approbation

---

### Partie 2 : Git Hooks avec pre-commit (30 min)

#### 2.1 Qu'est-ce qu'un hook ?
- Scripts exécutés automatiquement à certaines étapes Git
- `pre-commit` : avant chaque commit (formatage, linting)
- `commit-msg` : validation du message de commit
- `pre-push` : avant chaque push

#### 2.2 Installation de pre-commit
```bash
pip install pre-commit
pre-commit install
pre-commit install --hook-type commit-msg
```

#### 2.3 Configuration
Créer le fichier `.pre-commit-config.yaml` :
```yaml
repos:
  # Hooks de base
  - repo: https://github.com/pre-commit/pre-commit-hooks
    rev: v4.5.0
    hooks:
      - id: trailing-whitespace
      - id: end-of-file-fixer
      - id: check-yaml
      - id: check-added-large-files

  # Formatage Python avec Black
  - repo: https://github.com/psf/black
    rev: 24.3.0
    hooks:
      - id: black

  # Linter Python avec Ruff
  - repo: https://github.com/astral-sh/ruff-pre-commit
    rev: v0.8.0
    hooks:
      - id: ruff
        args: [--fix]

  # Validation Conventional Commits
  - repo: https://github.com/compilerla/conventional-pre-commit
    rev: v3.1.0
    hooks:
      - id: conventional-pre-commit
        stages: [commit-msg]
```

#### 2.4 Conventional Commits
Format des messages de commit :
```
type(scope): description

# Types autorisés : feat, fix, docs, style, refactor, test, chore
```

Exemples :
- `feat(auth): add login page`
- `fix(api): handle null response`
- `docs(readme): update installation steps`

#### 2.5 Exercice pratique
1. Installer pre-commit : `pip install pre-commit`
2. Activer les hooks : `pre-commit install && pre-commit install --hook-type commit-msg`
3. Créer un fichier Python mal formaté
4. Tenter un commit avec un mauvais message → échec
5. Observer Black reformater le code automatiquement
6. Refaire le commit avec le bon format → succès

---

### Partie 3 : GitHub Actions (30-45 min)

#### 3.1 Concepts de base
- **Workflow** : fichier YAML définissant l'automatisation
- **Job** : ensemble de steps qui s'exécutent sur un runner
- **Step** : action individuelle
- **Trigger** : événement déclencheur (push, PR, etc.)

#### 3.2 Premier workflow : CI basique
Créer `.github/workflows/ci.yml` :
```yaml
name: CI

on:
  push:
    branches: [main, develop]
  pull_request:
    branches: [main]

jobs:
  lint-commits:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
        with:
          fetch-depth: 0

      - name: Check commit messages
        run: |
          echo "Vérification des messages de commit..."
          # Validation basique
          git log --oneline -10

  lint:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4

      - name: Setup Python
        uses: actions/setup-python@v5
        with:
          python-version: '3.12'

      - name: Install pre-commit
        run: pip install pre-commit

      - name: Run pre-commit
        run: pre-commit run --all-files

  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4

      - name: Setup Python
        uses: actions/setup-python@v5
        with:
          python-version: '3.12'

      - name: Install dependencies
        run: pip install -r requirements.txt

      - name: Run tests
        run: pytest -v
```

#### 3.3 Exercice pratique
1. Créer le workflow ensemble
2. Pousser sur une branche
3. Observer l'exécution dans l'onglet "Actions"
4. Créer une PR et voir le status check

#### 3.4 Bonus : Protection de branche
Configurer dans Settings > Branches :
- Require PR before merging
- Require status checks (CI)
- Require approvals (1 minimum)

---

### Partie 4 : Développement de features (30-45 min)

#### Contexte
Nous travaillons sur **TodoApp**, une application de gestion de tâches.
Le code de base existe, chaque participant implémente une feature.

#### Attribution des features

| Participant | Feature | Branche |
|-------------|---------|---------|
| Participant 1 | Priorités (HIGH/MEDIUM/LOW) | `feature/<prenom>-priority` |
| Participant 2 | Dates d'échéance | `feature/<prenom>-due-date` |
| Participant 3 | Tags | `feature/<prenom>-tags` |
| Participant 4 | Assignation | `feature/<prenom>-assignee` |

#### Instructions
Voir [FEATURES.md](FEATURES.md) pour les spécifications détaillées de chaque feature.

#### Workflow

| Étape | Terminal | VS Code |
|-------|----------|---------|
| 1. Créer branche | `git checkout -b feature/<prenom>-<feature>` | Clic branche → "Create new branch" |
| 2. Implémenter | Éditer `src/todo.py` et `tests/test_todo.py` | Éditer les fichiers |
| 3. Lancer tests | `pytest -v` | Terminal intégré ou extension Python |
| 4. Stage fichiers | `git add .` | Source Control → `+` sur chaque fichier |
| 5. Commit | `git commit -m "feat(todo): add ..."` | Écrire message → `Ctrl+Enter` |
| 6. Push | `git push -u origin <branche>` | `...` → "Push" |
| 7. Créer PR | Sur GitHub.com | Extension GitHub PR |

#### Code Review croisée
- Participant 1 review Participant 2
- Participant 2 review Participant 3
- Participant 3 review Participant 4
- Participant 4 review Participant 1

#### Gestion des conflits
Comme tout le monde modifie `src/todo.py`, des conflits vont apparaître !
C'est voulu : on apprend à les résoudre ensemble.

**Terminal :**
```bash
# Mettre à jour sa branche avec main
git fetch origin
git rebase origin/main

# Résoudre les conflits si nécessaire
# Puis continuer
git rebase --continue
```

**VS Code :**
1. `...` → "Pull, Push" → "Fetch"
2. `...` → "Branch" → "Rebase Branch..." → sélectionner `origin/main`
3. Les fichiers en conflit apparaissent en rouge
4. Cliquer sur le fichier → choisir "Accept Current", "Accept Incoming" ou "Accept Both"
5. Ou utiliser l'éditeur de merge intégré pour choisir ligne par ligne
6. Une fois résolu : Stage le fichier → `...` → "Commit" → "Continue Rebase"

---

## Gestion des branches (bonnes pratiques)

### Suppression des branches mergées

#### Configuration GitHub (automatique)
Dans les settings du repo : **Settings → General → Pull Requests**
- [x] Automatically delete head branches

Ainsi, après chaque merge, la branche est supprimée automatiquement sur GitHub.

#### Nettoyage local

**Terminal :**
```bash
# Supprimer une branche locale
git branch -d feature/ma-feature

# Supprimer une branche distante (si pas auto-delete)
git push origin --delete feature/ma-feature

# Nettoyer les références aux branches distantes supprimées
git fetch --prune

# Supprimer TOUTES les branches locales déjà mergées (sauf main)
git branch --merged main | grep -v "main" | xargs -n 1 git branch -d
```

**VS Code :**
1. Ouvrir la palette : `Ctrl+Shift+P`
2. "Git: Delete Branch..."
3. Sélectionner la branche à supprimer
4. Pour les branches distantes : `...` → "Remote" → "Prune origin"

### Conventions de nommage

```
<type>/<description-courte>

# Exemples
feature/user-authentication
feature/add-dark-mode
fix/login-button-crash
hotfix/security-patch
release/v1.2.0
```

| Préfixe | Usage |
|---------|-------|
| `feature/` | Nouvelle fonctionnalité |
| `fix/` | Correction de bug |
| `hotfix/` | Correction urgente en production |
| `release/` | Préparation d'une release |
| `refactor/` | Refactoring sans changement fonctionnel |
| `docs/` | Documentation uniquement |
| `test/` | Ajout/modification de tests |

### Workflow recommandé

```
┌─────────────────────────────────────────────────────────────────┐
│  1. Créer branche    →  feature/nouvelle-feature                │
│  2. Développer       →  commits avec conventional commits       │
│  3. Push             →  git push -u origin feature/...          │
│  4. Créer PR         →  vers main, assigner reviewers           │
│  5. CI passe         →  lint, tests, build                      │
│  6. Code review      →  approbation d'au moins 1 personne       │
│  7. Merge            →  Squash and merge (1 commit propre)      │
│  8. Suppression auto →  branche supprimée par GitHub            │
│  9. Nettoyage local  →  git fetch --prune && git branch -d ...  │
└─────────────────────────────────────────────────────────────────┘
```

### Types de merge

| Type | Quand l'utiliser | Résultat |
|------|------------------|----------|
| **Squash and merge** | Features, fixes (recommandé) | 1 seul commit propre dans main |
| **Rebase and merge** | Historique linéaire souhaité | Commits individuels rejoués |
| **Merge commit** | Conserver l'historique complet | Commit de merge créé |

**Recommandation** : Utiliser "Squash and merge" par défaut pour garder un historique propre.

---

## Ressources

- [Documentation Git](https://git-scm.com/doc)
- [Conventional Commits](https://www.conventionalcommits.org/)
- [pre-commit](https://pre-commit.com/)
- [Black](https://black.readthedocs.io/)
- [Ruff](https://docs.astral.sh/ruff/)
- [pytest](https://docs.pytest.org/)
- [GitHub Actions](https://docs.github.com/en/actions)

---

## Checklist de préparation

- [ ] Tous les participants ont Git installé
- [ ] Tous ont un compte GitHub avec accès au repo
- [ ] Python 3.8+ installé (via pyenv recommandé)
- [ ] VS Code avec extensions :
  - [ ] Python (Microsoft)
  - [ ] GitHub Pull Requests (GitHub)
  - [ ] GitLens (optionnel, mais très utile)

---

## Installation

### 1. Cloner le repo
```bash
git clone https://github.com/<org>/mastering_git.git
cd mastering_git
```

### 2. Créer l'environnement virtuel avec pyenv
```bash
# Installer Python 3.12 si nécessaire
pyenv install 3.12

# Créer et activer l'environnement virtuel
pyenv virtualenv 3.12 mastering_git
pyenv local mastering_git
```

### 3. Installer les dépendances
```bash
pip install -r requirements.txt
```

### 4. Activer les hooks pre-commit
```bash
pre-commit install
pre-commit install --hook-type commit-msg
```

### 5. Vérifier que tout fonctionne
```bash
pytest -v
```

---

## Structure du projet

```
mastering_git/
├── .github/
│   └── workflows/
│       └── ci.yml
├── .pre-commit-config.yaml
├── src/
│   ├── __init__.py
│   └── todo.py              # Application principale
├── tests/
│   ├── __init__.py
│   └── test_todo.py         # Tests
├── participants/
│   └── exemple.md
├── FEATURES.md              # Specs des features à implémenter
├── requirements.txt
├── pyproject.toml
└── README.md
```
