from uav_clusteropt.data import generate_field
from uav_clusteropt.models import AircraftModel
from uav_clusteropt.optimization import optimize_route, route_from_individual

def test_optimizer_returns_valid_permutations_and_closed_routes():
    field = generate_field(8, field_size_m=(20., 20., 10.), seed=3)
    aircraft = AircraftModel(battery_capacity_wh=500, sensing_radius_m=100,
        max_altitude_m=100, min_altitude_m=0.5, cruise_power_w=50, hover_power_w=40)
    front = optimize_route(field, aircraft, population_size=8, generations=3, seed=4)
    assert front
    for individual in front:
        assert sorted(individual.order) == list(range(8))
        route = route_from_individual(individual, field)
        assert (route[0] == route[-1]).all()
        assert individual.feasible

def test_clustered_optimizer_uses_coverage_safe_collection_waypoints():
    from uav_clusteropt.physics import evaluate_route
    field = generate_field(18, field_size_m=(20., 20., 10.), seed=9)
    aircraft = AircraftModel(battery_capacity_wh=1000, sensing_radius_m=100,
        max_altitude_m=100, min_altitude_m=0.5, cruise_power_w=40, hover_power_w=30)
    front = optimize_route(field, aircraft, population_size=8, generations=2,
                           seed=9, n_clusters=3)
    assert front
    route = route_from_individual(front[0], field)
    metrics = evaluate_route(route, aircraft, sensors=field.sensors)
    assert metrics.coverage_ratio == 1.0
    assert len(route) <= len(field.sensors) + 2
