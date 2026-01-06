from __future__ import annotations

from collections import defaultdict
from datetime import date
from statistics import mean
from typing import Dict, Iterable, List, Tuple

from .models import JGBRecord


def aggregate_by_maturity(records: Iterable[JGBRecord]) -> Dict[float, dict[str, float]]:
    """Aggregate yields and outstanding amounts grouped by maturity."""

    grouped: dict[float, list[JGBRecord]] = defaultdict(list)
    for record in records:
        grouped[record.maturity_years].append(record)

    aggregates: dict[float, dict[str, float]] = {}
    for maturity, items in grouped.items():
        aggregates[maturity] = {
            "average_yield": mean(item.yield_percent for item in items),
            "total_outstanding": sum(item.outstanding_trillion_yen for item in items),
            "count": len(items),
        }
    return dict(sorted(aggregates.items(), key=lambda entry: entry[0]))


def average_yield(records: Iterable[JGBRecord], issuance_type: str | None = None) -> float:
    filtered = [
        record
        for record in records
        if issuance_type is None or record.issuance_type.lower() == issuance_type.lower()
    ]
    if not filtered:
        raise ValueError("No records matched the provided filter")
    return mean(record.yield_percent for record in filtered)


def outstanding_by_issuance_type(records: Iterable[JGBRecord]) -> Dict[str, float]:
    totals: dict[str, float] = defaultdict(float)
    for record in records:
        totals[record.issuance_type] += record.outstanding_trillion_yen
    return dict(sorted(totals.items(), key=lambda entry: entry[0]))


def yield_curve_snapshot(records: List[JGBRecord], as_of: date | None = None) -> List[Tuple[float, float]]:
    """Return a yield curve (maturity, yield) for a given observation date.

    If ``as_of`` is not provided, the most recent observation date in the dataset is used.
    """

    if not records:
        return []

    target_date = as_of or max(record.observation_date for record in records)
    filtered = [record for record in records if record.observation_date == target_date]
    if not filtered:
        return []

    curve = sorted(
        [(record.maturity_years, record.yield_percent) for record in filtered],
        key=lambda pair: pair[0],
    )
    return curve
