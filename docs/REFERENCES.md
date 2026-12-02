# Technical References and Reusable Ecosystem

This project uses established open-source tools and studies related research implementations as methodological references. It does not copy their code or claim their reported results.

## Core libraries
- **scikit-learn K-Means:** https://scikit-learn.org/stable/modules/clustering.html#k-means — reference for inertia, initialization, and K-Means behavior. The Elbow curve is a diagnostic, not a uniquely correct cluster-count selector.
- **pymoo:** https://pymoo.org/ — multi-objective optimization framework including NSGA-II, permutation operators, Pareto visualization, and performance indicators. It is included as an optional benchmark dependency; the current route optimizer is a small project-owned NSGA-II implementation.
- **DEAP:** https://github.com/DEAP/deap — evolutionary computation framework supporting permutation representations and NSGA-II/NSGA-III/SPEA2. Useful for future operator and algorithm cross-checks.

## UAV research implementations reviewed
- **uav-morl:** https://github.com/h4tice/uav-morl — multi-objective UAV path-planning research implementation with energy and safety objectives, dynamic obstacles, and baseline comparisons. Its environment and objectives differ from crop-sensor collection; it is a design reference, not a drop-in model.
- **ARENA:** https://github.com/SAFiRLab/ARENA — Pareto-based risk-aware and energy-efficient navigation in 3D. Its reported application domain is power-line inspection, so transfer to agricultural monitoring requires independent validation.

## Research citation
Blank, J., & Deb, K. (2020). pymoo: Multi-Objective Optimization in Python. *IEEE Access, 8*, 89497–89509. https://doi.org/10.1109/ACCESS.2020.2990567

## Selection rationale
The initial implementation keeps the core dependencies modest and makes the route representation explicit. The optional `benchmark` extra enables later comparison against pymoo without making the current project dependent on it. Any publication-grade comparison should pin versions, use identical scenarios and evaluation functions, and report repeated-seed statistics.
