# Initial Data Dictionary

This is a target schema and naming convention. Fields are not populated until a source has been acquired and validated.

## Grid feature table

| Field | Type | Description |
|---|---|---|
| `grid_id` | string | Stable unique grid-cell identifier |
| `geometry` | geometry | Cell polygon in the documented projected CRS |
| `centroid_lon` | float | Centroid longitude in EPSG:4326 |
| `centroid_lat` | float | Centroid latitude in EPSG:4326 |
| `observation_year` | integer | Year represented by the feature snapshot |
| `road_length_m` | float | Road length intersecting the cell, subject to counting convention |
| `road_density_km_km2` | float | Road length per square kilometre |
| `distance_highway_m` | float | Defined distance to nearest qualifying highway |
| `distance_rail_m` | float | Defined distance to nearest rail station |
| `distance_metro_m` | float | Defined distance to nearest metro station |
| `poi_count_*` | integer | Counts by documented POI category and search vintage |
| `building_coverage_pct` | float | Estimated built-up/building coverage percentage |
| `ndvi_mean` | float | Mean NDVI for the defined composite period |
| `ndbi_mean` | float | Mean NDBI for the defined composite period |
| `builtup_pct` | float | Classified built-up proportion, with classifier version |
| `population_estimate` | float | Population estimate, including source vintage and resolution |
| `flood_exposure` | float/string | Defined flood-risk/exposure indicator and source |

## Property observation table

| Field | Type | Description |
|---|---|---|
| `observation_id` | string | Pseudonymous stable record identifier |
| `observation_date` | date | Transaction/listing/benchmark date, clearly defined |
| `latitude`, `longitude` | float | Coordinates, with precision and provenance documented |
| `property_type` | category | Land/property type under a documented taxonomy |
| `land_area_sqft` | float | Area in square feet; source unit and conversion retained |
| `price_inr` | decimal | Total recorded/advertised/benchmark price in INR |
| `price_per_sqft_inr` | decimal | Derived value with explicit area and price basis |
| `price_basis` | category | `transaction`, `government_benchmark` or `asking_price` |
| `source_id` | string | Foreign key to source provenance registry |
| `verification_status` | category | Status and evidence used to verify the observation |

Never combine different `price_basis` categories into one training target without a justified, documented modelling design.

## Provenance registry

Every dataset should have: `source_id`, provider, dataset name/version, source URL, access date, licence/terms, attribution, spatial coverage, temporal coverage, CRS, resolution, processing notes, quality flags and contact/reference information where applicable.
