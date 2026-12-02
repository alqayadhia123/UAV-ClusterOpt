"""Interactive research dashboard. Run with: streamlit run app/streamlit_app.py"""
import streamlit as st
from uav_clusteropt.data import generate_field
from uav_clusteropt.models import AircraftModel
from uav_clusteropt.clustering import cluster_field, coverage_assignment
from uav_clusteropt.optimization import optimize_route, route_from_individual
from uav_clusteropt.physics import evaluate_route
from uav_clusteropt.visualization import field_figure, pareto_figure

st.set_page_config(page_title="UAV-ClusterOpt", layout="wide")
st.title("UAV-ClusterOpt")
st.caption("Synthetic research simulator — not a flight-control or safety-certified system.")
with st.sidebar:
    n = st.slider("Number of sensors", 10, 120, 40)
    k = st.slider("Number of clusters", 1, 12, 5)
    seed = st.number_input("Random seed", min_value=0, value=42)
    pop = st.slider("GA population", 10, 100, 40)
    generations = st.slider("Generations", 5, 100, 30)
field = generate_field(n_sensors=n, seed=int(seed))
aircraft = AircraftModel()
labels, centers, inertia = cluster_field(field, min(k, n), seed=int(seed))
assignment, coverage = coverage_assignment(field.sensors, centers, aircraft.sensing_radius_m)
st.metric("Sensor coverage by centroids", f"{coverage:.1%}")
st.caption("Coverage is evaluated against each sensor; cluster membership alone is not treated as coverage.")
st.plotly_chart(field_figure(field, centers), use_container_width=True)
if st.button("Run multi-objective route optimization"):
    with st.spinner("Optimizing route..."):
        pareto = optimize_route(field, aircraft, population_size=int(pop),
                                generations=int(generations), seed=int(seed),
                                n_clusters=min(k, n))
    if not pareto:
        st.error("No feasible route found for the current battery and aircraft assumptions.")
    else:
        metrics_rows = []
        cols = st.columns(3)
        for individual in pareto:
            route = route_from_individual(individual, field)
            m = evaluate_route(route, aircraft)
            metrics_rows.append({"energy_wh": m.total_energy_wh, "time_s": m.total_time_s,
                                 "distance_m": m.distance_m})
        best = min(pareto, key=lambda x: x.objectives[0])
        best_route = route_from_individual(best, field)
        best_metrics = evaluate_route(best_route, aircraft)
        cols[0].metric("Energy (Wh)", f"{best_metrics.total_energy_wh:.2f}")
        cols[1].metric("Mission time (s)", f"{best_metrics.total_time_s:.1f}")
        cols[2].metric("Distance (m)", f"{best_metrics.distance_m:.1f}")
        st.plotly_chart(field_figure(field, centers, best_route), use_container_width=True)
        st.plotly_chart(pareto_figure(metrics_rows), use_container_width=True)
        st.dataframe(metrics_rows, use_container_width=True)
