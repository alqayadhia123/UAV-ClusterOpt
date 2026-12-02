"""Plotly visualizations for sensor fields, routes, and Pareto fronts."""
from __future__ import annotations
import numpy as np
import plotly.graph_objects as go
from .models import SensorField

def field_figure(field: SensorField, centers: np.ndarray | None = None,
                 route: np.ndarray | None = None):
    fig = go.Figure()
    fig.add_trace(go.Scatter3d(x=field.sensors[:, 0], y=field.sensors[:, 1],
        z=field.sensors[:, 2], mode="markers", name="Sensors", marker={"size": 4}))
    fig.add_trace(go.Scatter3d(x=[field.station[0]], y=[field.station[1]],
        z=[field.station[2]], mode="markers", name="Charging station",
        marker={"size": 8, "symbol": "diamond"}))
    if centers is not None:
        centers = np.asarray(centers)
        fig.add_trace(go.Scatter3d(x=centers[:, 0], y=centers[:, 1], z=centers[:, 2],
            mode="markers", name="Cluster centers", marker={"size": 7, "symbol": "x"}))
    if route is not None:
        route = np.asarray(route)
        fig.add_trace(go.Scatter3d(x=route[:, 0], y=route[:, 1], z=route[:, 2],
            mode="lines+markers", name="UAV route", line={"width": 4}))
    fig.update_layout(scene={"xaxis_title": "X (m)", "yaxis_title": "Y (m)",
                             "zaxis_title": "Z (m)"})
    return fig

def pareto_figure(metrics: list[dict[str, float]]):
    fig = go.Figure()
    if metrics:
        fig.add_trace(go.Scatter3d(x=[m["distance_m"] for m in metrics],
            y=[m["time_s"] for m in metrics], z=[m["energy_wh"] for m in metrics],
            mode="markers", name="Pareto solutions"))
    fig.update_layout(scene={"xaxis_title": "Distance (m)", "yaxis_title": "Mission time (s)",
                             "zaxis_title": "Energy (Wh)"})
    return fig
