# Research Methodology

## 1. Research question

To what extent can 3D sensor clustering combined with genetic and multi-objective route optimization reduce UAV mission energy, mission time, and travel distance while preserving complete sensor coverage and battery feasibility in precision-crop-monitoring scenarios?

## 2. Experimental design

The initial experiments use generated synthetic sensor fields. Synthetic data are useful for controlled testing but cannot establish field performance or external validity. Each scenario must be versioned and reproducible from a fixed random seed.

Planned comparison groups:

- **B0 — Unclustered baseline:** route planning over the original required sensor collection points.
- **B1 — Clustered baseline:** 3D K-Means with a declared representative/coverage strategy.
- **B2 — Clustered + genetic route optimization:** route search using the same scenario and physical model.
- **B3 — Multi-objective optimization:** Pareto-based search, initially evaluating NSGA-II.

Comparisons must use identical scenario instances, aircraft parameters, constraints, and evaluation code wherever possible.

## 3. Clustering protocol

Apply K-Means to 3D coordinates using documented scaling. Evaluate a range of cluster counts and plot within-cluster sum of squares (inertia). Select candidate values using the Elbow diagnostic alongside coverage and computational considerations.

Do not infer that a centroid visit covers every sensor assigned to that cluster. Instead, compute the distance from every required sensor to its assigned collection waypoint and verify the configured sensing radius. If one centroid cannot cover a cluster, subdivide the cluster or construct additional feasible waypoints.

## 4. Physical model protocol

For every route segment, calculate geometry and kinematics with consistent SI units. Maintain separate accounting for:
- cruise energy;
- turning energy;
- climbing energy;
- flight time;
- hover/data-collection time.

The model must state its assumptions (e.g. constant cruise speed, climb profile, turn-radius approximation, hover power, wind ignored or modelled). Battery energy, usable fraction, and reserve are explicit parameters. Include the station return leg in all feasibility checks.

Parameters should be classified as:
1. measured from a specified aircraft and test procedure;
2. taken from a cited literature/source document;
3. assumed for a synthetic scenario;
4. calibrated against a stated dataset.

Do not mix these categories without clear labelling.

## 5. Optimization protocol

Use a genetic algorithm for route ordering with documented chromosome encoding, initialization, selection, crossover, mutation, elitism, repair, and termination criteria. Maintain a deterministic seed for repeatability.

For multi-objective evaluation, retain non-dominated solutions and report Pareto fronts for energy, time, and distance. Constraint handling must be explicit; infeasible low-cost solutions must not be reported as valid missions.

## 6. Metrics

Primary metrics:
- total mission energy (Wh or J, with conversion stated);
- total mission time (s or min);
- total route distance (m or km);
- sensor coverage ratio and uncovered sensor count;
- battery reserve remaining / energy feasibility;
- optimizer runtime and number of objective evaluations.

Secondary analyses may include cluster compactness, number of collection waypoints, and sensitivity to sensor density, sensing radius, battery capacity, and aircraft parameter uncertainty.

## 7. Statistical and reproducibility practice

Run multiple seeds per scenario family. Report mean, standard deviation, median, interquartile range, and confidence intervals where appropriate. Avoid presenting a single favourable seed as representative. Record all failed/infeasible runs and define exclusion rules before analysis.

Perform sensitivity analysis on key assumptions and parameter ranges. Separate algorithmic improvements from gains caused by changing physical assumptions or relaxing coverage constraints.

## 8. Threats to validity

- Synthetic geometry may not represent real crop fields, terrain, or sensor deployment.
- Simplified aerodynamic/propulsion models may misestimate energy.
- Idealized communication/sensing radii may ignore occlusion and link quality.
- K-Means assumes Euclidean geometry and may produce operationally unsuitable centroids.
- Optimizer performance may depend on hyperparameters and random seed.
- Results from simulation do not demonstrate flight safety or field readiness.

## 9. Reporting checklist

Each report should include research question, scenario provenance, parameter table with units and sources, algorithms and versions, seed list, baseline definitions, feasibility rules, objective metrics, uncertainty/sensitivity results, limitations, and exact repository commit.
