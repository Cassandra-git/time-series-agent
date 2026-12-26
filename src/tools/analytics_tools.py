"""Anomaly, trend and comparison tools for the agent (optionally for one engine)."""

from typing import Annotated

from langchain_core.tools import tool
from langgraph.prebuilt import InjectedState

from services import anomalies, trends
from services.data_loader import scan_dataset
from services.plotting import save_figure
from tools.visualisation_tools import _output_dir

State = Annotated[dict, InjectedState]


def _dataset(state):
    if not state.get("dataset_path"):
        raise ValueError("No dataset is loaded. Ask the user for a file.")
    return state["dataset_path"]


def _column(path, name):
    """Find the exact column name, ignoring upper/lower case ("Date" -> "date")."""
    columns = scan_dataset(path).collect_schema().names()
    matches = [c for c in columns if c.lower() == name.lower()]
    if name in columns or len(matches) != 1:
        return name
    return matches[0]


def _unit_col(path, name):
    return _column(path, name) if name else None


@tool
def detect_anomalies(
    column: str, time_col: str, state: State, window: int = 24, threshold: float = 3.0,
    unit_col: str | None = None, unit: int | None = None,
) -> dict:
    """Find unusual points (spikes, drops) in a numeric column and plot them.

    Each point is compared with the `window` points before it. A higher
    threshold gives fewer anomalies. To analyse one engine (or machine),
    give unit_col (e.g. engine_id) and unit (e.g. 12).
    """
    data = _dataset(state)
    result, fig = anomalies.detect_anomalies(
        data, _column(data, column), _column(data, time_col), window, threshold,
        _unit_col(data, unit_col), unit)
    path = save_figure(fig, _output_dir(), "anomalies")
    return {**result, "figure_path": str(path)}


@tool
def analyze_trend(
    column: str, time_col: str, state: State, unit_col: str | None = None, unit: int | None = None
) -> dict:
    """Tell if a numeric column increases or decreases over time, and plot the trend line.

    To analyse one engine (or machine), give unit_col (e.g. engine_id) and unit (e.g. 12).
    """
    data = _dataset(state)
    result, fig = trends.analyze_trend(
        data, _column(data, column), _column(data, time_col), _unit_col(data, unit_col), unit)
    path = save_figure(fig, _output_dir(), "trend")
    return {**result, "figure_path": str(path)}


@tool
def compare_periods(
    column: str, time_col: str, start_a: str, end_a: str, start_b: str, end_b: str, state: State,
    unit_col: str | None = None, unit: int | None = None,
) -> dict:
    """Compare a numeric column between two periods (mean, median, std, change in %).

    Dates are 'YYYY-MM-DD' or 'YYYY-MM-DD HH:MM:SS'. A date-only end includes the whole day.
    If the time column is a cycle number, give cycles (e.g. '1' to '50').
    To analyse one engine (or machine), give unit_col (e.g. engine_id) and unit (e.g. 12).
    """
    data = _dataset(state)
    return trends.compare_periods(
        data, _column(data, column), _column(data, time_col), start_a, end_a, start_b, end_b,
        _unit_col(data, unit_col), unit)
