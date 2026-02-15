# 📂 ARBORESCENCE DU PROJET - Structure Professionnelle

## 🌲 Vue d'Ensemble

```
breakout_finder_stocks/
│
├── 📂 .vscode/                    # Configuration VS Code
│   ├── settings.json              # Paramètres éditeur (formatage, linting)
│   ├── launch.json                # Configurations de debug (F5)
│   └── extensions.json            # Extensions recommandées
│
├── 📂 src/                        # Code source (modules core)
│   ├── __init__.py                # Package initialization
│   ├── config.py                  # Configuration globale
│   ├── providers.py               # Fournisseur de données (yfinance)
│   ├── indicators.py              # Indicateurs techniques
│   ├── session_filters.py         # Filtres sessions US
│   ├── signals.py                 # Logique détection breakouts
│   ├── scanner.py                 # Ranking et formatage
│   └── backtest.py                # Framework backtesting
│
├── 📂 tests/                      # Suite de tests
│   ├── __init__.py                # Package initialization
│   ├── test_setup.py              # Validation environnement
│   └── test_data_connection.py    # Tests connexion données
│
├── 📂 docs/                       # Documentation complète
│   ├── README.md                  # Documentation technique
│   ├── IMPLEMENTATION.md          # Guide setup complet (18 pages)
│   ├── QUICK_CHECKLIST.md         # Installation 15 minutes
│   ├── FRONTEND_GUIDE.md          # Guide dashboard + backtesting
│   ├── DATA_ACCESS.md             # Providers de données
│   ├── SETUP.md                   # Configuration Git
│   ├── FILE_STRUCTURE.md          # Architecture projet
│   └── LICENSE                    # Licence MIT
│
├── 📄 main.py                     # Point d'entrée CLI
├── 📄 app.py                      # Point d'entrée Dashboard
├── 📄 requirements.txt            # Dépendances Python
├── 📄 .gitignore                  # Exclusions Git
├── 📄 .env.example                # Template variables environnement
├── 📄 README.md                   # README principal (GitHub)
├── 📄 CONTRIBUTING.md             # Guidelines contribution
└── 📄 CHANGELOG.md                # Historique versions
```

---

## 📋 Description Détaillée

### 🔧 `.vscode/` - Configuration VS Code

**Objectif** : Configuration optimale pour développement dans VS Code

#### `settings.json`
```json
{
    "python.defaultInterpreterPath": "${workspaceFolder}/venv/bin/python",
    "python.formatting.provider": "black",
    "editor.formatOnSave": true,
    ...
}
```
- Interpréteur Python virtuel
- Formatage automatique (Black)
- Linting (Flake8)
- Règles d'édition (88 chars)

#### `launch.json`
```json
{
    "configurations": [
        {
            "name": "Python: Scanner CLI",
            "program": "main.py",
            ...
        },
        ...
    ]
}
```
- Debug CLI (main.py)
- Debug Dashboard (app.py)
- Debug Tests

#### `extensions.json`
```json
{
    "recommendations": [
        "ms-python.python",
        "eamodio.gitlens",
        ...
    ]
}
```
- Extensions Python recommandées
- Git tools
- Markdown support

---

### 🐍 `src/` - Code Source

**Objectif** : Modules core du scanner

| Fichier | Lignes | Description |
|---------|--------|-------------|
| `__init__.py` | 7 | Init package (version, author, license) |
| `config.py` | 120 | Configuration centralisée (tickers, TF, params) |
| `providers.py` | 95 | Interface yfinance (téléchargement + normalisation) |
| `indicators.py` | 30 | SMA, EMA, ATR, Donchian |
| `session_filters.py` | 80 | Filtres sessions US (RTH/premarket/afterhours) |
| `signals.py` | 200 | Détection breakouts (HTF bias + LTF triggers) |
| `scanner.py` | 20 | Ranking signaux + formatage |
| `backtest.py` | 350 | Framework backtesting complet |

**Structure imports** :
```python
# Dans main.py ou app.py
from src.config import StockBreakoutConfig
from src.providers import YFinanceProvider
from src.signals import build_signals
```

---

### 🧪 `tests/` - Tests

**Objectif** : Validation environnement et fonctionnalités

| Fichier | Description | Durée |
|---------|-------------|-------|
| `test_setup.py` | Vérifie imports, modules, config | 2 sec |
| `test_data_connection.py` | Teste connexion yfinance + download | 10 sec |

**Usage** :
```bash
python tests/test_setup.py              # Validation environnement
python tests/test_data_connection.py    # Test données
```

---

### 📚 `docs/` - Documentation

**Objectif** : Documentation exhaustive (70+ pages)

