# 🎨 Guide Frontend & Backtesting

## 🚀 Installation des Nouvelles Dépendances

```bash
pip install -r requirements.txt
```

Cela installera :
- `streamlit` - Framework web pour le dashboard
- `plotly` - Graphiques interactifs

---

## 📡 TAB 1 : LIVE SCANNER

### Lancer le Dashboard

```bash
streamlit run app.py
```

Le dashboard s'ouvrira automatiquement dans ton navigateur à : `http://localhost:8501`

### Fonctionnalités

#### 📊 **Scanner en Temps Réel**
1. **Configuration Tickers**
   - Entre les tickers (un par ligne ou séparés par virgule)
   - Exemple : `AAPL, MSFT, NVDA, TSLA`

2. **Timeframes**
   - **Short TF** : Triggers intraday (5m, 15m, 60m)
   - **Long TF** : Filtre directionnel (1d, 1wk)

3. **Sessions US**
   - ✅ RTH (09:30-16:00) - Toujours recommandé
   - Premarket (04:00-09:30) - Optionnel
   - After-hours (16:00-20:00) - Optionnel

4. **Paramètres Breakout**
   - **Min Breakout %** : Seuil de cassure (0.1% = prudent, 0.5% = agressif)
   - **Donchian Lookback** : 55 = standard, 20-30 = plus de signaux
   - **Volume Multiplier** : 1.5 = volume élevé requis

5. **Auto-Refresh**
   - Coche pour scan automatique toutes les 30 secondes
   - Utile pendant les heures de marché

#### 🔥 **Top Breakout Signals**
- Affiche les 4 meilleurs signaux en cartes
- Score, direction, % de cassure
- Clique sur une carte pour voir le chart

#### 📋 **Table des Signaux**
- Tous les signaux classés par score
- Filtrable et triable
- Export CSV disponible

#### 📈 **Visualisation Chart**
- Sélectionne un signal dans la dropdown
- Chart interactif avec :
  - Candlesticks
  - Niveau de breakout (ligne rouge)
  - Point d'entrée (ligne verte)
  - Volume

---

## 📊 TAB 2 : BACKTESTING

### Objectif
Valider la stratégie sur données historiques **avant** de trader en réel.

### Configuration Backtest

#### **Paramètres de Base**
- **Ticker** : Action à backtester (ex: AAPL)
- **Direction** : LONG ou SHORT
- **Période** : 1-5 ans d'historique

#### **Paramètres Stratégie**
- **Donchian Lookback** : Période du breakout (55 = conservateur)
- **ATR Period** : Calcul volatilité (14 = standard)
- **Risk/Reward Target** : 2.0 = cible à 2x le risque
- **Stop ATR Multiplier** : 1.0 = stop à 1 ATR
- **Max Bars Hold** : Nombre max de barres avant sortie forcée
- **Require HTF Trend Filter** : Active/désactive filtre EMA 50/200

### Résultats Affichés

#### **📊 Métriques Clés**
```
Total Trades     : Nombre de trades executés
Win Rate         : % de trades gagnants
Expectancy       : Gain moyen par trade (en R)
Profit Factor    : Total gains / Total pertes
```

#### **📈 Equity Curve**
- Graphique de performance cumulative
- En unités de risque (R)
- Vert si profitable, rouge sinon

#### **📋 Statistiques Détaillées**
```
Average Win      : Gain moyen (en R)
Average Loss     : Perte moyenne (en R)
Max Drawdown     : Plus grande perte consécutive
Sharpe Ratio     : Ratio rendement/risque
```

#### **📝 Historique des Trades**
- Tableau des 20 derniers trades
- Export CSV de tous les trades disponible

### Interpréter les Résultats

#### ✅ **Stratégie VIABLE** si :
- Win Rate > 40%
- Expectancy > 0.2R
- Profit Factor > 1.5
- Max Drawdown < 20R

#### ❌ **Stratégie NON VIABLE** si :
- Win Rate < 30%
- Expectancy < 0
- Profit Factor < 1.0
- Trop de trades consécutifs perdants

### Exemple de Workflow Backtest

1. **Tester paramètres par défaut**
   ```
   Ticker: AAPL
   Direction: LONG
   Période: 2 ans
   ```

2. **Analyser les résultats**
   - Si Expectancy > 0 → Stratégie profitable
   - Si Expectancy < 0 → Ajuster paramètres

