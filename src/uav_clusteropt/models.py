"""Typed domain models for synthetic agricultural monitoring scenarios."""
from __future__ import annotations
from dataclasses import dataclass
import numpy as np
from numpy.typing import NDArray

FloatArray = NDArray[np.float64]

def _point3(value: object, name: str) -> FloatArray:
    point = np.asarray(value, dtype=float)
    if point.shape != (3,) or not np.isfinite(point).all():
        raise ValueError(f"{name} must be a finite 3D coordinate.")
    return point

@dataclass(frozen=True)
class SensorField:
    """Sensor positions in a Cartesian metric frame (metres)."""
    sensors: FloatArray
    station: FloatArray
    field_size_m: tuple[float, float, float]

    def __post_init__(self) -> None:
        sensors = np.asarray(self.sensors, dtype=float)
        station = _point3(self.station, "station")
        if sensors.ndim != 2 or sensors.shape[1] != 3 or len(sensors) == 0:
            raise ValueError("sensors must be a non-empty array with shape (n, 3).")
        if not np.isfinite(sensors).all():
            raise ValueError("sensor coordinates must be finite.")
        if len(self.field_size_m) != 3 or any(v <= 0 for v in self.field_size_m):
            raise ValueError("field_size_m must contain three positive dimensions.")
        object.__setattr__(self, "sensors", sensors)
        object.__setattr__(self, "station", station)

@dataclass(frozen=True)
class AircraftModel:
    """Transparent simplified aircraft model; all powers are assumptions, not measurements."""
    cruise_speed_mps: float = 8.0
    climb_speed_mps: float = 2.0
    max_altitude_m: float = 80.0
    min_altitude_m: float = 0.5
    cruise_power_w: float = 180.0
    hover_power_w: float = 220.0
    turn_energy_wh_per_rad: float = 0.8
    climb_energy_wh_per_m: float = 0.12
    battery_capacity_wh: float = 120.0
    usable_battery_fraction: float = 0.8
    reserve_fraction: float = 0.15
    turn_radius_m: float = 3.0
    sensing_radius_m: float = 12.0
    collection_time_s: float = 4.0

    def __post_init__(self) -> None:
        positive = (self.cruise_speed_mps, self.climb_speed_mps, self.max_altitude_m,
                    self.min_altitude_m, self.cruise_power_w, self.hover_power_w,
                    self.battery_capacity_wh, self.turn_radius_m, self.sensing_radius_m)
        if any(v <= 0 for v in positive):
            raise ValueError("Aircraft speeds, powers, limits and capacities must be positive.")
        if self.min_altitude_m > self.max_altitude_m:
            raise ValueError("min_altitude_m cannot exceed max_altitude_m.")
        if not 0 < self.usable_battery_fraction <= 1:
            raise ValueError("usable_battery_fraction must be in (0, 1].")
        if not 0 <= self.reserve_fraction < 1:
            raise ValueError("reserve_fraction must be in [0, 1).")
        if self.turn_energy_wh_per_rad < 0 or self.climb_energy_wh_per_m < 0:
            raise ValueError("Energy coefficients cannot be negative.")
        if self.collection_time_s < 0:
            raise ValueError("collection_time_s cannot be negative.")

    @property
    def mission_energy_limit_wh(self) -> float:
        return self.battery_capacity_wh * self.usable_battery_fraction * (1 - self.reserve_fraction)

@dataclass(frozen=True)
class MissionMetrics:
    distance_m: float
    flight_time_s: float
    hover_time_s: float
    cruise_energy_wh: float
    turn_energy_wh: float
    climb_energy_wh: float
    hover_energy_wh: float
    total_energy_wh: float
    feasible_battery: bool
    altitude_feasible: bool
    coverage_ratio: float

    @property
    def total_time_s(self) -> float:
        return self.flight_time_s + self.hover_time_s
