# 🌐 Guide d'Accès aux Données de Marché US

## ⚠️ IMPORTANT : Accès aux Données

### 📊 Situation Actuelle avec yfinance

**Bonne nouvelle** : Aucune connexion externe à configurer ! ✅

Le projet utilise actuellement **yfinance** qui fonctionne **sans authentification** :
- ❌ Pas besoin de créer de compte
- ❌ Pas besoin de clé API
- ❌ Pas de limite stricte (mais rate limiting possible si trop de requêtes)
- ✅ Totalement gratuit
- ✅ Fonctionne "out of the box"

**Comment ça marche ?**
`yfinance` utilise l'API publique de Yahoo Finance. C'est du scraping léger mais "toléré" par Yahoo (pour usage personnel/recherche).

---

## 🚨 Limitations de yfinance (Réalité du Terrain)

### 1. **Données Intraday Limitées**
```
5m/15m/60m : Maximum ~20-30 jours d'historique
1d/1wk : Plusieurs années disponibles
```

### 2. **Pas de Temps Réel**
- Délai de **15-20 minutes** sur les prix
- Pour du day trading agressif : **INSUFFISANT**
- Pour du swing trading / position trading : **ACCEPTABLE**

### 3. **Fiabilité Variable**
- Peut avoir des "trous" dans les données
- Parfois rate limiting si trop de requêtes
- Erreurs sporadiques (surtout pendant les heures de marché)
- Pas adapté pour production 24/7

### 4. **Pas de Support Officiel**
- Pas de SLA (Service Level Agreement)
- Peut casser à tout moment si Yahoo change son API
- Pas de support client

---

## 🔥 Solutions Professionnelles (Pour Robot Sérieux)

Si tu veux passer en **production réelle**, voici les alternatives :

### 🥇 Option 1 : Alpaca (RECOMMANDÉ pour débuter)

**Pourquoi c'est le meilleur pour toi :**
- ✅ **Gratuit** (compte paper trading illimité)
- ✅ Données intraday **temps réel** gratuites
- ✅ API simple et bien documentée
- ✅ Permet de trader automatiquement (paper + live)
- ✅ Pas de frais cachés

**Prérequis :**
1. Créer un compte sur https://alpaca.markets
2. Obtenir API Key + Secret (gratuit, instantané)
3. Installer SDK : `pip install alpaca-trade-api`

**Données disponibles :**
- Intraday : 1min, 5min, 15min, 1h (temps réel ou 15min delay)
- Historical : 5+ ans
- Gratuit plan : IEX data (principal exchange)
- Payant plan ($9/mois) : Consolidated data (tous les exchanges)

**Limitations gratuites :**
- 200 requêtes API/minute
- Largement suffisant pour un scanner

**Code exemple :**
```python
from alpaca_trade_api import REST

api = REST(
    key_id='YOUR_API_KEY',
    secret_key='YOUR_SECRET_KEY',
    base_url='https://paper-api.alpaca.markets'  # Paper trading
)

# Récupérer données intraday
bars = api.get_bars('AAPL', '5Min', limit=1000).df
```

---

### 🥈 Option 2 : Polygon.io (PREMIUM Qualité)

**Pour qui :**
- Trading sérieux, haute fréquence
- Besoin de données ultra-fiables

**Pricing :**
- Starter : **$29/mois** (US stocks, intraday)
- Developer : **$99/mois** (full market data)
- Advanced : **$199+/mois** (websockets temps réel)

**Prérequis :**
1. S'inscrire sur https://polygon.io
2. Choisir un plan payant (essai gratuit 14 jours)
3. Obtenir API Key
4. Installer SDK : `pip install polygon-api-client`

**Avantages :**
- Données de qualité institutionnelle
- SLA garanti
- Support client réactif
- Websockets temps réel

---

### 🥉 Option 3 : Interactive Brokers (IBKR) (PRO)

**Pour qui :**
- Traders expérimentés
- Besoin données multi-marchés (US + EU + Asie)

**Prérequis :**
1. Ouvrir compte IBKR (minimum $0, mais trading fees apply)
2. Installer TWS (Trader Workstation) ou IB Gateway
3. Installer SDK : `pip install ib_insync`

