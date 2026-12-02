import numpy as np
import pytest
from uav_clusteropt.models import SensorField, AircraftModel

def test_invalid_sensor_shape_rejected():
    with pytest.raises(ValueError):
        SensorField(np.array([[1., 2.]]), np.zeros(3), (10., 10., 10.))

def test_battery_limit_accounts_for_reserve():
    model = AircraftModel(battery_capacity_wh=100, usable_battery_fraction=0.8,
                          reserve_fraction=0.2)
    assert model.mission_energy_limit_wh == pytest.approx(64.0)
