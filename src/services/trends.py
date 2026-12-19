import numpy as np
import pandas as pd
import plotly.graph_objects as go

from services.plotting import check_numeric, load_data

MIN_R2 = 0.1  # below this value, the line explains too little to call it a trend


def analyze_trend(parquet_path, column, time_col):
    """Fit a straight line on a column. Returns a summary and a figure."""
    df = load_data(parquet_path, time_col, columns=[column]).dropna()
    check_numeric(df, [column])

    time = df[time_col]
    x = time - time.min()
    unit = time_col
    if pd.api.types.is_datetime64_any_dtype(time):
        x = x.dt.total_seconds() / 86400  # seconds to days
        unit = "day"
    if x.nunique() < 3:
        raise ValueError("At least 3 different times are needed to compute a trend.")

    y = df[column]
    slope, intercept = np.polyfit(x, y, 1)
    line = slope * x + intercept
    total = ((y - y.mean()) ** 2).sum()
    r2 = 1 - ((y - line) ** 2).sum() / total if total > 0 else 0.0

    if r2 < MIN_R2:
        direction = "no clear linear trend"
    else:
        direction = "increasing" if slope > 0 else "decreasing"

    fig = go.Figure()
    fig.add_trace(go.Scattergl(x=time, y=y, mode="lines", name=column))
    fig.add_trace(go.Scattergl(x=time, y=line, mode="lines", name="Trend"))
    fig.update_layout(title=f"Trend of {column}", xaxis_title=time_col, yaxis_title=column)

    result = {
        "column": column,
        "direction": direction,
        "slope": float(slope),
        "slope_unit": f"per {unit}",
        "r2": round(float(r2), 3),
    }
    return result, fig


def summarize_period(parquet_path, column, time_col, start, end):
    """Basic statistics of a column between two dates."""
    df = load_data(parquet_path, time_col, start, end, columns=[column])
    check_numeric(df, [column])
    values = df[column].dropna()
    if len(values) < 2:
        raise ValueError(f"Not enough values between {start} and {end}.")
    return {
        "start": start,
        "end": end,
        "count": len(values),
        "mean": float(values.mean()),
        "median": float(values.median()),
        "std": float(values.std()),
    }


def compare_periods(parquet_path, column, time_col, start_a, end_a, start_b, end_b):
    """Compare a column between period A and period B."""
    a = summarize_period(parquet_path, column, time_col, start_a, end_a)
    b = summarize_period(parquet_path, column, time_col, start_b, end_b)
    difference = b["mean"] - a["mean"]
    return {
        "column": column,
        "period_a": a,
        "period_b": b,
        "mean_difference": difference,
        # no percentage if the first mean is 0
        "mean_change_percent": round(100 * difference / abs(a["mean"]), 2) if a["mean"] else None,
    }
