from __future__ import annotations

from collections import Counter
from datetime import date
from textwrap import dedent
from typing import Iterable

from .analytics import aggregate_by_maturity, outstanding_by_issuance_type, yield_curve_snapshot
from .models import JGBRecord


def build_summary_report(records: Iterable[JGBRecord]) -> str:
    items = list(records)
    if not items:
        return "No JGB observations available."

    latest_date = max(record.observation_date for record in items)
    maturity_stats = aggregate_by_maturity(items)
    outstanding = outstanding_by_issuance_type(items)
    curve = yield_curve_snapshot(items, as_of=latest_date)
    issuance_counts = Counter(record.issuance_type for record in items)

    maturity_lines = [
        f"  {maturity:>4.1f}年: 平均利回り {stats['average_yield']:.3f}% / 発行残高 {stats['total_outstanding']:.2f}兆円"
        for maturity, stats in maturity_stats.items()
    ]

    outstanding_lines = [
        f"  {issuance}: {total:.2f}兆円 ({issuance_counts[issuance]}本)"
        for issuance, total in outstanding.items()
    ]

    curve_lines = [
        f"  {maturity:>4.1f}年: {yield_pct:.3f}%" for maturity, yield_pct in curve
    ]

    report = dedent(
        f"""
        日本国債 総合ダッシュボード
        最新観測日: {latest_date.isoformat()}

        残存期間別サマリー:
{chr(10).join(maturity_lines)}

        種類別発行残高:
{chr(10).join(outstanding_lines)}

        最新利回り曲線:
{chr(10).join(curve_lines)}
        """
    ).strip()

    return report
