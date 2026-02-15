# Guide de Setup Git pour Stock Breakout Finder

## 🔐 Prérequis Git

### 1. Installer Git
- **Windows**: Télécharger depuis https://git-scm.com/download/win
- **Mac**: `brew install git` ou télécharger depuis https://git-scm.com/download/mac
- **Linux**: `sudo apt install git` (Ubuntu/Debian) ou `sudo yum install git` (RedHat/CentOS)

### 2. Configurer Git (première fois)
```bash
git config --global user.name "Votre Nom"
git config --global user.email "votre.email@example.com"
```

### 3. Créer un compte GitHub
- Aller sur https://github.com
- Créer un compte gratuit si vous n'en avez pas

---

## 🚀 Méthode 1: Via GitHub (Interface Web) - RECOMMANDÉE

### Étape 1: Créer le repository sur GitHub
1. Connectez-vous sur https://github.com
2. Cliquez sur le `+` en haut à droite → "New repository"
3. Remplissez:
   - **Repository name**: `breakout-finder-stocks`
   - **Description**: "Multi-timeframe breakout scanner for US stocks"
   - **Public** ou **Private** (selon votre préférence)
   - ⚠️ **NE PAS** cocher "Add a README" (on a déjà le nôtre)
4. Cliquez sur "Create repository"

### Étape 2: Pousser le code depuis votre machine
```bash
cd breakout_finder_stocks
git init
git add .
git commit -m "Initial commit: Stock Breakout Finder v1.0"
git branch -M main
git remote add origin https://github.com/VOTRE_USERNAME/breakout-finder-stocks.git
git push -u origin main
```

Remplacez `VOTRE_USERNAME` par votre nom d'utilisateur GitHub.

### Étape 3: Authentification
GitHub va vous demander de vous authentifier. Vous avez 2 options:

#### Option A: Personal Access Token (PAT) - RECOMMANDÉE
1. Sur GitHub, allez dans **Settings** → **Developer settings** → **Personal access tokens** → **Tokens (classic)**
2. Cliquez "Generate new token (classic)"
3. Donnez un nom: "breakout-finder-stocks"
4. Cochez **repo** (full control)
5. Cliquez "Generate token"
6. **COPIEZ LE TOKEN** (vous ne le reverrez plus!)
7. Lors du `git push`, utilisez le token comme mot de passe

#### Option B: GitHub CLI
```bash
# Installer GitHub CLI
# Mac: brew install gh
# Windows: winget install --id GitHub.cli
# Linux: https://github.com/cli/cli/blob/trunk/docs/install_linux.md

gh auth login
# Suivez les instructions interactives
```

---

## 🔧 Méthode 2: Via SSH (Plus Technique)

### Étape 1: Générer une clé SSH
```bash
ssh-keygen -t ed25519 -C "votre.email@example.com"
# Appuyez sur Entrée 3 fois (utiliser les chemins par défaut)
```

### Étape 2: Ajouter la clé SSH à GitHub
```bash
# Afficher la clé publique
cat ~/.ssh/id_ed25519.pub
# Copiez le résultat
```

1. Sur GitHub: **Settings** → **SSH and GPG keys** → **New SSH key**
2. Collez la clé publique
3. Cliquez "Add SSH key"

### Étape 3: Pousser le code
```bash
cd breakout_finder_stocks
git init
git add .
git commit -m "Initial commit: Stock Breakout Finder v1.0"
git branch -M main
git remote add origin git@github.com:VOTRE_USERNAME/breakout-finder-stocks.git
git push -u origin main
```

---

## 📋 Vérifications Post-Setup

### 1. Vérifier que tout est sur GitHub
```bash
git remote -v
# Doit afficher:
# origin  https://github.com/VOTRE_USERNAME/breakout-finder-stocks.git (fetch)
# origin  https://github.com/VOTRE_USERNAME/breakout-finder-stocks.git (push)
```

### 2. Vérifier les fichiers
Allez sur `https://github.com/VOTRE_USERNAME/breakout-finder-stocks`
Vous devriez voir tous les fichiers:
- config.py
- providers.py
- indicators.py
- session_filters.py
- signals.py
- scanner.py
- main.py
- requirements.txt
- README.md
- .gitignore

---

## 🔄 Workflow Git au quotidien

### Ajouter/modifier du code
```bash
# 1. Modifier vos fichiers
# 2. Voir ce qui a changé
git status

# 3. Ajouter les changements
git add .

# 4. Commiter avec un message descriptif
git commit -m "feat: ajout support Alpaca API"

# 5. Pousser sur GitHub
git push
```

### Cloner le projet sur une autre machine
```bash
git clone https://github.com/VOTRE_USERNAME/breakout-finder-stocks.git
cd breakout-finder-stocks
pip install -r requirements.txt
python main.py
```

### Créer des branches (feature development)
```bash
# Créer une branche pour une nouvelle feature
git checkout -b feature/telegram-alerts

# Travailler sur la feature...
git add .
git commit -m "feat: ajout alertes Telegram"
git push -u origin feature/telegram-alerts

# Merger dans main (via Pull Request sur GitHub ou localement)
git checkout main
git merge feature/telegram-alerts
git push
```

---

## ❓ Résolution de problèmes

### Erreur: "remote origin already exists"
```bash
git remote remove origin
git remote add origin https://github.com/VOTRE_USERNAME/breakout-finder-stocks.git
```

### Erreur: "Authentication failed"
- Vérifiez que vous utilisez le bon token/mot de passe
- Sur Windows, vérifiez le Credential Manager
- Réessayez avec `gh auth login` (GitHub CLI)

### Erreur: "Permission denied (publickey)"
- Vérifiez que votre clé SSH est bien ajoutée sur GitHub
- Testez: `ssh -T git@github.com`

### Conflits de merge
```bash
# Annuler le merge et recommencer
git merge --abort

# Ou résoudre manuellement les conflits
# Éditez les fichiers marqués en conflit
git add .
git commit -m "fix: résolution conflits"
```

---

## 📚 Ressources utiles

- **Documentation Git**: https://git-scm.com/doc
- **GitHub Docs**: https://docs.github.com
- **Git Cheat Sheet**: https://education.github.com/git-cheat-sheet-education.pdf
- **GitHub Learning Lab**: https://lab.github.com/

---

## ✅ Checklist finale

- [ ] Git installé et configuré (user.name, user.email)
- [ ] Compte GitHub créé
- [ ] Repository créé sur GitHub
- [ ] Code poussé avec `git push`
- [ ] README.md visible sur GitHub
- [ ] .gitignore fonctionne (pas de __pycache__ sur GitHub)
- [ ] Authentification configurée (PAT ou SSH)
- [ ] Test de clone sur une autre machine

**Félicitations! Votre projet est maintenant sur Git! 🎉**
