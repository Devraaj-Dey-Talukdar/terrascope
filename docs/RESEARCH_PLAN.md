# TerraScope Research Plan

## Working title

**TerraScope: A Spatiotemporal Geospatial Learning Framework for Urban Expansion Analysis and Land-Price Dynamics in the Kolkata Metropolitan Area.**

## Scope

Initial study region: the Kolkata Metropolitan Area (KMA), West Bengal, India. The final boundary must be sourced from an authoritative planning or government source, archived with metadata, and frozen before grid generation. Candidate peripheral corridors are hypotheses for investigation, not pre-labelled growth hotspots.

## Research questions

1. How has built-up land changed spatially and temporally across the KMA?
2. Which accessibility, infrastructure, demographic, environmental and land-cover indicators are associated with observed urban transitions?
3. How well can property land prices be estimated for unseen locations and later time periods?
4. Do satellite-derived land-cover and development indicators improve urban-growth or land-price model performance?
5. Does integrating urban-transition probability improve future land-price forecasts relative to a price-only baseline?

## Hypotheses

- H1: Multi-source geospatial indicators improve held-out land-price estimation over simpler location-only baselines.
- H2: Satellite-derived built-up and land-cover change features improve prediction of subsequent urban transitions.
- H3: Urban-transition probability adds predictive information to future land-price forecasts.

These are hypotheses to test, not expected results.

## Work packages

### WP1 — Study area and provenance

- Select authoritative KMA boundary and administrative reference layers.
- Record boundary source, date, scale, CRS and any topology repairs.
- Define and freeze projected CRS, grid origin and cell size.

### WP2 — Data acquisition

- OpenStreetMap: roads, buildings, transport nodes and points of interest.
- Sentinel-2 / Landsat: seasonal imagery and land-cover indicators.
- Census / gridded population: demographic proxies with vintage and resolution documented.
- KMDA and government plans: existing and proposed infrastructure, with project status and dates.
- Property observations: transaction records where lawfully accessible; keep government benchmark and listing prices as distinct datasets.

### WP3 — Geospatial feature engineering

- Generate stable 500 m grid and a 1 km sensitivity grid.
- Compute road and POI density, distances and network accessibility.
- Produce cloud-masked seasonal satellite composites.
- Derive NDVI, NDBI and validated land-cover classes.
- Quantify built-up transitions and environmental constraints.

### WP4 — Urban expansion model

- Define a grid-level transition target from an explicit land-cover change threshold.
- Establish logistic regression and persistence baselines.
- Compare Random Forest and gradient-boosted trees.
- Investigate neighbourhood allocation / cellular automata only after transition probabilities are validated.

### WP5 — Land-price model

- Audit coverage, target definition, sample dates and property type.
- Establish hedonic and regularized linear baselines.
- Compare tree-based regression models.
- Keep transaction, guideline and asking prices separate.

### WP6 — Forecasting and integration

- Use rolling-origin temporal evaluation.
- Build conservative, baseline and accelerated scenarios using explicit assumptions.
- Compare price-only forecasting with models augmented by urban-growth features.
- Produce prediction intervals or calibrated uncertainty ranges.

### WP7 — Reporting

- Document data, methods, limitations and model cards.
- Publish maps and evaluation plots only with source attribution and uncertainty.
- Prepare a reproducible research report.

## Validation design

### Spatial validation

Use spatial blocks or geographically separated administrative areas for train/validation/test partitions. Do not randomly split adjacent grid rows. Where feasible, use spatial buffers to reduce leakage from nearby observations.

### Temporal validation

Use rolling-origin backtests. Feature values must reflect information available at the forecast origin. Infrastructure announced or completed after the origin cannot be used as if it were already known.

### Metrics

- Land-cover classification: class-wise precision/recall, macro F1, confusion matrix and IoU.
- Urban transition: precision, recall, F1, PR-AUC, ROC-AUC and calibration.
- Price estimation: MAE, RMSE, R-squared and robust percentage error where the target permits it.
- Forecasting: temporal MAE/RMSE, interval coverage and comparison with naive baselines.

## Key limitations to monitor

- Historical transaction-level land-price records may be sparse or inaccessible.
- Listing prices are not completed transaction values.
- Census vintages may be too infrequent for annual population-growth claims.
- OpenStreetMap completeness varies across place and time.
- Satellite indices are proxies; built-up classification requires reference validation.
- Spatial association does not establish causation.
- Model outputs are not investment guarantees or legal land-use determinations.
