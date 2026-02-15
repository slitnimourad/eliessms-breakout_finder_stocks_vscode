# session_filters.py
from __future__ import annotations
import pandas as pd

def _ensure_tz(df: pd.DataFrame, tz: str) -> pd.DataFrame:
    """
    yfinance renvoie parfois un index naive (sans tz).
    On le convertit proprement en America/New_York.
    Hypothèse: si naive, on l'interprète en UTC (souvent vrai pour intraday).
    """
    df = df.copy()
    idx = df.index
    if idx.tz is None:
        # Hypothèse standard pour intraday: timestamps en UTC
        df.index = df.index.tz_localize("UTC").tz_convert(tz)
    else:
        df.index = df.index.tz_convert(tz)
    return df

def filter_us_sessions(df: pd.DataFrame, tz: str,
                       include_premarket: bool,
                       include_rth: bool,
                       include_afterhours: bool,
                       ignore_first_minutes_rth: int = 0) -> pd.DataFrame:
    """
    Garde uniquement les bougies correspondant aux sessions US sélectionnées.
    """
    if df is None or len(df) == 0:
        return df

    df = _ensure_tz(df, tz)

    masks = []
    # Premarket 04:00–09:30
    if include_premarket:
        masks.append(_between(df, "04:00", "09:30"))
    # RTH 09:30–16:00 (option: ignorer les premières minutes)
    if include_rth:
        rth = _between(df, "09:30", "16:00")
        if ignore_first_minutes_rth and ignore_first_minutes_rth > 0:
            start_block_end = (pd.Timestamp("09:30", tz=tz) + pd.Timedelta(minutes=ignore_first_minutes_rth)).time()
            # enlève 09:30 -> 09:30+N
            rth = rth[~(rth.index.time < start_block_end)]
        masks.append(rth)

    # After-hours 16:00–20:00
    if include_afterhours:
        masks.append(_between(df, "16:00", "20:00"))

    if not masks:
        return df  # rien filtré

    combined = pd.concat(masks).sort_index()
    combined = combined[~combined.index.duplicated(keep="last")]
    return combined

def _between(df: pd.DataFrame, start: str, end: str) -> pd.DataFrame:
    # between_time marche si index tz-aware
    return df.between_time(start, end, inclusive="left")
