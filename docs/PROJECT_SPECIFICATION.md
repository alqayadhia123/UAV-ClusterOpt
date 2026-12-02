# Project Specification

## Purpose
UAV-ClusterOpt is a research and engineering simulator for planning a single UAV mission to collect data from spatially distributed agricultural sensors in a 3D Cartesian field.

## Implemented problem definition
A mission begins at a charging station, visits a set of required sensor collection waypoints, and returns to the same station. The optimizer supports an unclustered sensor-waypoint baseline and a clustered mode. In clustered mode, a centroid is accepted only if its 3D sensing radius covers every sensor in its cluster; otherwise a greedy set-cover heuristic selects additional collection waypoints. Sensor-level coverage is checked again on the resulting route.

## Objectives
Minimize the vector:
\[
\min [E_{total}, T_{total}, D_{total}]
\]
with:
\[
E_{total}=E_{cruise}+E_{turn}+E_{climb}+E_{hover}
\]
\[
T_{total}=T_{flight}+T_{hover}
\]
\[
D_{total}=\sum_i d(P_i,P_{i+1})
\]
The route distance and energy/time include departure and return legs. The implementation uses a project-owned permutation genetic algorithm with NSGA-II-style non-dominated sorting and crowding distance. It is an initial research implementation, not yet benchmark-validated against pymoo or DEAP.

## Feasibility constraints
- Battery energy must not exceed capacity × usable fraction × (1 − reserve fraction).
- The route must start and end at the charging station.
- All route waypoint altitudes must lie within configured bounds.
- Every required sensor must be within the configured 3D sensing radius of at least one collection waypoint.
- Objective values and input coordinates must be finite.

## Clustering
K-Means operates on 3D coordinates. The Elbow curve reports inertia over a range of cluster counts; it is a diagnostic and does not establish a uniquely optimal K. Coverage is independently computed from original sensor coordinates to actual collection waypoints.

## Current model limitations
Aircraft parameters are illustrative assumptions. Cruise energy uses configured cruise power and total route flight time; turn energy uses a geometric heading-change coefficient; climb energy uses positive altitude gain and a Wh/m coefficient; hover energy uses configured hover power and collection duration. The current flight-time model uses route distance divided by cruise speed. Detailed rotorcraft power, climb/descent profiles, wind, obstacle avoidance, terrain, radio link budgets, payload variation, and battery dynamics are not implemented.

## Acceptance criteria for this prototype
- Reproducible synthetic 3D field generation and serialization.
- 3D K-Means and Elbow inertia diagnostics.
- Sensor-level coverage validation.
- Station-closed route representation.
- Separate energy and time components with explicit units.
- Battery reserve and altitude feasibility checks.
- Deterministic unit tests for geometry, coverage, model constraints, and Pareto sorting.
- Clear separation between implemented features and research extensions.
