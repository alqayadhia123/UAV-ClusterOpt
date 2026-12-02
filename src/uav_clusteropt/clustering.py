"""3D K-Means clustering, Elbow diagnostics, and sensor-level coverage."""
from __future__ import annotations
import numpy as np
from sklearn.cluster import KMeans
from .models import SensorField

def elbow_curve(points: np.ndarray, k_values=range(1, 11), seed: int = 42) -> dict[int, float]:
    points = np.asarray(points, dtype=float)
    if points.ndim != 2 or points.shape[1] != 3 or len(points) == 0:
        raise ValueError("points must have shape (n, 3), n > 0.")
    result: dict[int, float] = {}
    for k in k_values:
        if not 1 <= int(k) <= len(points):
            raise ValueError(f"Each k must be between 1 and {len(points)}.")
        model = KMeans(n_clusters=int(k), n_init=10, random_state=seed)
        model.fit(points)
        result[int(k)] = float(model.inertia_)
    return result

def cluster_field(field: SensorField, n_clusters: int, seed: int = 42):
    if not 1 <= n_clusters <= len(field.sensors):
        raise ValueError("n_clusters must be between 1 and number of sensors.")
    model = KMeans(n_clusters=n_clusters, n_init=10, random_state=seed)
    labels = model.fit_predict(field.sensors)
    return labels, model.cluster_centers_, float(model.inertia_)

def coverage_assignment(sensors: np.ndarray, waypoints: np.ndarray, radius_m: float):
    """Return nearest waypoint index per sensor (-1 if uncovered) and coverage ratio."""
    sensors = np.asarray(sensors, dtype=float)
    waypoints = np.asarray(waypoints, dtype=float)
    if sensors.ndim != 2 or sensors.shape[1] != 3 or len(sensors) == 0:
        raise ValueError("sensors must have shape (n, 3), n > 0.")
    if waypoints.ndim != 2 or waypoints.shape[1] != 3 or len(waypoints) == 0:
        raise ValueError("waypoints must have shape (m, 3), m > 0.")
    if radius_m <= 0:
        raise ValueError("radius_m must be positive.")
    distances = np.linalg.norm(sensors[:, None, :] - waypoints[None, :, :], axis=2)
    nearest = distances.argmin(axis=1)
    min_dist = distances[np.arange(len(sensors)), nearest]
    assignment = np.where(min_dist <= radius_m, nearest, -1)
    return assignment, float(np.mean(assignment >= 0))

def build_coverage_waypoints(
    sensors: np.ndarray, radius_m: float, labels: np.ndarray | None = None
) -> np.ndarray:
    """Build compact collection waypoints that cover every sensor.

    For each cluster, use its centroid when it covers all members. Otherwise,
    greedily select sensor locations until all members lie within the sensing radius.
    This deterministic set-cover heuristic is not a globally optimal solver.
    """
    sensors = np.asarray(sensors, dtype=float)
    if sensors.ndim != 2 or sensors.shape[1] != 3 or len(sensors) == 0:
        raise ValueError("sensors must have shape (n, 3), n > 0.")
    if radius_m <= 0:
        raise ValueError("radius_m must be positive.")
    if labels is None:
        labels = np.zeros(len(sensors), dtype=int)
    labels = np.asarray(labels)
    if labels.shape != (len(sensors),):
        raise ValueError("labels must contain one cluster label per sensor.")
    waypoints = []
    for label in np.unique(labels):
        members = sensors[labels == label]
        centroid = members.mean(axis=0)
        if np.all(np.linalg.norm(members - centroid, axis=1) <= radius_m):
            waypoints.append(centroid)
            continue
        uncovered = np.ones(len(members), dtype=bool)
        while uncovered.any():
            remaining = members[uncovered]
            coverage_counts = np.sum(
                np.linalg.norm(remaining[:, None, :] - members[None, :, :], axis=2)
                <= radius_m, axis=0
            )
            candidate = members[int(np.argmax(coverage_counts))]
            waypoints.append(candidate)
            uncovered &= np.linalg.norm(members - candidate, axis=1) > radius_m
    result = np.asarray(waypoints, dtype=float)
    _, ratio = coverage_assignment(sensors, result, radius_m)
    if ratio < 1.0:
        raise RuntimeError("Coverage waypoint construction failed to cover all sensors.")
    return result
