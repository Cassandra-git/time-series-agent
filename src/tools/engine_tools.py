"""Tools for datasets with several engines (or machines) followed until failure."""

from langchain_core.tools import tool

from services import engines
from services.plotting import save_figure
from tools.analytics_tools import State, _column, _dataset
from tools.visualisation_tools import _output_dir


@tool
def fleet_overview(unit_col: str, time_col: str, state: State) -> dict:
    """Describe a dataset with several engines: how many, life length of each, constant columns.

    unit_col is the engine id column (e.g. engine_id), time_col the cycle column (e.g. cycle).
    Constant columns carry no information and can be ignored.
    """
    data = _dataset(state)
    result, fig = engines.fleet_overview(data, _column(data, unit_col), _column(data, time_col))
    path = save_figure(fig, _output_dir(), "fleet")
    return {**result, "figure_path": str(path)}


@tool
def find_wear_sensors(unit_col: str, time_col: str, state: State) -> dict:
    """Find which sensors change the most as the engines wear out, and plot the ranking.

    Each engine is assumed to run until failure. A correlation close to 1 or -1
    means the sensor rises or falls steadily with wear.
    """
    data = _dataset(state)
    result, fig = engines.find_wear_sensors(data, _column(data, unit_col), _column(data, time_col))
    path = save_figure(fig, _output_dir(), "wear")
    return {**result, "figure_path": str(path)}


@tool
def plot_before_failure(
    column: str, unit_col: str, time_col: str, state: State, units: list[int] | None = None
) -> dict:
    """Plot a sensor for several engines, aligned on their failure (x = cycles before failure).

    units: engine ids to draw (at most 10). By default the first 5 engines.
    """
    data = _dataset(state)
    result, fig = engines.plot_before_failure(
        data, _column(data, column), _column(data, unit_col), _column(data, time_col), units)
    path = save_figure(fig, _output_dir(), "before_failure")
    return {**result, "figure_path": str(path)}
