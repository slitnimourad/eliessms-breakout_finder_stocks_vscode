#!/usr/bin/env python3
"""
Test rapide pour vérifier que l'environnement est correctement configuré.
Lance: python test_setup.py
"""

import sys

def test_imports():
    """Teste que toutes les dépendances sont installées."""
    print("🔍 Test des imports...")
    
    try:
        import pandas
        print("✅ pandas installé")
    except ImportError:
        print("❌ pandas manquant - lancez: pip install pandas")
        return False
    
    try:
        import numpy
        print("✅ numpy installé")
    except ImportError:
        print("❌ numpy manquant - lancez: pip install numpy")
        return False
    
    try:
        import yfinance
        print("✅ yfinance installé")
    except ImportError:
        print("❌ yfinance manquant - lancez: pip install yfinance")
        return False
    
    return True

def test_modules():
    """Teste que tous les modules du projet sont importables."""
    print("\n🔍 Test des modules du projet...")
    
    try:
        from src.config import StockBreakoutConfig
        print("✅ config.py OK")
    except Exception as e:
        print(f"❌ config.py erreur: {e}")
        return False
    
    try:
        from src.providers import YFinanceProvider
        print("✅ providers.py OK")
    except Exception as e:
        print(f"❌ providers.py erreur: {e}")
        return False
    
    try:
        from src.indicators import sma, ema, atr, donchian_high, donchian_low
        print("✅ indicators.py OK")
    except Exception as e:
        print(f"❌ indicators.py erreur: {e}")
        return False
    
    try:
        from src.session_filters import filter_us_sessions
        print("✅ session_filters.py OK")
    except Exception as e:
        print(f"❌ session_filters.py erreur: {e}")
        return False
    
    try:
        from src.signals import Signal, compute_htf_bias, detect_ltf_breakout, build_signals
        print("✅ signals.py OK")
    except Exception as e:
        print(f"❌ signals.py erreur: {e}")
        return False
    
    try:
        from src.scanner import rank, fmt
        print("✅ scanner.py OK")
    except Exception as e:
        print(f"❌ scanner.py erreur: {e}")
        return False
    
    return True

def test_config():
    """Teste que la configuration est valide."""
    print("\n🔍 Test de la configuration...")
    
    try:
        from src.config import StockBreakoutConfig
        cfg = StockBreakoutConfig()
        
        assert len(cfg.tickers) > 0, "Aucun ticker configuré"
        print(f"✅ {len(cfg.tickers)} tickers configurés: {', '.join(cfg.tickers[:3])}...")
        
        assert len(cfg.long_tfs) > 0, "Aucun long timeframe configuré"
        print(f"✅ Long TF: {', '.join(cfg.long_tfs)}")
        
        assert len(cfg.short_tfs) > 0, "Aucun short timeframe configuré"
        print(f"✅ Short TF: {', '.join(cfg.short_tfs)}")
        
        return True
    except Exception as e:
        print(f"❌ Configuration invalide: {e}")
        return False

def main():
    """Lance tous les tests."""
    print("="*60)
    print("🧪 TEST DE L'ENVIRONNEMENT - Stock Breakout Finder")
    print("="*60)
    
    results = []
    results.append(("Imports", test_imports()))
    results.append(("Modules", test_modules()))
    results.append(("Configuration", test_config()))
    
    print("\n" + "="*60)
    print("📊 RÉSULTATS")
    print("="*60)
    
    all_passed = True
    for name, passed in results:
        status = "✅ PASS" if passed else "❌ FAIL"
        print(f"{status} - {name}")
        if not passed:
            all_passed = False
    
    print("="*60)
    
    if all_passed:
        print("\n🎉 Tous les tests sont passés!")
        print("Vous pouvez maintenant lancer: python main.py")
        return 0
    else:
        print("\n⚠️ Certains tests ont échoué.")
        print("Vérifiez les messages d'erreur ci-dessus.")
        print("Installez les dépendances manquantes: pip install -r requirements.txt")
        return 1

if __name__ == "__main__":
    sys.exit(main())
