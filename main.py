# main.py
from src.config import StockBreakoutConfig
from src.providers import YFinanceProvider
from src.signals import build_signals
from src.scanner import rank, fmt

def run():
    cfg = StockBreakoutConfig()
    provider = YFinanceProvider()

    tfs = sorted(set(cfg.long_tfs + cfg.short_tfs))
    all_sigs = []

    for t in cfg.tickers:
        try:
            bundle = provider.fetch(t, tfs, cfg.intraday_days, cfg.daily_years)
            sigs = build_signals(t, bundle.frames, cfg)
            all_sigs.extend(sigs)
        except Exception as e:
            print(f"[WARN] {t} failed: {e}")

    ranked = rank(all_sigs)
    if not ranked:
        print("No candidates (with HTF confluence + volume).")
        return

    print("\n=== STOCK BREAKOUT FINDER (MULTI-TF) ===")
    for s in ranked[:50]:
        print(fmt(s))

if __name__ == "__main__":
    run()
