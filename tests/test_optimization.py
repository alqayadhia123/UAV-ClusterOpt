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
