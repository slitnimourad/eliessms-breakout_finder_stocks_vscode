# scanner.py
from __future__ import annotations
from typing import List
from src.signals import Signal

def rank(signals: List[Signal]) -> List[Signal]:
    return sorted(signals, key=lambda s: s.score, reverse=True)

def fmt(s: Signal) -> str:
    return (
        f"{s.ticker} | {s.direction} | tf={s.tf} | score={s.score:.2f} | "
        f"break={(s.breakout_pct*100):.2f}% | entry={s.entry:.2f} level={s.level:.2f} | "
        f"VOL={'✅' if s.vol_ok else '❌'} HTF={'✅' if s.htf_ok else '❌'} | {s.reason} | {s.ts}"
    )
