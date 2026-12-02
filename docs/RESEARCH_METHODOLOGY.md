# Research Methodology

## Research question
How does 3D clustering combined with genetic and multi-objective route optimization affect energy, mission time, and distance while retaining sensor-level coverage and battery feasibility in synthetic precision-crop-monitoring scenarios?

## Experimental protocol
Use fixed, documented scenario seeds. Compare nearest-neighbour baseline and NSGA-II solutions on identical fields and aircraft parameters. Report infeasible runs rather than silently discarding them. Run multiple seeds and sensitivity sweeps before drawing conclusions.

## Objective vector
Minimize total energy (Wh), total mission time (s), and route distance (m). The implementation retains non-dominated solutions using NSGA-II-style non-dominated sorting and crowding distance. It is a project implementation and must be benchmarked against established optimization libraries before publication-grade claims.

## Coverage
Coverage is measured from each sensor to actual intermediate route waypoints using a configured Euclidean radius. A cluster centroid does not automatically establish coverage. The current dashboard reports centroid coverage as a diagnostic; the current route optimizer visits each sensor once, which is a conservative but computationally expensive baseline.

## Limitations
The current parametric energy and coverage models are simplified. No measured flight data, field geometry, wind, obstacles, or real sensor radio characteristics are included. The code is a research prototype, not an operational UAV planner.

## Reporting
Record seed, scenario size, parameter values and provenance, package versions, commit SHA, objective values, feasibility, coverage ratio, runtime, and all failed runs. Report distributions across seeds rather than a single best result.
