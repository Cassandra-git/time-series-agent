"""Tests of the anomaly, trend and comparison tools on small known series."""

from datetime import datetime, timedelta
from pathlib import Path

import polars as pl
import pytest
from langchain_core.messages import AIMessage

from services.anomalies import detect_anomalies
from services.trends import analyze_trend, compare_periods
from test_agent import call, csv_path, make_session, tool_results  # noqa: F401 (fixtures)


def write_hourly(tmp_path, values):
    start = datetime(2026, 1, 1)
    path = tmp_path / "hourly.parquet"
    pl.DataFrame({
        "date": [start + timedelta(hours=i) for i in range(len(values))],
        "value": values,
    }).write_parquet(path)
    return path


def test_detect_anomalies_finds_the_spike(tmp_path):
    values = [10.0, 11.0] * 30
    values[40] = 50.0
    result, fig = detect_anomalies(write_hourly(tmp_path, values), "value", "date")

    assert result["anomaly_count"] == 1
    assert result["strongest_anomalies"][0]["time"] == "2026-01-02 16:00:00"
    assert len(fig.data[1].x) == 1


def test_detect_anomalies_needs_enough_points(tmp_path):
    with pytest.raises(ValueError, match="Not enough values"):
        detect_anomalies(write_hourly(tmp_path, [1.0, 2.0, 3.0]), "value", "date")


def test_analyze_trend_finds_the_slope(tmp_path):
    # +0.5 per hour = +12 per day, with one missing value
    values = [0.5 * i for i in range(48)]
    values[10] = None
    result, _ = analyze_trend(write_hourly(tmp_path, values), "value", "date")

    assert result["direction"] == "increasing"
    assert result["slope"] == pytest.approx(12)
    assert result["slope_unit"] == "per day"


def test_analyze_trend_with_numeric_time(tmp_path):
    path = tmp_path / "cycles.parquet"
    pl.DataFrame({"cycle": [1, 2, 3, 4], "value": [8.0, 6.0, 4.0, 2.0]}).write_parquet(path)
    result, _ = analyze_trend(path, "value", "cycle")

    assert result["direction"] == "decreasing"
    assert result["slope"] == pytest.approx(-2)


def test_analyze_trend_on_a_flat_signal(tmp_path):
    result, _ = analyze_trend(write_hourly(tmp_path, [5.0] * 10), "value", "date")
    assert result["direction"] == "no clear linear trend"


def test_compare_periods(tmp_path):
    path = write_hourly(tmp_path, [10.0] * 24 + [15.0] * 24)
    result = compare_periods(
        path, "value", "date", "2026-01-01", "2026-01-01", "2026-01-02", "2026-01-02")

    assert result["period_a"]["count"] == 24
    assert result["period_b"]["mean"] == 15
    assert result["mean_change_percent"] == 50


def test_agent_can_use_the_new_tools(make_session, csv_path):  # noqa: F811
    session, _ = make_session(
        call("detect_anomalies", "c1", column="pressure", time_col="timestamp", window=3),
        call("analyze_trend", "c2", column="Pressure", time_col="Timestamp"),  # wrong case on purpose
        call("compare_periods", "c3", column="pressure", time_col="timestamp",
             start_a="2026-01-01 00:00", end_a="2026-01-01 02:00",
             start_b="2026-01-01 03:00", end_b="2026-01-01 05:00"),
        AIMessage(content="Terminé."),
    )
    session.load_dataset(str(csv_path))
    turn = session.send("Analyse la pression")

    results = tool_results(session)
    assert results["c1"]["anomaly_count"] == 0
    assert results["c2"]["direction"] == "increasing"
    assert results["c3"]["mean_difference"] == pytest.approx(0.3)
    assert all(Path(figure).is_file() for figure in turn.figures)
    assert len(turn.figures) == 2
