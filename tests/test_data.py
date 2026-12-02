import numpy as np
from uav_clusteropt.data import generate_field, save_scenario_json, load_scenario_json

def test_generation_is_reproducible(tmp_path):
    a = generate_field(12, seed=7)
    b = generate_field(12, seed=7)
    assert np.array_equal(a.sensors, b.sensors)
    path = tmp_path / "scenario.json"
    save_scenario_json(a, path, 7)
    restored = load_scenario_json(path)
    assert np.allclose(a.sensors, restored.sensors)
    assert np.allclose(a.station, restored.station)
