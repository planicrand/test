from __future__ import annotations

from pathlib import Path
from urllib.parse import urlparse

from .ingestion import load_records
from .report import build_summary_report
from .web import fetch_csv


def _is_url(candidate: str | None) -> bool:
    if not candidate:
        return False
    parsed = urlparse(candidate)
    return parsed.scheme in {"http", "https"} and bool(parsed.netloc)


def run_dashboard(csv_path: str | None = None) -> str:
    """Load JGB data from a local path or URL and build a dashboard summary."""

    default_path = Path(__file__).resolve().parent.parent / "sample_data" / "jgb_sample.csv"
    if _is_url(csv_path):
        data_path = fetch_csv(csv_path)
    else:
        data_path = Path(csv_path) if csv_path else default_path

    records = load_records(data_path)
    return build_summary_report(records)


if __name__ == "__main__":
    print(run_dashboard())
