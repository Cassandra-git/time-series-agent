"""Tests of the engine tools on a small invented fleet of 3 engines."""

from pathlib import Path

import polars as pl
import pytest
from langchain_core.messages import AIMessage

from services.anomalies import detect_anomalies
from services.engines import find_wear_sensors, fleet_overview, plot_before_failure
from services.trends import analyze_trend, compare_periods
from test_agent import call, make_session, tool_results  # noqa: F401 (fixtures)

LIVES = {1: 20, 2: 30, 3: 40}


def fleet_rows():
    """Engine e lives LIVES[e] cycles. 'temp' rises with wear, 'setting' is constant."""
    rows = {"engine_id": [], "cycle": [], "temp": [], "setting": [], "noise": []}
    for engine, life in LIVES.items():
        for cycle in range(1, life + 1):
            rows["engine_id"].append(engine)
            rows["cycle"].append(cycle)
            rows["temp"].append(500 + 10 * engine + 20 * cycle / life)
            rows["setting"].append(100.0)
            rows["noise"].append(float((cycle * 7) % 5))
    return rows


@pytest.fixture
def fleet(tmp_path) -> Path:
    path = tmp_path / "fleet.parquet"
    pl.DataFrame(fleet_rows()).write_parquet(path)
    return path


def test_fleet_overview(fleet):
    result, fig = fleet_overview(fleet, "engine_id", "cycle")

    assert result["unit_count"] == 3
    assert result["shortest_life"] == {"unit": 1, "cycle": 20}
    assert result["longest_life"] == {"unit": 3, "cycle": 40}
    assert result["mean_life"] == 30
    assert result["constant_columns"] == ["setting"]
    assert len(fig.data[0].x) == 3


def test_wear_sensor_comes_first(fleet):
    result, _ = find_wear_sensors(fleet, "engine_id", "cycle")

    assert result["most_related"][0]["column"] == "temp"
    assert result["most_related"][0]["direction"] == "increases"
    assert "setting" not in [item["column"] for item in result["most_related"]]


def test_curves_end_at_the_failure(fleet):
    result, fig = plot_before_failure(fleet, "temp", "engine_id", "cycle", [1, 3])

    assert result["units"] == [1, 3]
    assert min(fig.data[0].x) == -19 and max(fig.data[0].x) == 0
    assert min(fig.data[1].x) == -39 and max(fig.data[1].x) == 0


def test_filter_keeps_one_engine(fleet):
    trend, _ = analyze_trend(fleet, "temp", "cycle", unit_col="engine_id", unit=2)
    assert trend["unit"] == 2
    assert trend["slope"] == pytest.approx(20 / 30)
    assert trend["r2"] == pytest.approx(1)

    anomalies, _ = detect_anomalies(fleet, "temp", "cycle", window=5, unit_col="engine_id", unit=3)
    assert anomalies["points_checked"] == 40 - 5

    comparison = compare_periods(fleet, "temp", "cycle", "1", "10", "21", "30", unit_col="engine_id", unit=2)
    assert comparison["period_a"]["count"] == 10

    with pytest.raises(ValueError, match="Unit 9 not found"):
        analyze_trend(fleet, "temp", "cycle", unit_col="engine_id", unit=9)


def test_agent_can_use_the_engine_tools(make_session, tmp_path):  # noqa: F811
    path = tmp_path / "fleet.csv"
    pl.DataFrame(fleet_rows()).write_csv(path)
    session, _ = make_session(
        call("fleet_overview", "c1", unit_col="engine_id", time_col="cycle"),
        call("find_wear_sensors", "c2", unit_col="Engine_ID", time_col="cycle"),  # wrong case on purpose
        call("plot_before_failure", "c3", column="temp", unit_col="engine_id", time_col="cycle"),
        call("analyze_trend", "c4", column="temp", time_col="cycle", unit_col="engine_id", unit=1),
        AIMessage(content="Done."),
    )
    session.load_dataset(str(path))
    turn = session.send("Describe the engines")

    results = tool_results(session)
    assert results["c1"]["unit_count"] == 3
    assert results["c2"]["most_related"][0]["column"] == "temp"
    assert results["c3"]["units"] == [1, 2, 3]
    assert results["c4"]["unit"] == 1
    assert len(turn.figures) == 4
