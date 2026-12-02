# UAV-ClusterOpt

**Cluster-Based Multi-Objective Optimization for Energy-Efficient UAV Path Planning in Precision Crop Monitoring**

UAV-ClusterOpt is a reproducible research and engineering project for planning a single UAV's visits to spatially distributed agricultural sensor locations. The project combines 3D clustering, route optimization, and an explicit flight-energy model to study trade-offs among energy consumption, mission time, and travel distance.

> **Research status:** Initial project scaffold. The first implementation will use clearly labelled synthetic data. No field measurements, flight tests, or operational performance claims are implied.

## Research objectives

- Generate reproducible 3D agricultural sensor-field scenarios.
- Apply 3D K-Means clustering and an Elbow-based cluster-count diagnostic.
- Evaluate actual sensor coverage rather than assuming that visiting a centroid covers every sensor in its cluster.
- Optimize a single-UAV route that starts and ends at a charging station.
- Model cruise, turning, climbing, and hovering energy/time contributions separately.
- Compare feasible solutions using a multi-objective Pareto approach (planned NSGA-II integration).

## Model outline

Energy:
\[
E_{total} = E_{cruise} + E_{turn} + E_{climb}
\]

Mission time:
\[
T_{total} = T_{flight} + T_{hover}
\]

Route distance:
\[
D_{total} = \sum_i d(P_i, P_{i+1})
\]

Optimization objectives: minimize \([E_{total}, T_{total}, D_{total}]\), subject to battery, coverage, altitude, speed, and mission-feasibility constraints. The return leg to the charging station is included in the battery feasibility check.

These equations define the accounting structure; validated physical parameters and detailed equations will be documented before results are interpreted.

## Planned technology

Python, NumPy, SciPy, scikit-learn, pandas, pytest, Plotly, and Streamlit. A custom genetic algorithm and/or a vetted multi-objective optimization library will be evaluated during implementation.

## Project stages

1. Requirements, assumptions, architecture, and research protocol.
2. Synthetic 3D field and sensor data generation.
3. 3D clustering, Elbow diagnostics, and coverage validation.
4. Flight kinematics and energy/time model.
5. Genetic route optimization and return-to-station feasibility.
6. Multi-objective optimization and Pareto analysis.
7. Interactive visualization, benchmarking, sensitivity analysis, and reproducible release.

## Reproducibility and limitations

- Synthetic datasets must be identified as synthetic in files, plots, and reports.
- Random seeds, configuration, units, and model assumptions will be recorded.
- Tests will cover geometry, coverage, route closure, constraints, and energy accounting.
- Simulation outputs are not evidence of real-world flight performance.
- Safety-critical flight deployment and autonomous aircraft control are outside the initial scope.

## Development

The repository is being initialized in stages. See:
- [Project specification](docs/PROJECT_SPECIFICATION.md)
- [System architecture](docs/SYSTEM_ARCHITECTURE.md)
- [Research methodology](docs/RESEARCH_METHODOLOGY.md)

## License

No open-source license has been selected yet. Until a license is added, the repository's contents are not granted an explicit open-source reuse license.