**Coûts :**
- Données : Variable selon abonnements
- US Stocks real-time : ~$10/mois (waived si tu trades)
- Frais de trading : $0.005/action (min $1/ordre)

**Avantages :**
- Données de qualité maximale
- Multi-marchés (stocks, options, futures, forex)
- Exécution de trades ultra-rapide

---

### 🆓 Option 4 : Autres Gratuits (Avec Limites)

#### **Finnhub** (freemium)
- Plan gratuit : 60 API calls/minute
- Données intraday limitées
- https://finnhub.io

#### **Twelve Data** (freemium)
- Plan gratuit : 800 calls/jour
- Bonne documentation
- https://twelvedata.com

#### **Alpha Vantage** (freemium)
- Plan gratuit : 25 calls/jour (très limité)
- https://www.alphavantage.co

---

## 🛠️ Migration yfinance → Alpaca (Exemple)

### Actuel (yfinance)
```python
import yfinance as yf
df = yf.download("AAPL", interval="5m", period="20d")
```

### Après migration (Alpaca)
```python
from alpaca_trade_api import REST
from datetime import datetime, timedelta

api = REST('API_KEY', 'SECRET_KEY', 'https://paper-api.alpaca.markets')

end = datetime.now()
start = end - timedelta(days=20)

df = api.get_bars(
    'AAPL',
    '5Min',
    start=start.isoformat(),
    end=end.isoformat()
).df
```

---

## 📊 Tableau Comparatif

| Provider | Coût | Temps Réel | Fiabilité | Support | Setup Complexité |
|----------|------|------------|-----------|---------|------------------|
| **yfinance** | Gratuit | ❌ (15-20min delay) | ⭐⭐ | ❌ | ⭐ (facile) |
| **Alpaca** | Gratuit | ✅ (ou 15min delay) | ⭐⭐⭐⭐ | ✅ | ⭐⭐ (moyen) |
| **Polygon** | $29-99/mois | ✅ | ⭐⭐⭐⭐⭐ | ✅ | ⭐⭐ (moyen) |
| **IBKR** | Variable | ✅ | ⭐⭐⭐⭐⭐ | ✅ | ⭐⭐⭐⭐ (complexe) |

---

## 🎯 Recommandation Selon Ton Cas

### Tu es en Phase de Test / Apprentissage
→ **Reste sur yfinance**
- C'est suffisant pour valider la stratégie
- Pas de setup requis
- Gratuit

### Tu veux Passer en Paper Trading
→ **Migrer vers Alpaca**
- Gratuit + temps réel
- Permet d'exécuter des trades simulés
- Facile à intégrer

### Tu veux Trader en Réel avec Capital
→ **Alpaca (débutant) ou IBKR (avancé)**
- Alpaca : Bon pour small/medium accounts
- IBKR : Meilleur pour large accounts + multi-marchés

### Tu veux Vendre des Signaux / SaaS
→ **Polygon.io**
- Fiabilité institutionnelle requise
- SLA garantie
- Support professionnel

---

## 🔒 Sécurité & Bonnes Pratiques

### Jamais hardcoder les clés API
❌ **MAUVAIS** :
```python
api_key = "PK1234567890"  # Dans le code
```

✅ **BON** :
```python
import os
api_key = os.environ.get("ALPACA_API_KEY")
```

### Utiliser un fichier .env
```bash
# .env (à ajouter dans .gitignore !)
ALPACA_API_KEY=PK1234567890
ALPACA_SECRET_KEY=SK0987654321
```

```python
from dotenv import load_dotenv
load_dotenv()

api_key = os.environ.get("ALPACA_API_KEY")
```

---

## ✅ Conclusion

**Pour l'instant** : Le projet fonctionne **sans aucune configuration externe**. Aucune inscription nécessaire, aucune clé API à gérer.

**Prochaine étape** (quand tu seras prêt) :
1. Créer compte Alpaca (gratuit)
2. Obtenir API keys
3. Modifier `providers.py` pour utiliser Alpaca au lieu de yfinance
4. Profit avec données temps réel

Le code actuel est **prêt à l'emploi** immédiatement. Les upgrades de data provider sont pour plus tard, quand tu voudras passer en production.

**Tu peux lancer `python main.py` maintenant sans rien configurer ! 🚀**
