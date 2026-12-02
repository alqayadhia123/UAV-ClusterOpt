"""Simplified, explicit route kinematics and energy accounting.

This is a parametric research model, not a certified propulsion model.
"""
from __future__ import annotations
import numpy as np
from .models import AircraftModel, MissionMetrics

def _turn_angles(route: np.ndarray) -> np.ndarray:
    if len(route) < 3:
        return np.empty(0)
    angles = []
    for i in range(1, len(route) - 1):
        a, b = route[i] - route[i - 1], route[i + 1] - route[i]
        na, nb = np.linalg.norm(a), np.linalg.norm(b)
        if na == 0 or nb == 0:
            angles.append(0.0)
        else:
            cosine = np.clip(np.dot(a, b) / (na * nb), -1.0, 1.0)
            angles.append(float(np.arccos(cosine)))
    return np.asarray(angles)

def evaluate_route(route: np.ndarray, aircraft: AircraftModel,
                   sensors: np.ndarray | None = None) -> MissionMetrics:
    """Evaluate a station-closed route; route must include station at both ends."""
    route = np.asarray(route, dtype=float)
    if route.ndim != 2 or route.shape[1] != 3 or len(route) < 2:
        raise ValueError("route must have shape (n>=2, 3).")
    if not np.isfinite(route).all():
        raise ValueError("route coordinates must be finite.")
    if not np.allclose(route[0], route[-1]):
        raise ValueError("Route must start and end at the same charging station.")
    segments = np.diff(route, axis=0)
    lengths = np.linalg.norm(segments, axis=1)
    distance = float(lengths.sum())
    dz = np.diff(route[:, 2])
    climb_m = float(np.clip(dz, 0, None).sum())
    flight_time = distance / aircraft.cruise_speed_mps
    hover_time = float(len(route) - 2) * aircraft.collection_time_s
    cruise_energy = aircraft.cruise_power_w * flight_time / 3600.0
    turn_energy = float(_turn_angles(route).sum()) * aircraft.turn_energy_wh_per_rad
    climb_energy = climb_m * aircraft.climb_energy_wh_per_m
    hover_energy = aircraft.hover_power_w * hover_time / 3600.0
    total_energy = cruise_energy + turn_energy + climb_energy + hover_energy
    altitude_ok = bool(np.all(route[:, 2] >= aircraft.min_altitude_m)
                        and np.all(route[:, 2] <= aircraft.max_altitude_m))
    coverage = 1.0
    if sensors is not None:
        from .clustering import coverage_assignment
        waypoints = route[1:-1] if len(route) > 2 else route[:1]
        _, coverage = coverage_assignment(np.asarray(sensors, dtype=float), waypoints,
                                          aircraft.sensing_radius_m)
    return MissionMetrics(distance_m=distance, flight_time_s=float(flight_time),
        hover_time_s=hover_time, cruise_energy_wh=float(cruise_energy),
        turn_energy_wh=float(turn_energy), climb_energy_wh=float(climb_energy),
        hover_energy_wh=float(hover_energy), total_energy_wh=float(total_energy),
        feasible_battery=bool(total_energy <= aircraft.mission_energy_limit_wh),
        altitude_feasible=altitude_ok, coverage_ratio=coverage)
