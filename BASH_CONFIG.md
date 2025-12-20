# Configuration Bash pour un terminal pro

Guide pour configurer un terminal Bash comme celui-ci :

```
==============================================================
(mastering_git 3.12.3 main) ~/mastering_git
❯
```

---

## Anatomie du prompt

```
(mastering_git 3.12.3 main) ~/mastering_git
    │            │     │        │
    │            │     │        └── Répertoire courant
    │            │     └── Branche Git actuelle
    │            └── Version Python active
    └── Nom de l'environnement virtuel pyenv
```

---

## Pourquoi c'est une bonne pratique ?

### 1. Environnement virtuel visible
- **Évite les erreurs** : on sait toujours dans quel environnement on travaille
- **Pas de pollution** : chaque projet a ses propres dépendances
- **Reproductibilité** : même version Python pour toute l'équipe

### 2. Version Python affichée
- **Debugging facile** : savoir immédiatement quelle version est active
- **Compatibilité** : vérifier qu'on utilise la bonne version pour le projet

### 3. Branche Git visible
- **Sécurité** : on ne commit jamais sur `main` par accident
- **Contexte** : savoir sur quelle feature on travaille
- **Workflow** : rappel visuel de créer une branche avant de coder

### 4. Chemin courant
- **Orientation** : toujours savoir où on est dans l'arborescence
- **Évite les erreurs** : pas de `rm -rf` au mauvais endroit

---

## Installation

### Prérequis

1. **pyenv** - Gestionnaire de versions Python
2. **pyenv-virtualenv** - Plugin pour les environnements virtuels
3. **Git** - Contrôle de version

### Étape 1 : Installer pyenv

**macOS :**
```bash
brew install pyenv pyenv-virtualenv
```

**Ubuntu/Debian :**
```bash
# Dépendances
sudo apt update
sudo apt install -y make build-essential libssl-dev zlib1g-dev \
  libbz2-dev libreadline-dev libsqlite3-dev wget curl llvm \
  libncursesw5-dev xz-utils tk-dev libxml2-dev libxmlsec1-dev \
  libffi-dev liblzma-dev

# Installer pyenv
curl https://pyenv.run | bash
```

### Étape 2 : Configurer le shell

Ajouter à `~/.bashrc` (ou `~/.bash_profile` sur macOS) :

```bash
# ==============================================================
# PYENV
# ==============================================================
export PYENV_ROOT="$HOME/.pyenv"
export PATH="$PYENV_ROOT/bin:$PATH"

# Initialiser pyenv
if command -v pyenv 1>/dev/null 2>&1; then
  eval "$(pyenv init -)"
  eval "$(pyenv virtualenv-init -)"
fi

# ==============================================================
# PROMPT PERSONNALISÉ
# ==============================================================

# Couleurs
RED='\[\033[0;31m\]'
GREEN='\[\033[0;32m\]'
YELLOW='\[\033[0;33m\]'
BLUE='\[\033[0;34m\]'
PURPLE='\[\033[0;35m\]'
CYAN='\[\033[0;36m\]'
WHITE='\[\033[0;37m\]'
RESET='\[\033[0m\]'

# Fonction pour obtenir la branche Git
parse_git_branch() {
  git branch 2>/dev/null | grep '^*' | colrm 1 2
}

# Fonction pour obtenir l'environnement pyenv
parse_pyenv_env() {
  if [ -n "$PYENV_VERSION" ]; then
    echo "$PYENV_VERSION"
  elif [ -f ".python-version" ]; then
    cat .python-version
  else
    pyenv version-name 2>/dev/null
  fi
}

# Fonction pour obtenir la version Python
parse_python_version() {
  python --version 2>/dev/null | cut -d' ' -f2
}

# Construire le prompt
build_prompt() {
  local pyenv_env=$(parse_pyenv_env)
  local python_ver=$(parse_python_version)
  local git_branch=$(parse_git_branch)
  local current_dir=$(basename "$PWD")

  # Ligne de séparation
  echo -e "\033[0;36m==============================================================\033[0m"

  # Construire le prompt
  PS1=""

  # Environnement pyenv + version Python
  if [ -n "$pyenv_env" ] && [ "$pyenv_env" != "system" ]; then
    PS1+="${CYAN}(${pyenv_env} ${python_ver}"
  else
    PS1+="${CYAN}(system ${python_ver}"
  fi

  # Branche Git
  if [ -n "$git_branch" ]; then
    PS1+=" ${GREEN}${git_branch}"
  fi

  PS1+="${CYAN})${RESET} "

  # Répertoire courant
  PS1+="${BLUE}~/${current_dir}${RESET}"

  # Nouvelle ligne + symbole
  PS1+="\n${PURPLE}❯${RESET} "
}

# Exécuter avant chaque commande
PROMPT_COMMAND=build_prompt

# ==============================================================
# ALIASES UTILES
# ==============================================================

# Git
alias gs='git status'
alias ga='git add'
alias gc='git commit'
alias gp='git push'
alias gpl='git pull'
alias gco='git checkout'
alias gb='git branch'
alias glog='git log --oneline -10'
alias gdiff='git diff'

# Python
alias py='python'
alias pip='pip3'
alias pytest='python -m pytest'

# Navigation
alias ll='ls -la'
alias ..='cd ..'
alias ...='cd ../..'

# Sécurité
alias rm='rm -i'
alias mv='mv -i'
alias cp='cp -i'
```

