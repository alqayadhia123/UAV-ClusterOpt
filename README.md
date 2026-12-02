# UAV-ClusterOpt

**Cluster-Based Multi-Objective Optimization for Energy-Efficient UAV Path Planning in Precision Crop Monitoring**

Research and engineering simulator for one UAV visiting agricultural sensor locations in a 3D Cartesian field. The implementation provides reproducible synthetic scenarios, 3D K-Means clustering, sensor-level coverage checks, parametric flight-energy accounting, permutation-based NSGA-II route search, benchmarking helpers, and a Streamlit/Plotly dashboard.

> **Important:** Initial experiments use synthetic coordinates and illustrative aircraft parameters. This is not a validated aircraft performance model, flight-control system, or safety-certified product. No real field or flight results are claimed.

## Implemented in v0.2.0
- Reproducible 3D synthetic field generation and JSON/CSV export.
- K-Means 3D and Elbow inertia curve.
- Coverage-safe collection waypoint generation: use a cluster centroid only when it covers every cluster member; otherwise apply a deterministic greedy set-cover fallback.
- Coverage computed against individual sensors and a declared sensing radius.
- Closed routes from/to the charging station.
- Separate cruise, turn, climb, and hover energy components.
- Separate flight and hover time.
- Battery limit includes configurable usable fraction and reserve.
- Permutation genetic search with NSGA-II non-dominated sorting and crowding distance, optionally over coverage-safe clustered waypoints.
- Nearest-neighbour baseline, Pareto metrics, Plotly figures, and Streamlit UI.
- Pytest coverage for core invariants.

## Install
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
pip install -e ".[dev]"
pytest
streamlit run app/streamlit_app.py
```

## Model accounting
\[
E_{total}=E_{cruise}+E_{turn}+E_{climb}+E_{hover}
\]
\[
T_{total}=T_{flight}+T_{hover}
\]
\[
D_{total}=\sum_i d(P_i,P_{i+1})
\]

The initial energy model is intentionally parametric. It uses configured power and energy coefficients rather than claiming a validated rotorcraft propulsion model. Values in `AircraftModel` are illustrative assumptions and must be replaced with cited or measured aircraft parameters before drawing engineering conclusions.

## Research workflow
1. Fix a scenario seed and record the configuration.
2. Generate the synthetic field.
3. Compare cluster counts with the Elbow curve.
4. Verify actual sensor coverage; centroid visitation alone is not accepted as coverage.
5. Optimize a station-closed route and inspect feasibility.
6. Compare Pareto alternatives against the nearest-neighbour baseline.
7. Repeat over multiple seeds and parameter ranges before reporting findings.

See `docs/` for specification, architecture, methodology, and model limitations.
