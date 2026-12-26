"""Anomaly, trend and comparison tools for the agent."""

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


@tool
def detect_anomalies(
    column: str, time_col: str, state: State, window: int = 24, threshold: float = 3.0
) -> dict:
    """Find unusual points (spikes, drops) in a numeric column and plot them.

    Each point is compared with the `window` points before it. A higher
    threshold gives fewer anomalies.
    """
    data = _dataset(state)
    result, fig = anomalies.detect_anomalies(
        data, _column(data, column), _column(data, time_col), window, threshold)
    path = save_figure(fig, _output_dir(), "anomalies")
    return {**result, "figure_path": str(path)}


@tool
def analyze_trend(column: str, time_col: str, state: State) -> dict:
    """Tell if a numeric column increases or decreases over the whole file, and plot the trend line."""
    data = _dataset(state)
    result, fig = trends.analyze_trend(data, _column(data, column), _column(data, time_col))
    path = save_figure(fig, _output_dir(), "trend")
    return {**result, "figure_path": str(path)}


@tool
def compare_periods(
    column: str, time_col: str, start_a: str, end_a: str, start_b: str, end_b: str, state: State
) -> dict:
    """Compare a numeric column between two periods (mean, median, std, change in %).

    Dates are 'YYYY-MM-DD' or 'YYYY-MM-DD HH:MM:SS'. A date-only end includes the whole day.
    """
    data = _dataset(state)
    return trends.compare_periods(
        data, _column(data, column), _column(data, time_col), start_a, end_a, start_b, end_b)
