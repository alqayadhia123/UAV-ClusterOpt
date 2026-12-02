"""Permutation-based NSGA-II for small/medium sensor waypoint routing."""
from __future__ import annotations
from dataclasses import dataclass
import numpy as np
from .models import AircraftModel, SensorField
from .physics import evaluate_route
from .clustering import cluster_field, build_coverage_waypoints

@dataclass(frozen=True)
class Individual:
    order: tuple[int, ...]
    objectives: tuple[float, float, float]
    feasible: bool
    waypoints: tuple[tuple[float, float, float], ...] = ()

def _dominates(a: Individual, b: Individual) -> bool:
    av, bv = np.asarray(a.objectives), np.asarray(b.objectives)
    return bool(np.all(av <= bv) and np.any(av < bv))

def nondominated_sort(population: list[Individual]) -> list[list[int]]:
    dominates = [[] for _ in population]
    dominated_count = [0] * len(population)
    fronts: list[list[int]] = [[]]
    for p, a in enumerate(population):
        for q, b in enumerate(population):
            if p == q:
                continue
            if _dominates(a, b):
                dominates[p].append(q)
            elif _dominates(b, a):
                dominated_count[p] += 1
        if dominated_count[p] == 0:
            fronts[0].append(p)
    i = 0
    while i < len(fronts) and fronts[i]:
        next_front = []
        for p in fronts[i]:
            for q in dominates[p]:
                dominated_count[q] -= 1
                if dominated_count[q] == 0:
                    next_front.append(q)
        if next_front:
            fronts.append(next_front)
        i += 1
    return fronts

def crowding_distance(population: list[Individual], front: list[int]) -> dict[int, float]:
    distance = {idx: 0.0 for idx in front}
    if len(front) <= 2:
        return {idx: float("inf") for idx in front}
    values = np.asarray([population[i].objectives for i in front], dtype=float)
    for objective in range(values.shape[1]):
        order = np.argsort(values[:, objective])
        lo, hi = values[order[0], objective], values[order[-1], objective]
        distance[front[order[0]]] = float("inf")
        distance[front[order[-1]]] = float("inf")
        if hi == lo:
            continue
        for j in range(1, len(front) - 1):
            idx = front[order[j]]
            if np.isfinite(distance[idx]):
                distance[idx] += float((values[order[j + 1], objective]
                                        - values[order[j - 1], objective]) / (hi - lo))
    return distance

def _order_crossover(a: tuple[int, ...], b: tuple[int, ...], rng: np.random.Generator):
    n = len(a)
    if n < 2:
        return a
    left, right = sorted(rng.choice(n, size=2, replace=False))
    child = [-1] * n
    child[left:right + 1] = a[left:right + 1]
    fill = [gene for gene in b if gene not in child]
    cursor = 0
    for i in list(range(right + 1, n)) + list(range(0, left)):
        child[i] = fill[cursor]
        cursor += 1
    return tuple(child)

def _mutate(order: tuple[int, ...], rng: np.random.Generator):
    if len(order) < 2:
        return order
    i, j = sorted(rng.choice(len(order), size=2, replace=False))
    values = list(order)
    values[i:j + 1] = reversed(values[i:j + 1])
    return tuple(values)

def _evaluate(order, field: SensorField, aircraft: AircraftModel,
              waypoints: np.ndarray) -> Individual:
    points = waypoints[list(order)]
    route = np.vstack([field.station, points, field.station])
    metrics = evaluate_route(route, aircraft, sensors=field.sensors)
    mission_feasible = (metrics.feasible_battery and metrics.altitude_feasible
                        and metrics.coverage_ratio >= 1.0)
    penalty = 0.0 if mission_feasible else 1e6
    objectives = (metrics.total_energy_wh + penalty, metrics.total_time_s + penalty,
                  metrics.distance_m + penalty)
    return Individual(tuple(order), objectives, mission_feasible,
                      tuple(tuple(float(v) for v in p) for p in waypoints))

def optimize_route(field: SensorField, aircraft: AircraftModel, population_size: int = 60,
                   generations: int = 100, seed: int = 42,
                   crossover_probability: float = 0.9, mutation_probability: float = 0.2,
                   n_clusters: int | None = None) -> list[Individual]:
    """Return non-dominated feasible routes; optional clustering reduces collection stops."""
    if n_clusters is None:
        waypoints = field.sensors.copy()
    else:
        labels, _, _ = cluster_field(field, min(max(1, n_clusters), len(field.sensors)), seed)
        waypoints = build_coverage_waypoints(field.sensors, aircraft.sensing_radius_m, labels)
    n = len(waypoints)
    if population_size < 4 or generations < 1:
        raise ValueError("population_size must be >=4 and generations >=1.")
    if not 0 <= crossover_probability <= 1 or not 0 <= mutation_probability <= 1:
        raise ValueError("Crossover and mutation probabilities must be in [0, 1].")
    rng = np.random.default_rng(seed)
    population = [_evaluate(tuple(rng.permutation(n).tolist()), field, aircraft, waypoints)
                  for _ in range(population_size)]

    def rank_and_crowding(pop):
        fronts = nondominated_sort(pop)
        rank, crowd = {}, {}
        for r, front in enumerate(fronts):
            for idx in front:
                rank[idx] = r
            crowd.update(crowding_distance(pop, front))
        return rank, crowd

    for _ in range(generations):
        rank, crowd = rank_and_crowding(population)
        def tournament():
            x, y = rng.choice(len(population), size=2, replace=False)
            if rank[x] != rank[y]:
                return population[x] if rank[x] < rank[y] else population[y]
            return population[x] if crowd[x] >= crowd[y] else population[y]
        offspring = []
        while len(offspring) < population_size:
            p1, p2 = tournament().order, tournament().order
            c1, c2 = p1, p2
            if rng.random() < crossover_probability:
                c1, c2 = _order_crossover(p1, p2, rng), _order_crossover(p2, p1, rng)
            if rng.random() < mutation_probability:
                c1 = _mutate(c1, rng)
            if rng.random() < mutation_probability:
                c2 = _mutate(c2, rng)
            offspring.extend([_evaluate(c1, field, aircraft, waypoints),
                              _evaluate(c2, field, aircraft, waypoints)])
        combined = population + offspring[:population_size]
        selected = []
        for front in nondominated_sort(combined):
            if len(selected) + len(front) <= population_size:
                selected.extend(combined[i] for i in front)
            else:
                cd = crowding_distance(combined, front)
                ordered = sorted(front, key=lambda i: cd[i], reverse=True)
                selected.extend(combined[i] for i in ordered[:population_size - len(selected)])
                break
        population = selected
    feasible = [ind for ind in population if ind.feasible]
    if not feasible:
        return []
    return [feasible[i] for i in nondominated_sort(feasible)[0]]

def route_from_individual(individual: Individual, field: SensorField) -> np.ndarray:
    points = np.asarray(individual.waypoints, dtype=float) if individual.waypoints else field.sensors
    return np.vstack([field.station, points[list(individual.order)], field.station])