| Document | Pages | Public | Durée lecture |
|----------|-------|--------|---------------|
| `README.md` | 5 | Technique | 10 min |
| `IMPLEMENTATION.md` | 18 | Setup | 30 min |
| `QUICK_CHECKLIST.md` | 2 | Quick start | 5 min |
| `FRONTEND_GUIDE.md` | 15 | Utilisateur | 20 min |
| `DATA_ACCESS.md` | 12 | Config avancée | 15 min |
| `SETUP.md` | 10 | Git | 15 min |
| `FILE_STRUCTURE.md` | 8 | Architecture | 10 min |

**Ordre de lecture recommandé** :
1. `QUICK_CHECKLIST.md` (installation express)
2. `IMPLEMENTATION.md` (guide complet)
3. `FRONTEND_GUIDE.md` (utilisation dashboard)
4. Autres selon besoins

---

### 📄 Fichiers Racine

#### `main.py` (CLI)
```python
from src.config import StockBreakoutConfig
from src.providers import YFinanceProvider
from src.signals import build_signals
from src.scanner import rank, fmt

def run():
    # Scanner en ligne de commande
    ...
```

**Usage** : `python main.py`

#### `app.py` (Dashboard)
```python
import streamlit as st
from src.config import StockBreakoutConfig
from src.backtest import run_backtest

# Dashboard Streamlit avec 2 tabs
# Tab 1: Scanner
# Tab 2: Backtesting
```

**Usage** : `streamlit run app.py`

#### `requirements.txt`
```
yfinance>=0.2.40
pandas>=2.0.0
numpy>=1.24.0
streamlit>=1.28.0
plotly>=5.18.0
```

#### `.gitignore`
```
__pycache__/
*.pyc
venv/
.env
*.log
data/
```

#### `.env.example`
```bash
# Template pour futures API keys
ALPACA_API_KEY=your_key_here
POLYGON_API_KEY=your_key_here
```

#### `README.md`
- Vue d'ensemble projet
- Quick start
- Structure
- Features
- Documentation links

#### `CONTRIBUTING.md`
- Guidelines contribution
- Code style
- PR process
- Testing requirements

#### `CHANGELOG.md`
- Version 1.0.0 (initial release)
- Features listées
- Roadmap futures versions

---

## 🎯 Workflow de Développement

### 1️⃣ Premier Lancement
```bash
# Clone ou extraire projet
cd breakout_finder_stocks

# Environnement virtuel
python -m venv venv
source venv/bin/activate

# Dépendances
pip install -r requirements.txt

# Tests
python tests/test_setup.py
```

### 2️⃣ Ouvrir dans VS Code
```bash
code .
```

VS Code détectera automatiquement :
- Configuration Python (`.vscode/settings.json`)
- Debug configs (`.vscode/launch.json`)
- Extensions à installer (`.vscode/extensions.json`)

### 3️⃣ Debug
- **F5** → Choisir configuration
- **Python: Scanner CLI** → Lance main.py
- **Python: Streamlit Dashboard** → Lance app.py
- **Python: Test Setup** → Lance tests

### 4️⃣ Développement
```bash
# Éditer fichiers dans src/
# Ex: src/config.py pour ajuster paramètres

# Tester changements
python main.py
streamlit run app.py
```

### 5️⃣ Git Workflow
```bash
git add .
git commit -m "feat: add new indicator"
git push origin main
```

---

## 📦 Pour Nouvelle Installation

### Option A : Cloner depuis GitHub
```bash
git clone https://github.com/YOUR_USERNAME/breakout-finder-stocks.git
cd breakout-finder-stocks
```

### Option B : Extraire ZIP
```bash
# Extraire breakout_finder_stocks.zip
cd breakout_finder_stocks
```

### Puis :
```bash
# Environnement
python -m venv venv
source venv/bin/activate  # Windows: .\venv\Scripts\activate

# Installation
pip install -r requirements.txt

# Validation
python tests/test_setup.py

# Lancer
streamlit run app.py
```

---

## ✅ Avantages de Cette Structure

### 🎯 Organisation
- Séparation claire : core (`src/`), tests, docs
- Facile à naviguer
- Scalable (ajout features simple)

### 🛠️ VS Code Optimisé
- Auto-completion
- Debugging intégré
- Formatage automatique
- Linting

### 📚 Documentation Complète
- 70+ pages de guides
- Couvre tous les aspects
- Workflows détaillés

### 🧪 Testabilité
- Tests séparés
- Validation rapide
- CI/CD ready

### 🔄 Git-Friendly
- .gitignore propre
- Structure standard
- PR workflow documenté

### 🚀 Production-Ready
- Code organisé
- Documentation exhaustive
- Maintenance facile

---

## 🎓 Pour Contribuer

1. Fork le repo
2. Clone ton fork
3. Crée branche : `git checkout -b feature/new-feature`
4. Édite fichiers dans `src/`
5. Teste : `python tests/test_setup.py`
6. Commit : `git commit -m "feat: description"`
7. Push : `git push origin feature/new-feature`
8. Open PR sur GitHub

Voir `CONTRIBUTING.md` pour détails.

---

**Structure professionnelle validée pour VS Code et Git ! 🎉**
