"""Analyses for datasets with several units (engines, machines...) followed over time.

Example: C-MAPSS, where each engine (engine_id) is followed cycle by cycle
until it fails. These functions assume this "run-to-failure" case: the last
cycle of a unit is the moment it failed.
"""

import pandas as pd
import plotly.graph_objects as go

from services.plotting import check_numeric, load_data

MIN_STD = 1e-3       # below this, a column is considered constant
DEFAULT_UNITS = 5    # number of units drawn when none are given
MAX_UNITS = 10       # more curves than this are unreadable


def to_python(value):
    """numpy number -> plain Python number, so the result can be sent as JSON."""
    return value.item() if hasattr(value, "item") else value


def keep_unit(df, unit_col, unit):
    """Keep only the rows of one unit (for example engine 12)."""
    if unit_col is None or unit is None:
        return df
    rows = df[df[unit_col] == unit]
    if rows.empty:
        units = sorted(df[unit_col].unique())
        raise ValueError(f"Unit {unit} not found in {unit_col}. Units go from {units[0]} to {units[-1]}.")
    return rows


def unit_title(unit_col, unit):
    """Text added to chart titles, for example ' (engine_id = 12)'."""
    return f" ({unit_col} = {unit})" if unit_col and unit is not None else ""


def life_lengths(df, unit_col, time_col):
    """Last time value of each unit, which is its life length."""
    return df.groupby(unit_col)[time_col].max()


def numeric_columns(df, unit_col, time_col):
    """Numeric columns that are not the unit or the time column."""
    return [
        c for c in df.select_dtypes("number").columns
        if c not in (unit_col, time_col)
    ]


def fleet_overview(parquet_path, unit_col, time_col):
    """Number of units, their life lengths and the constant columns."""
    df = load_data(parquet_path)
    check_numeric(df, [time_col])
    lives = life_lengths(df, unit_col, time_col)

    columns = numeric_columns(df, unit_col, time_col)
    constant = [c for c in columns if df[c].std() < MIN_STD]

    fig = go.Figure(go.Histogram(x=lives, nbinsx=20))
    fig.update_layout(
        title=f"Life length of each {unit_col}",
        xaxis_title=f"Last {time_col}", yaxis_title="Number of units",
    )

    result = {
        "unit_count": len(lives),
        "row_count": len(df),
        "shortest_life": {"unit": to_python(lives.idxmin()), time_col: to_python(lives.min())},
        "longest_life": {"unit": to_python(lives.idxmax()), time_col: to_python(lives.max())},
        "mean_life": round(float(lives.mean()), 1),
        "constant_columns": constant,
        "useful_columns": [c for c in columns if c not in constant],
    }
    return result, fig


def find_wear_sensors(parquet_path, unit_col, time_col, top=10):
    """Rank the columns by how much they follow the wear of the units.

    The wear is measured by the life fraction: time / last time of the unit,
    from 0 (new) to 1 (failure). A correlation close to 1 or -1 means the
    column changes steadily as the unit gets worn.
    """
    df = load_data(parquet_path)
    check_numeric(df, [time_col])
    lives = df[unit_col].map(life_lengths(df, unit_col, time_col))
    life_fraction = df[time_col] / lives

    ranking = []
    for column in numeric_columns(df, unit_col, time_col):
        if df[column].std() < MIN_STD:
            continue  # a constant column says nothing about wear
        corr = df[column].corr(life_fraction)
        ranking.append({
            "column": column,
            "correlation": round(float(corr), 3),
            "direction": "increases" if corr > 0 else "decreases",
        })
    if not ranking:
        raise ValueError("No numeric column changes in this dataset.")
    ranking.sort(key=lambda item: abs(item["correlation"]), reverse=True)

    fig = go.Figure(go.Bar(
        x=[item["correlation"] for item in ranking],
        y=[item["column"] for item in ranking],
        orientation="h",
    ))
    fig.update_layout(
        title="Correlation of each column with wear (life fraction)",
        xaxis_title="Correlation", yaxis_title="Column", yaxis_autorange="reversed",
    )

    result = {
        "method": "correlation between each column and the life fraction (0 = new, 1 = failure)",
        "most_related": ranking[:top],
        "least_related": [item["column"] for item in ranking[top:]],
    }
    return result, fig


def plot_before_failure(parquet_path, column, unit_col, time_col, units=None):
    """Draw a column for several units, aligned on their last time value.

    The x axis is the number of cycles before the failure: -50 means
    50 cycles before the end, 0 is the failure. All curves end at 0.
    """
    df = load_data(parquet_path, time_col, columns=[column, unit_col])
    check_numeric(df, [column, time_col])
    if not units:
        units = sorted(df[unit_col].unique())[:DEFAULT_UNITS]
    if len(units) > MAX_UNITS:
        raise ValueError(f"At most {MAX_UNITS} units can be drawn at once.")

    fig = go.Figure()
    for unit in units:
        rows = keep_unit(df, unit_col, unit).sort_values(time_col)
        before_end = rows[time_col] - rows[time_col].max()
        fig.add_trace(go.Scattergl(x=before_end, y=rows[column], mode="lines", name=f"{unit_col} {unit}"))
    fig.update_layout(
        title=f"{column} before failure",
        xaxis_title=f"{time_col} before failure (0 = failure)", yaxis_title=column,
    )

    result = {"column": column, "units": [to_python(u) for u in units]}
    return result, fig