3. **Optimiser**
   - Augmenter/diminuer Donchian Lookback
   - Ajuster Risk/Reward ratio
   - Tester avec/sans filtre HTF

4. **Valider sur plusieurs tickers**
   - AAPL, MSFT, NVDA, TSLA
   - Si cohérent → stratégie robuste

5. **Paper Trading**
   - Utiliser les paramètres validés
   - Monitorer performance réelle

---

## 🎯 Workflows Recommandés

### 🌅 **Morning Routine (Pre-Market)**
1. Ouvrir dashboard : `streamlit run app.py`
2. Activer **Premarket** uniquement
3. Scanner à 08:00-09:20 ET
4. Préparer watchlist pour RTH

### 📈 **Intraday Scan**
1. Activer **RTH** uniquement
2. Activer **Auto-refresh**
3. Laisser tourner pendant la session
4. Recevoir signaux en continu

### 🌆 **End of Day Review**
1. Scanner avec timeframe **1d** uniquement
2. Identifier setups pour lendemain
3. Backtester les signaux détectés
4. Exporter CSV pour analyse

### 📊 **Weekly Strategy Review**
1. Aller dans **Tab Backtesting**
2. Backtester sur 3-6 mois
3. Comparer avec trades réels
4. Ajuster paramètres si nécessaire

---

## ⚡ Raccourcis Clavier

Dans le dashboard Streamlit :
- `R` : Rafraîchir la page
- `Cmd/Ctrl + K` : Recherche dans la sidebar
- `Esc` : Fermer un popup

---

## 🐛 Troubleshooting

### Dashboard ne se lance pas
```bash
# Vérifier installation
pip list | grep streamlit

# Réinstaller si nécessaire
pip install --upgrade streamlit plotly
```

### "Address already in use"
```bash
# Tuer le processus existant
lsof -ti:8501 | xargs kill -9

# Ou utiliser un autre port
streamlit run app.py --server.port 8502
```

### Graphs ne s'affichent pas
```bash
# Vérifier plotly
pip install --upgrade plotly

# Vider le cache Streamlit
streamlit cache clear
```

### Backtest échoue
- Vérifier que le ticker existe
- Augmenter la période historique (min 1 an)
- Réduire Max Bars Hold si pas assez de données

### Données manquantes
- yfinance peut avoir des ratés
- Essayer plus tard
- Vérifier connexion internet

---

## 🔧 Configuration Avancée

### Changer le Port
```bash
streamlit run app.py --server.port 8080
```

### Mode Dark
Dans le dashboard :
- Settings (en haut à droite) → Theme → Dark

### Performance
Si le dashboard est lent :
1. Réduire le nombre de tickers
2. Désactiver Auto-refresh
3. Limiter les timeframes

---

## 📈 Prochaines Évolutions (Roadmap)

### Phase 1 (Actuel) ✅
- [x] Scanner multi-TF
- [x] Dashboard Streamlit
- [x] Module backtesting
- [x] Export CSV

### Phase 2 (À venir)
- [ ] Alertes Discord/Telegram
- [ ] Watchlist persistence
- [ ] Portfolio tracking
- [ ] Performance analytics

### Phase 3 (Futur)
- [ ] Auto-trading (Alpaca)
- [ ] ML pour scoring
- [ ] Multi-strategies
- [ ] Mobile app

---

## 💡 Tips & Best Practices

### Scanner
1. **Start simple** : 5-10 tickers max pour débuter
2. **Focus RTH** : Éviter premarket/afterhours sauf si tu y trades
3. **Volume mandatory** : Toujours garder Volume Multiplier > 1.3
4. **Score > 4** : Privilégier signaux high score

### Backtesting
1. **Test sur 2+ ans** : Capture différents régimes de marché
2. **Compare directions** : LONG vs SHORT pour même ticker
3. **Walk-forward** : Backtest sur année N, valider sur N+1
4. **Conservatisme** : Si backtest montre 30% win rate, réel sera ~25%

### Risk Management (Manuel)
1. **Never risk > 1%** : Du capital par trade
2. **Position sizing** : Use ATR pour calculer stop
3. **Correlations** : Max 3-4 positions simultanées
4. **Drawdown limit** : Stop trading si -10% du capital

---

## 📚 Ressources

- **Streamlit Docs** : https://docs.streamlit.io
- **Plotly Docs** : https://plotly.com/python
- **Trading Strategy Validation** : Voir DATA_ACCESS.md

---

**Dashboard prêt ! Lance `streamlit run app.py` pour commencer ! 🚀**
