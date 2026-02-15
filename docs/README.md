# Stock Breakout Finder (Multi-Timeframe)

Scanner de breakouts pour actions US avec confluence multi-timeframe.

## 🎯 Fonctionnalités

- **Multi-timeframe**: Filtre directionnel HTF (1d/1wk) + triggers LTF (5m/15m/60m)
- **Sessions US**: Filtrage RTH/premarket/after-hours avec gestion timezone
- **Volume relatif**: RVOL pour éviter les faux signaux
- **Confluence EMA**: Trend HTF avec EMA 50/200
- **Breakout Donchian**: Cassure de range sur 55 périodes

## 📦 Installation

### Prérequis
- Python 3.10+
- pip

### Installation des dépendances

```bash
pip install -r requirements.txt
```

## 🚀 Utilisation

### Mode CLI (Ligne de commande)

```bash
python main.py
```

### Mode Dashboard (Frontend Web)

```bash
streamlit run app.py
```

Dashboard accessible sur `http://localhost:8501` avec :
- 📡 **Live Scanner** : Scan temps réel avec auto-refresh
- 📊 **Backtesting** : Validation stratégie sur historique
- 📈 **Charts interactifs** : Visualisation Plotly
- 💾 **Export CSV** : Téléchargement des signaux

👉 **Guide complet** : Voir `FRONTEND_GUIDE.md`

### Configuration

Modifiez `config.py` pour ajuster:
- **Tickers**: Liste d'actions à scanner
- **Timeframes**: HTF (long_tfs) et LTF (short_tfs)
- **Sessions US**: include_premarket, include_rth, include_afterhours
- **Paramètres breakout**: lookback_break, vol_mult, min_break_pct

### Exemple de sortie

```
=== STOCK BREAKOUT FINDER (MULTI-TF) ===
NVDA | LONG | tf=15m | score=5.50 | break=0.45% | entry=145.32 level=144.67 | VOL=✅ HTF=✅ | HTF_BULL + DonchianBreak + Volume | 2025-02-15 14:45:00-05:00
```

## 📊 Architecture

```
breakout_finder_stocks/
├── config.py           # Configuration globale
├── providers.py        # Téléchargement données (yfinance)
├── indicators.py       # Indicateurs techniques (EMA, ATR, Donchian)
├── session_filters.py  # Filtres sessions US (RTH/premarket/afterhours)
├── signals.py          # Logique de détection des signaux
├── scanner.py          # Ranking et formatage
├── main.py             # Point d'entrée
└── requirements.txt    # Dépendances Python
```

## ⚠️ Limitations yfinance

- **Données intraday limitées**: ~20 jours max pour 5m/15m/60m
- **Pas de données temps réel**: Délai de 15-20 minutes
- **Qualité variable**: Peut avoir des trous ou erreurs

**✅ Aucune configuration requise** - yfinance fonctionne sans clé API ni inscription.

Pour du trading réel, consultez **DATA_ACCESS.md** pour migrer vers:
- **Alpaca** (Gratuit + temps réel) - Recommandé
- **Polygon.io** (Premium $29-99/mois)
- **Interactive Brokers IBKR** (Pro, multi-marchés)

## 🔧 Améliorations futures

- [ ] Export CSV des signaux
- [ ] Alertes Discord/Telegram
- [ ] Backtest framework
- [ ] Support multi-broker (Alpaca/IBKR)
- [ ] Dashboard web avec streamlit
- [ ] Gestion splits/dividendes en backtest

## 📝 Licence

MIT License - Libre d'utilisation et de modification.

## ⚡ Support

Pour questions/bugs, ouvrir une issue sur GitHub.
