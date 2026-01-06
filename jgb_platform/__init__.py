"""JGB data platform package."""

from .models import JGBRecord
from .ingestion import load_records
from .analytics import (
    aggregate_by_maturity,
    average_yield,
    outstanding_by_issuance_type,
    yield_curve_snapshot,
)
from .report import build_summary_report

__all__ = [
    "JGBRecord",
    "load_records",
    "aggregate_by_maturity",
    "average_yield",
    "outstanding_by_issuance_type",
    "yield_curve_snapshot",
    "build_summary_report",
]
