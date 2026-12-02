# Model Assumptions and Parameter Provenance

## Coordinate frame
All coordinates are Cartesian metres in a local field frame. This version does not ingest latitude/longitude, terrain rasters, wind fields, obstacle maps, or geodetic altitude.

## Synthetic field
Sensor locations are sampled uniformly in a configured rectangular volume using NumPy's `default_rng(seed)`. These locations are synthetic and should not be represented as deployed sensor coordinates.

## Aircraft parameters
`AircraftModel` uses transparent illustrative values for cruise speed, climb speed, power, turning energy coefficient, climb energy coefficient, hover power, battery capacity, usable fraction, reserve, turn radius, sensing radius, and collection time. They are not attributed to any real aircraft.

## Energy model
- Cruise energy = configured cruise power × route flight time.
- Turning energy = sum of geometric heading-change angles × configured Wh/rad coefficient.
- Climb energy = positive altitude gain × configured Wh/m coefficient.
- Hover energy = configured hover power × collection hover time.
- Total energy = sum of the four components.

This is a deliberately simplified parametric accounting model. It omits detailed rotorcraft induced/profile/parasite power, acceleration transients, descent/regeneration, wind, payload changes, battery voltage sag, temperature, and communication energy. It is suitable for software workflow testing and sensitivity experiments, not aircraft sizing or flight authorization.

## Time model
Flight time is total geometric route length divided by configured cruise speed. Hover time is the number of intermediate route waypoints multiplied by collection time. Climb/descent-specific speed profiles are not yet represented; `climb_speed_mps` is retained for a later kinematics refinement and must not be mistaken for a currently used calculation parameter.

## Coverage model
A sensor is covered when its Euclidean 3D distance to at least one intermediate collection waypoint is no greater than `sensing_radius_m`. This idealized spherical radius ignores antenna pattern, occlusion, link budget, crop canopy, and data-rate constraints.

## Battery feasibility
The available mission energy is `capacity × usable_fraction × (1 - reserve_fraction)`. The evaluated route includes its return segment to the charging station. Battery feasibility is based on this simplified total-energy estimate.
