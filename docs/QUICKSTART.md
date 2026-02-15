# 🚀 Quick Start - Stock Breakout Finder

## Installation en 3 minutes

### 1️⃣ Télécharger le projet
```bash
# Si vous avez Git installé:
git clone https://github.com/VOTRE_USERNAME/breakout-finder-stocks.git
cd breakout-finder-stocks

# OU téléchargez le ZIP depuis GitHub et extrayez-le
```

### 2️⃣ Installer les dépendances
```bash
pip install -r requirements.txt
```

### 3️⃣ Tester la connexion aux données (optionnel mais recommandé)
```bash
python test_data_connection.py
```

### 4️⃣ Lancer le scanner
```bash
python main.py
```

---

## 🎛️ Configuration rapide

### Changer les actions scannées
Éditez `config.py` ligne 8:
```python
tickers: List[str] = field(default_factory=lambda: [
    "AAPL", "MSFT", "NVDA", "TSLA", "AMZN", "META", "GOOGL",
    "AMD", "NFLX", "COST"  # Ajoutez vos actions ici
])
```

### Activer le premarket/after-hours
Éditez `config.py` lignes 33-35:
```python
include_premarket: bool = True   # Trading avant 9h30
include_rth: bool = True         # Trading 9h30-16h00
include_afterhours: bool = True  # Trading après 16h00
```

### Ajuster la sensibilité
Éditez `config.py`:
```python
lookback_break: int = 55     # Plus bas = plus de signaux
vol_mult: float = 1.5        # Plus bas = moins strict sur volume
min_break_pct: float = 0.001 # Plus bas = cassures plus petites acceptées
```

---

## 📊 Comprendre les résultats

### Exemple de sortie:
```
NVDA | LONG | tf=15m | score=5.50 | break=0.45% | entry=145.32 level=144.67 | VOL=✅ HTF=✅ | HTF_BULL + DonchianBreak + Volume | 2025-02-15 14:45:00-05:00
```

**Décodage:**
- **NVDA**: Ticker de l'action
- **LONG**: Direction (acheter)
- **tf=15m**: Timeframe du signal (15 minutes)
- **score=5.50**: Score de qualité (plus haut = meilleur)
- **break=0.45%**: Amplitude de la cassure
- **entry=145.32**: Prix d'entrée suggéré
- **level=144.67**: Niveau cassé
- **VOL=✅**: Volume élevé confirmé
- **HTF=✅**: Trend long terme aligné
- **HTF_BULL + DonchianBreak + Volume**: Raisons du signal

---

## 🔧 Résolution de problèmes

### "No candidates found"
- **Cause**: Pas de breakout détecté ou trend HTF non aligné
- **Solution**: 
  - Attendez une session volatile
  - Réduisez `lookback_break` à 20-30
  - Désactivez les filtres HTF: `require_htf_bull_for_longs: bool = False`

### "ModuleNotFoundError: No module named 'yfinance'"
```bash
pip install yfinance pandas numpy
```

### Données manquantes ou erreurs yfinance
- **Cause**: yfinance peut avoir des ratés
- **Solution**: Relancez le scanner quelques minutes plus tard

### Performance lente
- **Cause**: Trop d'actions ou timeframes
- **Solution**: Réduisez la liste de tickers ou limitez les timeframes

---

## 📈 Workflows recommandés

### Morning Scan (avant ouverture)
```python
# Dans config.py
include_premarket: bool = True
include_rth: bool = False
include_afterhours: bool = False
```
Lance `python main.py` entre 8h00 et 9h20 ET

### Intraday Scan (pendant RTH)
```python
include_premarket: bool = False
include_rth: bool = True
include_afterhours: bool = False
ignore_first_minutes_rth: int = 15  # Éviter volatilité d'ouverture
```
Lance `python main.py` toutes les 15-30 minutes

### End of Day Review
```python
# Scanner uniquement les timeframes daily
short_tfs: List[str] = field(default_factory=lambda: ["1d"])
```
Lance `python main.py` après 16h00 ET

---

## 🎓 Pour aller plus loin

### Backtesting
Utilisez les données historiques pour valider la stratégie:
```python
# À venir dans la v2.0
```

### Alertes automatiques
Intégrez Discord/Telegram pour recevoir les signaux:
```python
# À venir dans la v2.0
```

### Trading automatique
Connectez Alpaca ou IBKR pour l'exécution:
```python
# À venir dans la v2.0
```

---

## 📞 Support

- **Issues GitHub**: Pour bugs et suggestions
- **Documentation complète**: Voir README.md
- **Setup Git**: Voir SETUP.md

**Bon trading! 📈**
