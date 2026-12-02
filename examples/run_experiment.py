"""Run a reproducible synthetic UAV-ClusterOpt experiment."""
from __future__ import annotations
import argparse
import json
from pathlib import Path
from uav_clusteropt.benchmark import run_benchmark
from uav_clusteropt.clustering import (cluster_field, elbow_curve, coverage_assignment,
                                       build_coverage_waypoints)
from uav_clusteropt.data import generate_field, save_field_csv, save_scenario_json
from uav_clusteropt.models import AircraftModel

def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sensors", type=int, default=30)
    parser.add_argument("--clusters", type=int, default=5)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--output", type=Path, default=Path("outputs/demo"))
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    field = generate_field(n_sensors=args.sensors, seed=args.seed)
    aircraft = AircraftModel()
    labels, centers, inertia = cluster_field(field, min(args.clusters, args.sensors), args.seed)
    assignment, centroid_coverage = coverage_assignment(
        field.sensors, centers, aircraft.sensing_radius_m
    )
    collection_waypoints = build_coverage_waypoints(
        field.sensors, aircraft.sensing_radius_m, labels
    )
    elbow = elbow_curve(field.sensors, range(1, min(10, args.sensors) + 1), args.seed)
    benchmark = run_benchmark(field, aircraft, seed=args.seed)
    save_field_csv(field, args.output / "sensors.csv")
    save_scenario_json(field, args.output / "scenario.json", args.seed)
    report = {
        "provenance": "synthetic", "seed": args.seed,
        "sensor_count": len(field.sensors), "cluster_count": len(centers),
        "cluster_inertia": inertia, "centroid_coverage_ratio": centroid_coverage,
        "uncovered_by_centroids": int((assignment < 0).sum()),
        "cluster_collection_waypoints": int(len(collection_waypoints)),
        "elbow_inertia": elbow, "benchmark": benchmark,
        "note": "Illustrative simulation only; not measured aircraft performance.",
    }
    (args.output / "report.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps(report, indent=2))

if __name__ == "__main__":
    main()
