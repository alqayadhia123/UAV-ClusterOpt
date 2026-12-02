"""Synthetic scenario generation and portable CSV/JSON I/O."""
from __future__ import annotations
import json
from pathlib import Path
import numpy as np
import pandas as pd
from .models import SensorField

def generate_field(n_sensors: int = 60,
                   field_size_m: tuple[float, float, float] = (100.0, 100.0, 20.0),
                   station: tuple[float, float, float] = (0.0, 0.0, 5.0),
                   seed: int = 42) -> SensorField:
    """Generate reproducible uniformly distributed sensor coordinates."""
    if n_sensors < 1:
        raise ValueError("n_sensors must be >= 1.")
    if len(field_size_m) != 3 or any(v <= 0 for v in field_size_m):
        raise ValueError("field_size_m must contain three positive dimensions.")
    rng = np.random.default_rng(seed)
    xyz = rng.uniform(low=(0.0, 0.0, 1.0), high=field_size_m, size=(n_sensors, 3))
    return SensorField(xyz, np.asarray(station, dtype=float), field_size_m)

def save_field_csv(field: SensorField, path: str | Path) -> None:
    rows = pd.DataFrame(field.sensors, columns=["x_m", "y_m", "z_m"])
    rows.insert(0, "sensor_id", np.arange(len(rows)))
    rows.to_csv(path, index=False)

def save_scenario_json(field: SensorField, path: str | Path, seed: int) -> None:
    payload = {"provenance": "synthetic", "seed": int(seed),
               "coordinate_frame": "Cartesian metres", "field_size_m": list(field.field_size_m),
               "station_m": field.station.tolist(), "sensors_m": field.sensors.tolist()}
    Path(path).write_text(json.dumps(payload, indent=2), encoding="utf-8")

def load_scenario_json(path: str | Path) -> SensorField:
    payload = json.loads(Path(path).read_text(encoding="utf-8"))
    return SensorField(sensors=np.asarray(payload["sensors_m"], dtype=float),
                       station=np.asarray(payload["station_m"], dtype=float),
                       field_size_m=tuple(float(v) for v in payload["field_size_m"]))
