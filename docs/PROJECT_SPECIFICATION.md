# Project Specification

## 1. Project identity

- **Name:** UAV-ClusterOpt
- **Research title:** Cluster-Based Multi-Objective Optimization for Energy-Efficient UAV Path Planning in Precision Crop Monitoring
- **Scope:** Research prototype and engineering simulation.
- **Aircraft model:** One UAV per mission.
- **Initial data:** Synthetic 3D agricultural sensor locations; no field dataset is assumed.

## 2. Problem statement

Given a set of spatially distributed sensor locations in a three-dimensional agricultural monitoring area and a charging-station location, plan a feasible UAV mission that collects data from all required sensors (or a declared required subset) while returning to the station. Clustering may reduce route-planning complexity, but cluster representatives are not accepted as proof of sensor coverage.

## 3. Objectives

Minimize the objective vector:

\[
\min \; [E_{total}, T_{total}, D_{total}]
\]

where:

- \(E_{total}=E_{cruise}+E_{turn}+E_{climb}\)
- \(T_{total}=T_{flight}+T_{hover}\)
- \(D_{total}=\sum_i d(P_i,P_{i+1})\), including departure and return legs.

The accounting terms must be computed separately and combined only after their units and definitions are specified. Any additional energy terms (e.g. payload, avionics, acceleration, wind compensation) must be explicitly declared before inclusion.

## 4. Constraints

A candidate mission must satisfy, as configured:

1. **Battery:** estimated mission energy, including return to the charging station and a configurable reserve, must not exceed usable battery energy.
2. **Coverage:** every required sensor must be within the declared sensing/communication radius of at least one planned collection point, with any altitude or line-of-sight assumptions made explicit.
3. **Altitude:** all route points and interpolated path segments must respect configured minimum and maximum altitude limits.
4. **Speed:** segment speed must remain within configured aircraft limits.
5. **Mission closure:** route starts at the charging station and ends at the same station.
6. **Data collection time:** hover/collection duration must be included in mission time and, where applicable, energy.
7. **Numerical validity:** coordinates, physical parameters, and computed objective values must be finite and dimensionally consistent.

## 5. Clustering requirements

- Use K-Means on normalized or consistently scaled 3D coordinates.
- Provide an Elbow diagnostic (inertia versus cluster count); do not treat the elbow as an objectively unique answer.
- Record random seed, initialization count, and selected cluster count.
- Validate coverage against original sensor coordinates, not centroid count.
- Support a baseline with no clustering to quantify any quality or computational trade-off.

## 6. Route optimization requirements

The route representation must define whether genes represent sensor points, cluster representatives, or feasible collection waypoints. The optimizer must preserve or repair route closure, include the charging station, and evaluate constraints consistently. Genetic algorithm operators and stopping criteria will be documented and tested.

Multi-objective optimization should preserve non-dominated alternatives (Pareto front), rather than hiding trade-offs in arbitrary weighted sums. NSGA-II is the planned baseline, subject to implementation and validation.

## 7. Energy and time model

The model must distinguish cruise, turning, and climbing contributions. Hover/data collection must be represented in mission time and energy accounting; if hover energy is included in a later model revision, the equation and tests must be updated explicitly. Flight time and hover time must not be conflated.

A parameter registry must record units, source, uncertainty/range, and whether each value is assumed, literature-derived, measured, or calibrated. Synthetic assumptions must never be described as measured aircraft properties.

## 8. Non-goals and safety boundary

The initial project does not provide autopilot integration, real aircraft control, flight authorization, obstacle-avoidance certification, or safety assurance for field deployment. Simulation results are research outputs only and require independent validation before any physical use.

## 9. Acceptance criteria for the initial implementation

- Reproducible synthetic 3D sensor field with fixed seed.
- Correct 3D distance calculations and station-to-station route closure.
- Clustering output with Elbow diagnostics.
- Coverage computed against individual sensors using a declared radius.
- Separate and unit-consistent energy/time components.
- Battery feasibility includes the return leg and reserve.
- Deterministic tests for core geometry, coverage, and constraints.
- Documentation distinguishes implemented features from planned features.
