# System Architecture

## Modules
- `models.py`: validated sensor field, aircraft parameters, and mission metrics.
- `data.py`: synthetic scenario generation and JSON/CSV persistence.
- `clustering.py`: 3D K-Means, Elbow inertia, and sensor-level coverage.
- `physics.py`: route geometry, time, and energy accounting.
- `optimization.py`: permutation genetic search, NSGA-II non-dominated sorting, crowding distance, and route reconstruction.
- `benchmark.py`: nearest-neighbour baseline and comparative metrics.
- `visualization.py`: Plotly 3D field/route and Pareto visualization.
- `app/streamlit_app.py`: interactive dashboard.
- `tests/`: deterministic unit tests for invariants.

## Data flow
Scenario generation -> validation -> clustering/coverage -> route optimization -> physics evaluation -> baseline/Pareto metrics -> visualization.

## Constraints
The route is station-closed. Battery feasibility includes return-to-station energy and reserve. Altitude feasibility is checked against route waypoints. Coverage is independently checked against original sensor coordinates. The initial optimizer uses sensor coordinates as collection waypoints, so it does not claim cluster compression gains yet.

## Extension points
Add validated rotorcraft power equations, climb/descent segment timing, terrain and obstacle constraints, wind-aware path geometry, sensor communication models, clustered waypoint generation with guaranteed coverage, and external benchmark adapters.
