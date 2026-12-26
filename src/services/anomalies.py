import plotly.graph_objects as go

from services.engines import keep_unit, unit_title
from services.plotting import check_numeric, load_data

MAX_ANOMALIES = 10  # number of anomalies returned in detail


def detect_anomalies(parquet_path, column, time_col, window=24, threshold=3.0, unit_col=None, unit=None):
    """Find the points that are far from the values just before them.

    unit_col / unit: keep only one unit (for example engine_id = 12).
    Returns a summary and a figure with the anomalies in red.
    """
    columns = [column, unit_col] if unit_col else [column]
    df = load_data(parquet_path, time_col, columns=columns).dropna()
    df = keep_unit(df, unit_col, unit)
    check_numeric(df, [column])
    if window < 2:
        raise ValueError("window must be at least 2.")
    if len(df) <= window:
        raise ValueError(f"Not enough values: {len(df)} for a window of {window}.")

    # shift(1): the tested point must not be part of its own reference
    previous = df[column].shift(1).rolling(window)
    std = previous.std()
    std = std.where(std > 0)  # no score if the signal was constant
    df["score"] = (df[column] - previous.mean()) / std

    anomalies = df[df["score"].abs() > threshold]
    strongest = anomalies.sort_values("score", key=abs, ascending=False).head(MAX_ANOMALIES)

    fig = go.Figure()
    fig.add_trace(go.Scattergl(x=df[time_col], y=df[column], mode="lines", name=column))
    fig.add_trace(go.Scattergl(
        x=anomalies[time_col], y=anomalies[column],
        mode="markers", marker_color="red", name="Anomalies",
    ))
    fig.update_layout(title=f"Anomalies in {column}{unit_title(unit_col, unit)}", xaxis_title=time_col, yaxis_title=column)

    result = {
        "column": column,
        "unit": unit,
        "points_checked": int(df["score"].notna().sum()),
        "anomaly_count": len(anomalies),
        "strongest_anomalies": [
            {"time": str(time), "value": float(value), "score": round(float(score), 2)}
            for time, value, score in strongest[[time_col, column, "score"]].itertuples(index=False)
        ],
    }
    return result, fig
