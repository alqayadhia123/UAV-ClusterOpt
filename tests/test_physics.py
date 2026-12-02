import numpy as np
import pytest
from uav_clusteropt.models import AircraftModel
from uav_clusteropt.physics import evaluate_route

def test_energy_components_sum_and_station_return():
    aircraft = AircraftModel(collection_time_s=5)
    route = np.array([[0., 0., 5.], [10., 0., 8.], [10., 10., 8.], [0., 0., 5.]])
    metrics = evaluate_route(route, aircraft)
    expected = (metrics.cruise_energy_wh + metrics.turn_energy_wh
                + metrics.climb_energy_wh + metrics.hover_energy_wh)
    assert metrics.total_energy_wh == pytest.approx(expected)
    assert metrics.distance_m > 0
    assert metrics.hover_time_s == 10

def test_open_route_rejected():
    with pytest.raises(ValueError):
        evaluate_route(np.array([[0., 0., 5.], [1., 1., 5.]]), AircraftModel())

def test_sensor_coverage_is_checked_against_collection_waypoints():
    aircraft = AircraftModel(sensing_radius_m=2.0)
    route = np.array([[0., 0., 5.], [0., 0., 5.], [0., 0., 5.]])
    sensors = np.array([[0., 0., 5.], [10., 0., 5.]])
    metrics = evaluate_route(route, aircraft, sensors=sensors)
    assert metrics.coverage_ratio == 0.5
