# 📦 Structure du Projet - Stock Breakout Finder

## 📂 Fichiers du Projet (17 fichiers)

### 🐍 Code Python Core (7 fichiers)
```
config.py               - Configuration centralisée (tickers, timeframes, sessions US)
providers.py            - Interface yfinance pour téléchargement données
indicators.py           - Indicateurs techniques (SMA, EMA, ATR, Donchian)
session_filters.py      - Filtres sessions US (premarket/RTH/afterhours)
signals.py              - Logique de détection des breakouts multi-TF
scanner.py              - Ranking et formatage des signaux
main.py                 - Point d'entrée principal
```

### 🧪 Tests & Validation (2 fichiers)
```
test_setup.py           - Validation environnement (imports, modules, config)
test_data_connection.py - Test connexion yfinance et téléchargement données
```

### 📚 Documentation (5 fichiers)
```
README.md               - Documentation technique complète
QUICKSTART.md           - Démarrage rapide (installation en 3 min)
SETUP.md                - Guide Git détaillé (PAT, SSH, workflows)
DATA_ACCESS.md          - Guide accès données (yfinance, Alpaca, Polygon, IBKR)
FILE_STRUCTURE.md       - Ce fichier (structure du projet)
```

### ⚙️ Configuration (3 fichiers)
```
requirements.txt        - Dépendances Python (yfinance, pandas, numpy)
.gitignore              - Exclusions Git (pycache, venv, .env, logs)
.env.example            - Template variables d'environnement (futures API keys)
LICENSE                 - Licence MIT
```

---

## 🎯 Workflow d'Utilisation

### 1️⃣ Installation Initiale
```bash
git clone https://github.com/VOTRE_USERNAME/breakout-finder-stocks.git
cd breakout-finder-stocks
pip install -r requirements.txt
```

### 2️⃣ Validation Environnement
```bash
python test_setup.py              # Vérifie imports et modules
python test_data_connection.py    # Teste connexion yfinance
```

### 3️⃣ Configuration (optionnel)
```bash
# Éditer config.py pour ajuster:
# - Liste des tickers
# - Timeframes (HTF/LTF)
# - Sessions US (premarket/RTH/afterhours)
# - Paramètres breakout
```

### 4️⃣ Exécution
```bash
python main.py
```

---

## 📊 Flux de Données

```
main.py
  ↓
YFinanceProvider (providers.py)
  ↓
fetch() → télécharge données multi-TF pour chaque ticker
  ↓
filter_us_sessions() (session_filters.py) → filtre RTH/premarket/afterhours
  ↓
compute_htf_bias() (signals.py) → détermine trend HTF (EMA 50/200)
  ↓
detect_ltf_breakout() (signals.py) → détecte breakouts Donchian + volume
  ↓
build_signals() → génère signaux LONG/SHORT
  ↓
rank() (scanner.py) → trie par score
  ↓
fmt() → formatte pour affichage
  ↓
OUTPUT: Liste signaux classés
```

---

## 🔧 Fichiers Modifiables vs Statiques

### ✏️ À Modifier Selon Tes Besoins
- `config.py` - Paramètres de trading
- `main.py` - Logique d'exécution (si ajout de features)
- `.env` - Clés API (futures migrations)

### 🔒 Ne Pas Modifier (Sauf Extension)
- `providers.py` - Structure provider
- `indicators.py` - Calculs techniques
- `session_filters.py` - Logique sessions
- `signals.py` - Détection breakouts
- `scanner.py` - Ranking et formatage

### 📖 Documentation (Mise à Jour Si Changements Majeurs)
- `README.md` - Si architecture change
- `QUICKSTART.md` - Si workflow change
- `DATA_ACCESS.md` - Si ajout providers

---

## 🚀 Extensions Futures (Suggérées)

### Phase 2 : Alertes
```
alerts.py               - Notifications Discord/Telegram
requirements.txt        - Ajouter: discord-webhook, python-telegram-bot
```

### Phase 3 : Backtesting
```
backtest.py             - Framework backtesting
performance.py          - Métriques (Sharpe, drawdown, win rate)
data/                   - Stockage historiques
```

### Phase 4 : Trading Automatique
```
broker_alpaca.py        - Intégration Alpaca
broker_ibkr.py          - Intégration Interactive Brokers
risk_manager.py         - Gestion risque (position sizing, stops)
```

### Phase 5 : Dashboard
```
dashboard.py            - Streamlit/Dash interface
requirements.txt        - Ajouter: streamlit ou dash
```

---

## 📝 Checklist Maintenance

### Quotidien
- [ ] Vérifier que yfinance fonctionne (pas de breaking changes)
- [ ] Monitorer logs d'erreurs
- [ ] Archiver signaux générés

### Hebdomadaire
- [ ] Analyser performance signaux générés
- [ ] Ajuster paramètres config.py si nécessaire
- [ ] Backup configuration

### Mensuel
- [ ] Mettre à jour dépendances (`pip install --upgrade -r requirements.txt`)
- [ ] Review backlog issues GitHub
- [ ] Documenter changements dans CHANGELOG.md (à créer)

---

## 🆘 Fichiers de Support

En cas de problème, consulte dans cet ordre:
1. `QUICKSTART.md` - Installation et premier lancement
2. `test_setup.py` - Diagnostic environnement
3. `test_data_connection.py` - Diagnostic connexion données
4. `DATA_ACCESS.md` - Problèmes de données
5. `SETUP.md` - Problèmes Git

---

## 📦 Commandes Git Essentielles

```bash
# Commiter changements
git add .
git commit -m "feat: description du changement"
git push

# Créer branche feature
git checkout -b feature/nom-feature

# Merger feature
git checkout main
git merge feature/nom-feature

# Voir historique
git log --oneline --graph
```

---

**Projet prêt pour production ! 🎉**
