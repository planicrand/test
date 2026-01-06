from __future__ import annotations

from dataclasses import dataclass
from datetime import date


@dataclass(frozen=True)
class JGBRecord:
    """Represents a single Japanese government bond observation."""

    observation_date: date
    maturity_years: float
    coupon_rate: float
    yield_percent: float
    outstanding_trillion_yen: float
    issuance_type: str
