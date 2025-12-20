# Postmortem - Mastering Git Workshop

## Sessions

### 2025-12-20 - Création du workshop Git pour équipe Data Engineering

**Contexte:**
Workshop de 1h30-2h pour 4 personnes (Matthieu + 3 collègues) pour maîtriser Git en équipe, les hooks et GitHub Actions.

**Réalisations:**
- Structure complète du workshop avec 4 parties (branches, hooks, CI, features)
- Application TodoList comme cas d'usage avec 4 features à implémenter par les participants
- Configuration pre-commit (Black, Ruff, Conventional Commits)
- GitHub Actions CI (lint, test)
- Documentation complète :
  - `README.md` : présentation succincte
  - `MASTERING_GIT_WORKSHOP.md` : programme détaillé du workshop
  - `FEATURES.md` : specs des 4 features à implémenter
  - `MASTERING_GIT_PRO.md` : bonnes pratiques avancées (secrets, .gitignore, CODEOWNERS, templates)
  - `BASH_CONFIG.md` : configuration terminal pro avec pyenv

**Problèmes rencontrés et solutions:**
| Problème | Solution |
|----------|----------|
| Husky (Node.js) non souhaité | Passage à pre-commit (Python) |
| Workshop trop simple | Ajout cas d'usage TodoApp avec 4 features |
| Manque d'équivalents VS Code | Ajout tableaux Terminal vs VS Code |
| Erreur locale WSL `LC_ALL` | `sudo locale-gen en_US.UTF-8` + export dans ~/.bashrc |
| Ruff modifie fichiers au commit | Normal : re-add + re-commit |
| Message commit rejeté | Utiliser format Conventional Commits : `type: description` |
| "Unstaged files detected" | pre-commit a modifié des fichiers → re-add + re-commit |

**Décisions techniques:**
- **pre-commit** plutôt que Husky → stack 100% Python, pas de Node.js
- **Ruff** plutôt que Flake8 → plus rapide, remplace plusieurs outils
- **Squash and merge** recommandé → historique propre
- **Conventional Commits** → messages standardisés, changelog auto possible
- **pyenv + virtualenv** → isolation parfaite par projet

**Fichiers créés:**
```
mastering_git/
├── .github/
│   ├── CODEOWNERS
│   ├── pull_request_template.md
│   ├── ISSUE_TEMPLATE/
│   │   ├── bug_report.md
│   │   └── feature_request.md
│   └── workflows/ci.yml
├── src/
│   ├── __init__.py
│   └── todo.py
├── tests/
│   ├── __init__.py
│   └── test_todo.py
├── participants/
│   ├── exemple.md
│   └── matthieu.md
├── .env.example
├── .gitignore (enrichi Data Eng)
├── .pre-commit-config.yaml
├── pyproject.toml
├── requirements.txt
├── README.md
├── FEATURES.md
├── MASTERING_GIT_WORKSHOP.md
├── MASTERING_GIT_PRO.md
└── BASH_CONFIG.md
```

---

## Apprentissages clés

- pre-commit auto-corrige les fichiers → premier commit échoue, second passe
- WSL nécessite configuration locale UTF-8 explicite
- Tout le monde modifiant le même fichier = conflits garantis (bon pour apprendre)
- VS Code a des équivalents pour presque toutes les commandes Git
- **Conventional Commits obligatoires** : le hook rejette les messages non conformes
  - Format : `type(scope): description`
  - Types : `feat`, `fix`, `docs`, `style`, `refactor`, `test`, `chore`

---

## Pièges à éviter

- Ne jamais commit de secrets (.env, credentials.json, *.pem)
- Ne pas oublier `git add .` après que pre-commit modifie des fichiers
- Configurer `LC_ALL` et `LANG` dans WSL avant d'utiliser Git
- Toujours créer une branche AVANT de coder (pas sur main)
- **Message de commit rejeté** → vérifier le format Conventional Commits
  - Mauvais : `ajout git_pro et bash`
  - Bon : `docs: add pro guide and bash configuration`

---

## Patterns qui fonctionnent

- **Tableaux Terminal vs VS Code** : très utile pour les débutants
- **Features assignées** : chaque participant a sa feature, évite les blocages
- **Conflits volontaires** : tout le monde sur le même fichier = apprentissage du merge
- **pre-commit + CI** : double vérification (local + remote)
- **Squash and merge** : 1 commit propre par feature

---

## TODO / Dette technique

- [ ] Ajouter detect-secrets dans pre-commit config
- [ ] Configurer branch protection rules sur GitHub après push initial
- [ ] Activer "Automatically delete head branches" dans settings GitHub
- [ ] Tester le workshop en conditions réelles avec l'équipe
- [ ] Ajouter section troubleshooting si nouveaux problèmes découverts
