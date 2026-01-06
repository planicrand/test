from __future__ import annotations

import csv
from datetime import datetime
from pathlib import Path
from typing import Iterable, List

from .models import JGBRecord


def _parse_date(value: str) -> datetime.date:
    return datetime.strptime(value, "%Y-%m-%d").date()


def load_records(csv_path: Path | str) -> List[JGBRecord]:
    """Load JGB records from a CSV file.

    Args:
        csv_path: File path to a CSV containing columns: observation_date, maturity_years,
            coupon_rate, yield_percent, outstanding_trillion_yen, issuance_type.

    Returns:
        A list of :class:`JGBRecord` instances.
    """

    path = Path(csv_path)
    if not path.exists():
        raise FileNotFoundError(path)

    records: list[JGBRecord] = []
    with path.open(newline="", encoding="utf-8") as csv_file:
        reader = csv.DictReader(csv_file)
        required_fields = {
            "observation_date",
            "maturity_years",
            "coupon_rate",
            "yield_percent",
            "outstanding_trillion_yen",
            "issuance_type",
        }
        missing_fields = required_fields - set(reader.fieldnames or [])
        if missing_fields:
            raise ValueError(f"CSV is missing required columns: {sorted(missing_fields)}")

        for row in reader:
            records.append(
                JGBRecord(
                    observation_date=_parse_date(row["observation_date"]),
                    maturity_years=float(row["maturity_years"]),
                    coupon_rate=float(row["coupon_rate"]),
                    yield_percent=float(row["yield_percent"]),
                    outstanding_trillion_yen=float(row["outstanding_trillion_yen"]),
                    issuance_type=row["issuance_type"],
                )
            )

    return records


def load_from_rows(rows: Iterable[dict[str, str]]) -> List[JGBRecord]:
    records: list[JGBRecord] = []
    for row in rows:
        records.append(
            JGBRecord(
                observation_date=_parse_date(row["observation_date"]),
                maturity_years=float(row["maturity_years"]),
                coupon_rate=float(row["coupon_rate"]),
                yield_percent=float(row["yield_percent"]),
                outstanding_trillion_yen=float(row["outstanding_trillion_yen"]),
                issuance_type=row["issuance_type"],
            )
        )
    return records
