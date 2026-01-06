from datetime import date
from threading import Thread
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path

import jgb_platform as platform


def test_load_records(tmp_path: Path):
    sample = tmp_path / "sample.csv"
    sample.write_text(
        """
observation_date,maturity_years,coupon_rate,yield_percent,outstanding_trillion_yen,issuance_type
2024-06-28,10.0,0.10,0.885,108.4,Fixed-Rate
2024-06-28,0.5,0.00,-0.140,33.2,T-Bill
""".strip(),
        encoding="utf-8",
    )

    records = platform.load_records(sample)
    assert len(records) == 2
    assert records[0].observation_date == date(2024, 6, 28)
    assert records[1].issuance_type == "T-Bill"


def test_analytics_and_report():
    data_path = Path(__file__).resolve().parents[1] / "sample_data" / "jgb_sample.csv"
    records = platform.load_records(data_path)

    avg_yield = platform.average_yield(records, issuance_type="Fixed-Rate")
    assert 1.0 < avg_yield < 1.2

    maturity_aggregates = platform.aggregate_by_maturity(records)
    assert 10.0 in maturity_aggregates
    assert maturity_aggregates[10.0]["count"] == 2

    outstanding = platform.outstanding_by_issuance_type(records)
    assert outstanding["Fixed-Rate"] > 350

    curve = platform.yield_curve_snapshot(records)
    assert curve[0][0] == 0.5

    report = platform.build_summary_report(records)
    assert "最新観測日" in report
    assert "利回り曲線" in report


def test_run_dashboard_from_url(tmp_path: Path):
    sample = tmp_path / "remote.csv"
    sample.write_text(
        """
observation_date,maturity_years,coupon_rate,yield_percent,outstanding_trillion_yen,issuance_type
2024-06-28,5.0,0.10,0.520,200.0,Fixed-Rate
2024-06-28,2.0,0.05,0.350,80.0,Floating-Rate
""".strip(),
        encoding="utf-8",
    )

    class Handler(SimpleHTTPRequestHandler):
        def __init__(self, *args, **kwargs):
            super().__init__(*args, directory=tmp_path, **kwargs)

    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    thread = Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        url = f"http://{server.server_address[0]}:{server.server_address[1]}/remote.csv"
        report = platform.run_dashboard(url)
        assert "最新観測日" in report
        assert "利回り曲線" in report
    finally:
        server.shutdown()
        thread.join()
