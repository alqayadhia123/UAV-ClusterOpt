import numpy as np
from uav_clusteropt.data import generate_field
from uav_clusteropt.clustering import (cluster_field, elbow_curve, coverage_assignment,
                                       build_coverage_waypoints)

def test_kmeans_and_elbow():
    field = generate_field(20, seed=2)
    labels, centers, inertia = cluster_field(field, 4, seed=2)
    assert labels.shape == (20,)
    assert centers.shape == (4, 3)
    assert inertia >= 0
    curve = elbow_curve(field.sensors, [1, 2, 3], seed=2)
    assert list(curve) == [1, 2, 3]

def test_coverage_is_sensor_level():
    sensors = np.array([[0., 0., 0.], [10., 0., 0.]])
    waypoints = np.array([[0., 0., 0.]])
    assignment, ratio = coverage_assignment(sensors, waypoints, 2.0)
    assert assignment.tolist() == [0, -1]
    assert ratio == 0.5

def test_coverage_waypoint_builder_covers_every_sensor():
    sensors = np.array([[0., 0., 0.], [1., 0., 0.], [20., 0., 0.], [21., 0., 0.]])
    labels = np.array([0, 0, 1, 1])
    waypoints = build_coverage_waypoints(sensors, radius_m=2.0, labels=labels)
    _, ratio = coverage_assignment(sensors, waypoints, radius_m=2.0)
    assert ratio == 1.0
    assert len(waypoints) == 2