### Étape 3 : Recharger la configuration

```bash
source ~/.bashrc
```

---

## Configuration pyenv pour le projet

```bash
# Installer Python 3.12
pyenv install 3.12

# Créer un environnement virtuel pour le projet
pyenv virtualenv 3.12 mastering_git

# Activer automatiquement dans ce dossier
cd ~/mastering_git
pyenv local mastering_git
```

Cela crée un fichier `.python-version` qui active automatiquement l'environnement quand on entre dans le dossier.

---

## Alternative : Oh My Bash

Pour une configuration plus complète et facile :

```bash
# Installer Oh My Bash
bash -c "$(curl -fsSL https://raw.githubusercontent.com/ohmybash/oh-my-bash/master/tools/install.sh)"
```

Thèmes recommandés dans `~/.bashrc` :
```bash
OSH_THEME="powerline"
# ou
OSH_THEME="agnoster"
```

---

## Alternative : Starship (recommandé)

[Starship](https://starship.rs/) est un prompt moderne, rapide et personnalisable.

### Installation

```bash
# macOS
brew install starship

# Ubuntu
curl -sS https://starship.rs/install.sh | sh
```

### Configuration

Ajouter à `~/.bashrc` :
```bash
eval "$(starship init bash)"
```

Créer `~/.config/starship.toml` :
```toml
# Format du prompt
format = """
[═══════════════════════════════════════════════════════════](cyan)
$python$git_branch$directory
$character"""

[python]
format = '[(${virtualenv} ${version})]($style) '
style = "cyan"

[git_branch]
format = '[$branch]($style) '
style = "green"

[directory]
format = '[$path]($style)'
style = "blue"
truncation_length = 2

[character]
success_symbol = "[❯](purple)"
error_symbol = "[❯](red)"
```

---

## Résumé des avantages

| Élément | Avantage |
|---------|----------|
| Environnement virtuel | Isolation des dépendances par projet |
| Version Python | Vérification immédiate de compatibilité |
| Branche Git | Évite les commits sur main par erreur |
| Chemin courant | Orientation dans l'arborescence |
| Ligne de séparation | Clarté entre les commandes |
| Symbole ❯ | Indication visuelle que le terminal attend |

---

## Checklist de configuration

- [ ] pyenv installé
- [ ] pyenv-virtualenv installé
- [ ] `~/.bashrc` configuré avec le prompt personnalisé
- [ ] Environnement virtuel créé pour le projet
- [ ] Fichier `.python-version` à la racine du projet
- [ ] Aliases Git configurés
