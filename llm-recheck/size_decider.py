from __future__ import annotations

from dataclasses import dataclass
import fracs
from fracs import frac, Frac, div
from typing import Iterable, NamedTuple, Optional, Tuple

Size = int
Borderline = Optional[Size]  # opposite adjacent size, or None

S_60 = 0
S_70 = 1
S_80 = 2
S_99 = 3

SIZE_IDX = {60: 0, 70: 1, 80: 2, 99: 3}
IDX_TO_SIZE = (60, 70, 80, 99)

class ModelSizeScore(NamedTuple):
    """Result from model_size_score aggregation."""
    size: Size # upper medium
    lower: fracs.Rational   # fraction of mass strictly below chosen size
    higher: fracs.Rational  # fraction of mass strictly above chosen size
    score: fracs.Rational # simple average
    mass: Tuple[fracs.Rational, fracs.Rational, fracs.Rational, fracs.Rational]  # [S_60, S_70, S_80, S_99]

def model_size_score(rows: Iterable[Tuple[int, Size, Borderline]]) -> ModelSizeScore:
    """
    Reduce multiple runs for a model for a gid into:
      - size: {60,70,80,99} via weighted upper-median (cumulative >= half from top)
      - higher: fraction of mass strictly above chosen size
      - lower: fraction of mass strictly below chosen size

    Input rows: iterable of (count, size, borderline)
      - size is the "winning" side
      - borderline is the opposite adjacent size (e.g. size=60, borderline=70) or None
      - all inputs are assumed valid
    """
    mass = [0, 0, 0, 0]  # [S_60, S_70, S_80, S_99]
    total = 0

    for cnt, size, borderline in rows:
        c = frac(cnt)
        total += c
        if borderline is None:
            mass[SIZE_IDX[size]] += c
        else:
            mass[SIZE_IDX[size]] += frac(2,3) * c
            mass[SIZE_IDX[borderline]] += frac(1,3) * c
    if total == 0:
        raise ValueError

    for i in range(4):
        mass[i] = frac(mass[i], total)

    # Weighted upper-median on ordered sizes (99 > 80 > 70 > 60)
    cumulative = 0
    chosen = None
    for idx in reversed(range(4)):
        cumulative += mass[idx]
        if cumulative >= frac('1/2'):
            chosen = idx
            break
    if chosen is None:
        raise ValueError

    # Compute higher and lower fractions
    higher = cumulative - mass[chosen]
    lower = 1 - cumulative

    # Alternative method, simple average
    score = 60*mass[S_60] + 70*mass[S_70] + 80*mass[S_80] + 90*mass[S_99]

    return ModelSizeScore(IDX_TO_SIZE[chosen], lower, higher, score, tuple(mass))
