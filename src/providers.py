# providers.py
from __future__ import annotations
from dataclasses import dataclass
from typing import Dict
import pandas as pd
import yfinance as yf
from datetime import datetime, timedelta

_YF_INTERVALS = {
    "5m": "5m",
    "15m": "15m",
    "60m": "60m",
    "1d": "1d",
    "1wk": "1wk",
}

@dataclass
class DataBundle:
    ticker: str
    frames: Dict[str, pd.DataFrame]  # tf -> df

class YFinanceProvider:
    def fetch(self, ticker: str, tfs: list[str], intraday_days: int, daily_years: int) -> DataBundle:
        frames: Dict[str, pd.DataFrame] = {}
        for tf in tfs:
            interval = _YF_INTERVALS[tf]
            if tf in ("5m", "15m", "60m"):
                start = datetime.utcnow() - timedelta(days=intraday_days)
                df = yf.download(ticker, interval=interval, start=start, progress=False, auto_adjust=False)
            else:
                start = datetime.utcnow() - timedelta(days=365 * daily_years)
                df = yf.download(ticker, interval=interval, start=start, progress=False, auto_adjust=False)

            df = _normalize_yf(df)
            if len(df) > 0:
                frames[tf] = df
        return DataBundle(ticker=ticker, frames=frames)

def _normalize_yf(df: pd.DataFrame) -> pd.DataFrame:
    """Normalise un DataFrame yfinance en renommant les colonnes."""
    if df is None or len(df) == 0:
        return pd.DataFrame()

    df = df.copy()
    
    # Si colonnes multi-index (ex: ('Close', 'AAPL')), aplatir
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)
    
    # Renommer les colonnes en minuscules
    df.columns = [str(col).lower().replace(" ", "_") for col in df.columns]
    
    # Mapping standard
    rename_map = {}
    for col in df.columns:
        if 'open' in col:
            rename_map[col] = 'open'
        elif 'high' in col:
            rename_map[col] = 'high'
        elif 'low' in col:
            rename_map[col] = 'low'
        elif 'close' in col and 'adj' not in col:
            rename_map[col] = 'close'
        elif 'volume' in col:
            rename_map[col] = 'volume'
    
    df.rename(columns=rename_map, inplace=True)
    
    # Garder uniquement les colonnes standard
    keep = [c for c in ['open', 'high', 'low', 'close', 'volume'] if c in df.columns]
    if not keep:
        return pd.DataFrame()
    
    df = df[keep].dropna()
    
    # Convertir l'index en datetime
    if not isinstance(df.index, pd.DatetimeIndex):
        df.index = pd.to_datetime(df.index)
    
    return df
    # yfinance colonnes: Open High Low Close Adj Close Volume
    cols = {c.lower().replace(" ", "_"): c for c in df.columns}
    # rename standard
    mapping = {}
    for std in ["open", "high", "low", "close", "volume"]:
        # find case-insensitive
        for c in df.columns:
            if c.lower() == std:
                mapping[c] = std
    df.rename(columns=mapping, inplace=True)

    # Certains retours mettent "Volume" au lieu de volume etc.
    if "volume" not in df.columns and "Volume" in df.columns:
        df.rename(columns={"Volume": "volume"}, inplace=True)
    if "Open" in df.columns: df.rename(columns={"Open": "open"}, inplace=True)
    if "High" in df.columns: df.rename(columns={"High": "high"}, inplace=True)
    if "Low" in df.columns: df.rename(columns={"Low": "low"}, inplace=True)
    if "Close" in df.columns: df.rename(columns={"Close": "close"}, inplace=True)

    # Nettoyage
    keep = [c for c in ["open", "high", "low", "close", "volume"] if c in df.columns]
    df = df[keep].dropna()
    df.index = pd.to_datetime(df.index)
    return df
