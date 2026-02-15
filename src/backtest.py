# backtest.py
"""
Module de backtesting pour valider la stratégie breakout sur données historiques.
"""
import pandas as pd
import numpy as np
from typing import Dict, List, Optional
from dataclasses import dataclass
from src.indicators import atr, donchian_high, donchian_low, ema

@dataclass
class Trade:
    """Représente un trade individuel."""
    entry_date: str
    exit_date: str
    direction: str  # LONG/SHORT
    entry_price: float
    exit_price: float
    stop_price: float
    target_price: float
    result: float  # En R (risk units)
    pnl_pct: float
    bars_held: int
    exit_reason: str  # "TARGET", "STOP", "TIMEOUT"

@dataclass
class BacktestResult:
    """Résultats complets du backtest."""
    trades: List[Trade]
    total_trades: int
    winning_trades: int
    losing_trades: int
    winrate: float
    avg_win: float
    avg_loss: float
    profit_factor: float
    expectancy: float
    max_drawdown: float
    sharpe_ratio: float
    equity_curve: np.ndarray
    
def run_backtest(
    df: pd.DataFrame,
    direction: str = "LONG",
    lookback: int = 55,
    atr_period: int = 14,
    rr_target: float = 2.0,
    stop_atr_mult: float = 1.0,
    max_bars_hold: int = 20,
    ema_fast: int = 50,
    ema_slow: int = 200,
    require_trend: bool = True
) -> Optional[BacktestResult]:
    """
    Backteste la stratégie de breakout sur données historiques.
    
    Args:
        df: DataFrame avec colonnes [open, high, low, close, volume]
        direction: "LONG" ou "SHORT"
        lookback: Période Donchian
        atr_period: Période ATR pour stops/targets
        rr_target: Ratio Risk/Reward
        stop_atr_mult: Multiplicateur ATR pour stop
        max_bars_hold: Nombre max de barres avant exit forcé
        ema_fast: EMA rapide pour filtre trend
        ema_slow: EMA lente pour filtre trend
        require_trend: Exiger alignement trend HTF
    
    Returns:
        BacktestResult ou None si pas assez de données
    """
    if df is None or len(df) < lookback + atr_period + max_bars_hold + 50:
        return None
    
    df = df.copy()
    
    # Calcul indicateurs
    df["ATR"] = atr(df, atr_period)
    df["D_HIGH"] = donchian_high(df, lookback)
    df["D_LOW"] = donchian_low(df, lookback)
    
    if require_trend:
        df["EMA_FAST"] = ema(df["close"], ema_fast)
        df["EMA_SLOW"] = ema(df["close"], ema_slow)
    
    trades: List[Trade] = []
    equity = [0]  # Equity curve en R
    
    # Itération sur les barres (en laissant de la marge pour forward simulation)
    start_idx = max(lookback, atr_period, ema_slow if require_trend else 0) + 5
    end_idx = len(df) - max_bars_hold - 1
    
    for i in range(start_idx, end_idx):
        row = df.iloc[i]
        prev = df.iloc[i - 1]
        
        # Filtre trend (optionnel)
        if require_trend:
            if direction == "LONG":
                if not (row["EMA_FAST"] > row["EMA_SLOW"] and row["close"] > row["EMA_SLOW"]):
                    continue
            else:
                if not (row["EMA_FAST"] < row["EMA_SLOW"] and row["close"] < row["EMA_SLOW"]):
                    continue
        
        # Détection breakout
        if direction == "LONG":
            level = prev["D_HIGH"]
            if row["close"] <= level:
                continue
            
            entry = row["close"]
            stop = entry - stop_atr_mult * row["ATR"]
            target = entry + rr_target * stop_atr_mult * row["ATR"]
            
        else:  # SHORT
            level = prev["D_LOW"]
            if row["close"] >= level:
                continue
            
            entry = row["close"]
            stop = entry + stop_atr_mult * row["ATR"]
            target = entry - rr_target * stop_atr_mult * row["ATR"]
        
        # Simulation forward (recherche exit)
        result_r = None
        exit_price = None
        exit_reason = None
        bars_held = 0
        
        for j in range(1, min(max_bars_hold + 1, len(df) - i)):
            future = df.iloc[i + j]
            bars_held = j
            
            if direction == "LONG":
                # Stop hit
                if future["low"] <= stop:
                    result_r = -1.0
                    exit_price = stop
                    exit_reason = "STOP"
                    break
                # Target hit
                if future["high"] >= target:
                    result_r = rr_target
                    exit_price = target
                    exit_reason = "TARGET"
                    break
            
            else:  # SHORT
                # Stop hit
                if future["high"] >= stop:
                    result_r = -1.0
                    exit_price = stop
                    exit_reason = "STOP"
                    break
                # Target hit
                if future["low"] <= target:
                    result_r = rr_target
                    exit_price = target
                    exit_reason = "TARGET"
                    break
        
        # Timeout (max bars atteint)
        if result_r is None:
            exit_price = df.iloc[i + bars_held]["close"]
            if direction == "LONG":
                result_r = (exit_price - entry) / (entry - stop) if (entry - stop) > 0 else 0
            else:
                result_r = (entry - exit_price) / (stop - entry) if (stop - entry) > 0 else 0
            exit_reason = "TIMEOUT"
        
        # Calcul PnL en %
        pnl_pct = ((exit_price - entry) / entry * 100) if direction == "LONG" else ((entry - exit_price) / entry * 100)
        
        # Enregistrement trade
        trade = Trade(
            entry_date=str(df.index[i]),
            exit_date=str(df.index[i + bars_held]),
            direction=direction,
            entry_price=float(entry),
            exit_price=float(exit_price),
            stop_price=float(stop),
            target_price=float(target),
            result=float(result_r),
            pnl_pct=float(pnl_pct),
            bars_held=bars_held,
            exit_reason=exit_reason
        )
        
        trades.append(trade)
        equity.append(equity[-1] + result_r)
    
    # Calcul métriques
    if not trades:
        return None
    
    results = np.array([t.result for t in trades])
    
    winning_trades = np.sum(results > 0)
    losing_trades = np.sum(results < 0)
    total_trades = len(trades)
    
    winrate = (winning_trades / total_trades * 100) if total_trades > 0 else 0
    
    wins = results[results > 0]
    losses = results[results < 0]
    
    avg_win = float(np.mean(wins)) if len(wins) > 0 else 0
    avg_loss = float(np.mean(losses)) if len(losses) > 0 else 0
    
    profit_factor = (avg_win * winning_trades) / abs(avg_loss * losing_trades) if losing_trades > 0 and avg_loss != 0 else float('inf')
    
    expectancy = float(np.mean(results))
    
    # Drawdown
    equity_curve = np.array(equity)
    running_max = np.maximum.accumulate(equity_curve)
    drawdown = running_max - equity_curve
    max_drawdown = float(np.max(drawdown))
    
    # Sharpe (approximatif)
    returns = np.diff(equity_curve)
    sharpe_ratio = float(np.mean(returns) / np.std(returns) * np.sqrt(252)) if np.std(returns) > 0 else 0
    
    return BacktestResult(
        trades=trades,
        total_trades=total_trades,
        winning_trades=int(winning_trades),
        losing_trades=int(losing_trades),
        winrate=float(winrate),
        avg_win=float(avg_win),
        avg_loss=float(avg_loss),
        profit_factor=float(profit_factor),
        expectancy=float(expectancy),
        max_drawdown=float(max_drawdown),
        sharpe_ratio=float(sharpe_ratio),
        equity_curve=equity_curve
    )

def backtest_summary(result: BacktestResult) -> str:
    """Génère un résumé texte du backtest."""
    if result is None:
        return "Backtest impossible (pas assez de données)"
    
    summary = f"""
╔══════════════════════════════════════════════════╗
║           BACKTEST PERFORMANCE SUMMARY           ║
╚══════════════════════════════════════════════════╝

📊 TRADES
   Total Trades      : {result.total_trades}
   Winning Trades    : {result.winning_trades}
   Losing Trades     : {result.losing_trades}
   Win Rate          : {result.winrate:.2f}%

💰 PERFORMANCE
   Average Win       : {result.avg_win:.2f}R
   Average Loss      : {result.avg_loss:.2f}R
   Profit Factor     : {result.profit_factor:.2f}
   Expectancy        : {result.expectancy:.3f}R

📉 RISK METRICS
   Max Drawdown      : {result.max_drawdown:.2f}R
   Sharpe Ratio      : {result.sharpe_ratio:.2f}
   Final Equity      : {result.equity_curve[-1]:.2f}R

{'✅ STRATÉGIE PROFITABLE' if result.expectancy > 0 else '❌ STRATÉGIE NON PROFITABLE'}
    """
    return summary
