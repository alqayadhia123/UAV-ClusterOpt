"""Small reproducible baseline comparison helpers."""
from __future__ import annotations
import time
import numpy as np
from .models import AircraftModel, SensorField
from .optimization import optimize_route, route_from_individual
from .physics import evaluate_route

def nearest_neighbor_order(field: SensorField) -> tuple[int, ...]:
    remaining = set(range(len(field.sensors)))
    current = field.station.copy()
    order = []
    while remaining:
        idx = min(remaining, key=lambda i: float(np.linalg.norm(field.sensors[i] - current)))
        order.append(idx)
        current = field.sensors[idx]
        remaining.remove(idx)
    return tuple(order)

def run_benchmark(field: SensorField, aircraft: AircraftModel, seed: int = 42):
    start = time.perf_counter()
    baseline_order = nearest_neighbor_order(field)
    baseline_route = np.vstack([field.station, field.sensors[list(baseline_order)], field.station])
    baseline_metrics = evaluate_route(baseline_route, aircraft)
    baseline_seconds = time.perf_counter() - start
    start = time.perf_counter()
    pareto = optimize_route(field, aircraft, population_size=40, generations=40,
                            seed=seed, n_clusters=min(5, len(field.sensors)))
    optimized_seconds = time.perf_counter() - start
    optimized = []
    for individual in pareto:
        metrics = evaluate_route(route_from_individual(individual, field), aircraft)
        optimized.append({"energy_wh": metrics.total_energy_wh, "time_s": metrics.total_time_s,
                          "distance_m": metrics.distance_m})
    return {"baseline": {"energy_wh": baseline_metrics.total_energy_wh,
            "time_s": baseline_metrics.total_time_s, "distance_m": baseline_metrics.distance_m,
            "feasible": baseline_metrics.feasible_battery and baseline_metrics.altitude_feasible,
            "runtime_s": baseline_seconds}, "pareto": optimized,
            "optimizer_runtime_s": optimized_seconds, "seed": seed}
