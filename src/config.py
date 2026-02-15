# config.py
from dataclasses import dataclass, field
from typing import List

@dataclass
class StockBreakoutConfig:
    tickers: List[str] = field(default_factory=lambda: [
        "AAPL","MSFT","NVDA","TSLA","AMZN","META","GOOGL"
    ])

    long_tfs: List[str] = field(default_factory=lambda: ["1d", "1wk"])
    short_tfs: List[str] = field(default_factory=lambda: ["5m", "15m", "60m"])

    intraday_days: int = 20
    daily_years: int = 2

    lookback_break: int = 55
    atr_period: int = 14
    vol_ma_period: int = 20
    vol_mult: float = 1.5

    # HTF trend filter
    ema_fast: int = 50
    ema_slow: int = 200
    require_htf_bull_for_longs: bool = True
    require_htf_bear_for_shorts: bool = True

    require_close_break: bool = True
    min_break_pct: float = 0.001

    # SCORING
    score_break_weight: float = 1.0
    score_vol_bonus: float = 1.0
    score_htf_bonus: float = 1.5

    # ====== US MARKET SESSION FILTERS ======
    us_timezone: str = "America/New_York"

    include_premarket: bool = False   # 04:00–09:30
    include_rth: bool = True          # 09:30–16:00
    include_afterhours: bool = False  # 16:00–20:00

    # Eviter le bruit d'ouverture (optionnel)
    ignore_first_minutes_rth: int = 5   # ex: ignore 09:30–09:35
