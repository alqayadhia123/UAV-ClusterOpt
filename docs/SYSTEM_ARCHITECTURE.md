# System Architecture

## 1. Architectural principles

The codebase will use a small Python package with explicit domain models, deterministic simulation inputs, pure evaluation functions where practical, and a thin visualization layer. Scientific calculations must not depend on Streamlit UI state.

## 2. Planned package layout

```text
src/uav_clusteropt/
  __init__.py
  config.py
  models/
    __init__.py
    field.py
    aircraft.py
    mission.py
  data/
    __init__.py
    synthetic.py
    io.py
  clustering/
    __init__.py
    kmeans3d.py
    diagnostics.py
    coverage.py
  physics/
    __init__.py
    kinematics.py
    energy.py
  optimization/
    __init__.py
    route.py
    genetic.py
    multiobjective.py
  evaluation/
    __init__.py
    metrics.py
    constraints.py
  visualization/
    __init__.py
    plots.py
app/
  streamlit_app.py
tests/
docs/
```

This is a target structure, not a claim that these modules already exist.

## 3. Data flow

1. Load a versioned scenario configuration and random seed.
2. Generate or load sensor coordinates and charging-station coordinates.
3. Validate schema, units, bounds, and finite values.
4. Cluster the sensor coordinates in 3D and produce Elbow diagnostics.
5. Generate feasible collection waypoints and verify sensor-level coverage.
6. Evaluate candidate paths using kinematics, energy, mission time, distance, and constraints.
7. Run single-objective baselines and multi-objective optimization.
8. Export machine-readable results and render 3D plots / Pareto diagnostics.

## 4. Domain boundaries

- **Data layer:** scenario generation, serialization, schema validation.
- **Clustering layer:** K-Means and cluster-count diagnostics.
- **Coverage layer:** sensor-to-waypoint coverage assignment; independent of clustering labels.
- **Physics layer:** segment geometry, speed, climb, turn, hover and energy calculations.
- **Optimization layer:** route encoding, genetic operators, constraint handling, Pareto ranking.
- **Evaluation layer:** metrics, feasibility, baseline comparisons, sensitivity analysis.
- **Presentation layer:** Streamlit controls and Plotly visualization only.

## 5. Core contracts

Coordinates use a documented Cartesian metric frame (x, y, z in metres) unless a later geospatial adapter explicitly converts from latitude/longitude/altitude. Units are mandatory in configuration and output metadata.

A mission route is an ordered sequence of 3D waypoints with the charging station as both first and last waypoint. A coverage result maps each required sensor to one or more collection waypoints and records the distance/radius test.

Energy evaluation returns named components rather than a single opaque scalar. Mission-time evaluation returns flight and hover components separately. Constraint evaluation returns individual violations and an overall feasibility flag.

## 6. Reproducibility and observability

Every experiment should record:
- scenario ID and synthetic/real provenance;
- random seed and software/package versions;
- aircraft and battery parameter set, units, provenance, and uncertainty;
- clustering and optimizer configuration;
- objective values, constraint violations, and runtime;
- code revision / commit identifier.

## 7. Testing strategy

Unit tests cover geometry, data validation, coverage, route closure, physics accounting, and constraints. Integration tests cover a small deterministic scenario end to end. Benchmark runs compare clustered and unclustered baselines under the same scenarios and seeds.
