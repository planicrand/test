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
from .web import fetch_csv
from .main import run_dashboard

__all__ = [
    "JGBRecord",
    "load_records",
    "run_dashboard",
    "aggregate_by_maturity",
    "average_yield",
    "outstanding_by_issuance_type",
    "yield_curve_snapshot",
    "build_summary_report",
    "fetch_csv",
]
