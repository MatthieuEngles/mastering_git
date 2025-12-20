# Mastering Git

Workshop Git pour équipes Data Engineering.

## Quick Start

```bash
# Clone
git clone https://github.com/<org>/mastering_git.git && cd mastering_git

# Setup
pyenv virtualenv 3.12 mastering_git && pyenv local mastering_git
pip install -r requirements.txt
pre-commit install && pre-commit install --hook-type commit-msg

# Vérifier
pytest -v
```

## Contenu

| Fichier | Description |
|---------|-------------|
| [MASTERING_GIT_WORKSHOP.md](MASTERING_GIT_WORKSHOP.md) | Programme du workshop (1h30-2h) |
| [FEATURES.md](FEATURES.md) | Features à implémenter par participant |
| [MASTERING_GIT_PRO.md](MASTERING_GIT_PRO.md) | Bonnes pratiques avancées |
| [BASH_CONFIG.md](BASH_CONFIG.md) | Configuration terminal pro |

## Stack

- **Python 3.12** + pyenv
- **pre-commit** : Black, Ruff, Conventional Commits
- **pytest** : Tests
- **GitHub Actions** : CI/CD

## Workflow

```
feature branch → commit → push → PR → review → merge → delete branch
```
