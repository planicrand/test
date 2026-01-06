from __future__ import annotations

from pathlib import Path

from .ingestion import load_records
from .report import build_summary_report


def run_dashboard(csv_path: str | None = None) -> str:
    data_path = Path(csv_path or Path(__file__).resolve().parent.parent / "sample_data" / "jgb_sample.csv")
    records = load_records(data_path)
    return build_summary_report(records)


if __name__ == "__main__":
    print(run_dashboard())
