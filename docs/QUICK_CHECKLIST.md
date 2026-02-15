# ✅ CHECKLIST RAPIDE - Installation en 15 minutes

## 📦 AVANT DE COMMENCER

```bash
# Vérifications rapides (2 min)
python --version        # Doit être 3.10+
git --version          # Doit être installé
```

---

## 🚀 INSTALLATION EXPRESS

### 1️⃣ Télécharger le Projet (2 min)
```bash
cd ~/Desktop  # ou autre dossier
# Extraire le ZIP que j'ai fourni
cd breakout_finder_stocks
```

### 2️⃣ Environnement Virtuel (3 min)
```bash
# Windows
python -m venv venv
.\venv\Scripts\activate

# Mac/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3️⃣ Installer Dépendances (3 min)
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### 4️⃣ Tests de Validation (2 min)
```bash
python test_setup.py              # Doit afficher ✅ partout
python test_data_connection.py    # Doit télécharger des données
```

### 5️⃣ Premier Lancement (2 min)
```bash
streamlit run app.py
```

### 6️⃣ Premier Scan (3 min)
Dans le dashboard :
1. Tickers : `AAPL, MSFT, NVDA`
2. Short TF : `15m`
3. Long TF : `1d`
4. Cocher `RTH`
5. Cliquer `🔍 RUN SCAN`

---

## ✅ VALIDATION RAPIDE

### Tu dois voir :
- [ ] Dashboard s'ouvre dans le navigateur
- [ ] Aucune erreur dans le terminal
- [ ] Scan affiche des résultats OU "No candidates"
- [ ] Charts s'affichent quand tu sélectionnes un signal
- [ ] Onglet Backtesting accessible

### Si erreurs :
1. Vérifier que `(venv)` apparaît dans le terminal
2. Réinstaller : `pip install -r requirements.txt`
3. Voir IMPLEMENTATION.md section Troubleshooting

---

## 🎯 COMMANDES ESSENTIELLES

```bash
# Mode CLI (ligne de commande)
python main.py

# Mode Dashboard (interface web)
streamlit run app.py

# Tests
python test_setup.py
python test_data_connection.py

# Activer environnement virtuel
# Windows: .\venv\Scripts\activate
# Mac/Linux: source venv/bin/activate
```

---

## 📚 GUIDES DISPONIBLES

- **START HERE** : `IMPLEMENTATION.md` (guide complet étape par étape)
- **Quick Start** : `QUICKSTART.md` (3 minutes)
- **Frontend** : `FRONTEND_GUIDE.md` (dashboard + backtesting)
- **Git Setup** : `SETUP.md` (mise sur GitHub)
- **Data Access** : `DATA_ACCESS.md` (providers de données)

---

## 🆘 PROBLÈMES FRÉQUENTS

### "ModuleNotFoundError"
```bash
pip install -r requirements.txt
```

### "Address already in use"
```bash
# Changer le port
streamlit run app.py --server.port 8502
```

### Pas de signaux
- Normal si hors heures de marché US
- Essayer entre 15:30-22:00 (heure Paris)
- Ou réduire `min_break_pct` dans config.py

---

## ✅ PROJET VALIDÉ QUAND :

- [ ] Dashboard lance sans erreur
- [ ] Au moins 1 scan réussi
- [ ] Au moins 1 backtest fait
- [ ] Compris comment ajuster config.py
- [ ] Code sur GitHub (optionnel mais recommandé)

---

**Durée totale : ~15 minutes**

**Guide détaillé complet : IMPLEMENTATION.md**
