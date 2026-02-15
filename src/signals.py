# signals.py
from __future__ import annotations
from dataclasses import dataclass
import numpy as np
import pandas as pd
from src.indicators import ema, atr, sma, donchian_high, donchian_low
from src.session_filters import filter_us_sessions

@dataclass
class Signal:
    ticker: str
    tf: str
    direction: str          # LONG/SHORT
    ts: str
    entry: float
    level: float
    breakout_pct: float
    vol_ok: bool
    htf_ok: bool
    score: float
    reason: str

def compute_htf_bias(df: pd.DataFrame, fast: int, slow: int) -> dict:
    """
    Bias simple:
      bull si close > EMA_slow et EMA_fast > EMA_slow
      bear si close < EMA_slow et EMA_fast < EMA_slow
    """
    if len(df) < slow + 5:
        return {"bull": False, "bear": False}

    df = df.copy()
    df["EMA_FAST"] = ema(df["close"], fast)
    df["EMA_SLOW"] = ema(df["close"], slow)

    last = df.iloc[-1]
    bull = (last["close"] > last["EMA_SLOW"]) and (last["EMA_FAST"] > last["EMA_SLOW"])
    bear = (last["close"] < last["EMA_SLOW"]) and (last["EMA_FAST"] < last["EMA_SLOW"])
    return {"bull": bool(bull), "bear": bool(bear)}

def detect_ltf_breakout(df: pd.DataFrame, cfg, direction: str) -> tuple[bool, float, float, float, bool]:
    """
    Retourne: (ok, level, entry, breakout_pct, vol_ok)
    """
    need = max(cfg.lookback_break, cfg.atr_period, cfg.vol_ma_period) + 5
    if len(df) < need:
        return (False, np.nan, np.nan, 0.0, False)

    df = df.copy()
    df["ATR"] = atr(df, cfg.atr_period)
    df["VOL_MA"] = sma(df["volume"], cfg.vol_ma_period)
    df["RVOL"] = df["volume"] / df["VOL_MA"]
    df["VOL_OK"] = df["RVOL"] > cfg.vol_mult

    last = df.iloc[-1]
    prev = df.iloc[-2]

    if direction == "LONG":
        level = float(donchian_high(df.iloc[:-1], cfg.lookback_break).iloc[-1])
        price_ref = float(last["close"] if cfg.require_close_break else last["high"])
        breakout_pct = (price_ref - level) / level if level > 0 else 0.0
        ok = breakout_pct >= cfg.min_break_pct
    else:
        level = float(donchian_low(df.iloc[:-1], cfg.lookback_break).iloc[-1])
        price_ref = float(last["close"] if cfg.require_close_break else last["low"])
        breakout_pct = (level - price_ref) / level if level > 0 else 0.0
        ok = breakout_pct >= cfg.min_break_pct

    entry = float(last["close"])
    vol_ok = bool(last["VOL_OK"])
    return (bool(ok), level, entry, float(breakout_pct), vol_ok)

def build_signals(ticker: str, frames: dict[str, pd.DataFrame], cfg) -> list[Signal]:
    # 1) HTF bias (on combine 1d + 1wk)
    htf_bull = False
    htf_bear = False
    for htf in cfg.long_tfs:
        if htf not in frames: 
            continue
        bias = compute_htf_bias(frames[htf], cfg.ema_fast, cfg.ema_slow)
        # logique stricte: il faut au moins 1 HTF bullish et aucune HTF bearish pour longs (et inverse)
        htf_bull = htf_bull or bias["bull"]
        htf_bear = htf_bear or bias["bear"]

    # Interprétation "propre"
    allow_long = htf_bull and (not htf_bear) if cfg.require_htf_bull_for_longs else True
    allow_short = htf_bear and (not htf_bull) if cfg.require_htf_bear_for_shorts else True

    out: list[Signal] = []

    # 2) LTF triggers
    for tf in cfg.short_tfs:
        if tf not in frames:
            continue
        df = frames[tf]

        # 🔥 FILTRE SESSIONS US (uniquement sur intraday)
        if tf in ("5m", "15m", "60m"):
            df = filter_us_sessions(
                df,
                tz=cfg.us_timezone,
                include_premarket=cfg.include_premarket,
                include_rth=cfg.include_rth,
                include_afterhours=cfg.include_afterhours,
                ignore_first_minutes_rth=cfg.ignore_first_minutes_rth
            )

        if len(df) < 100:
            continue

        # LONG
        if allow_long:
            ok, level, entry, bkp, vol_ok = detect_ltf_breakout(df, cfg, "LONG")
            if ok and (vol_ok):  # volume obligatoire sur actions intraday, sinon bruit
                score = 0.0
                score += cfg.score_break_weight * min(3.0, bkp * 100)
                score += cfg.score_vol_bonus
                score += cfg.score_htf_bonus
                out.append(Signal(
                    ticker=ticker, tf=tf, direction="LONG",
                    ts=str(df.index[-1]), entry=entry, level=level,
                    breakout_pct=bkp, vol_ok=vol_ok, htf_ok=True,
                    score=float(score),
                    reason="HTF_BULL + DonchianBreak + Volume"
                ))

        # SHORT
        if allow_short:
            ok, level, entry, bkp, vol_ok = detect_ltf_breakout(df, cfg, "SHORT")
            if ok and (vol_ok):
                score = 0.0
                score += cfg.score_break_weight * min(3.0, bkp * 100)
                score += cfg.score_vol_bonus
                score += cfg.score_htf_bonus
                out.append(Signal(
                    ticker=ticker, tf=tf, direction="SHORT",
                    ts=str(df.index[-1]), entry=entry, level=level,
                    breakout_pct=bkp, vol_ok=vol_ok, htf_ok=True,
                    score=float(score),
                    reason="HTF_BEAR + DonchianBreak + Volume"
                ))

    return out
