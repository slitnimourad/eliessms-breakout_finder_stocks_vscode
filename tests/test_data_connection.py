#!/usr/bin/env python3
"""
Test de connexion aux données yfinance.
Lance: python test_data_connection.py
"""

import sys

def test_yfinance_connection():
    """Teste la connexion et le téléchargement de données."""
    print("="*60)
    print("🌐 TEST DE CONNEXION AUX DONNÉES")
    print("="*60)
    
    # Test import
    print("\n1️⃣ Test import yfinance...")
    try:
        import yfinance as yf
        print("✅ yfinance importé avec succès")
    except ImportError:
        print("❌ yfinance non installé")
        print("   Installez-le avec: pip install yfinance")
        return False
    
    # Test connexion internet
    print("\n2️⃣ Test connexion aux serveurs Yahoo Finance...")
    try:
        import requests
        response = requests.get("https://finance.yahoo.com", timeout=5)
        if response.status_code == 200:
            print("✅ Connexion internet OK")
        else:
            print(f"⚠️ Statut inhabituel: {response.status_code}")
    except Exception as e:
        print(f"❌ Erreur connexion: {e}")
        print("   Vérifiez votre connexion internet")
        return False
    
    # Test téléchargement données
    print("\n3️⃣ Test téléchargement données (AAPL)...")
    try:
        ticker = yf.Ticker("AAPL")
        hist = ticker.history(period="5d")
        
        if len(hist) > 0:
            print(f"✅ Données reçues: {len(hist)} barres")
            print(f"   Dernière clôture: ${hist['Close'].iloc[-1]:.2f}")
            print(f"   Date: {hist.index[-1]}")
        else:
            print("❌ Aucune donnée reçue")
            return False
            
    except Exception as e:
        print(f"❌ Erreur téléchargement: {e}")
        return False
    
    # Test données intraday
    print("\n4️⃣ Test données intraday (5min)...")
    try:
        from datetime import datetime, timedelta
        
        ticker = yf.Ticker("AAPL")
        # Télécharger les 2 derniers jours de données 5min
        hist = ticker.history(interval="5m", period="2d")
        
        if len(hist) > 0:
            print(f"✅ Données intraday reçues: {len(hist)} barres")
            print(f"   Plage: {hist.index[0]} → {hist.index[-1]}")
        else:
            print("⚠️ Aucune donnée intraday (peut-être hors heures de marché)")
            
    except Exception as e:
        print(f"⚠️ Avertissement intraday: {e}")
    
    print("\n" + "="*60)
    print("✅ CONNEXION AUX DONNÉES : OK")
    print("="*60)
    print("\n📌 Notes importantes:")
    print("   • yfinance ne nécessite AUCUNE clé API")
    print("   • Les données ont ~15-20 min de délai")
    print("   • Idéal pour développement/backtesting")
    print("   • Pour trading réel, voir DATA_ACCESS.md")
    print("\n🚀 Prêt à lancer: python main.py")
    
    return True

def main():
    try:
        success = test_yfinance_connection()
        return 0 if success else 1
    except KeyboardInterrupt:
        print("\n\n❌ Test interrompu par l'utilisateur")
        return 1
    except Exception as e:
        print(f"\n\n❌ Erreur inattendue: {e}")
        return 1

if __name__ == "__main__":
    sys.exit(main())
