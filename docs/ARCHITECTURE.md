# Technical Architecture

## Architectural principle

Keep source ingestion, geospatial processing, feature engineering, modelling, evaluation and presentation as separate layers. Notebooks are for exploration; reusable transformations belong in `src/terrascope/`.

## Pipeline

```text
OpenStreetMap ───────────────┐
Sentinel-2 / Landsat ────────┤
Census / population ─────────┼─> ingestion + provenance
KMDA / government layers ──┤          |
Property observations ──────┘          v
                                  raw data store
                                        |
                                        v
                              validation + harmonization
                                        |
                                        v
                             spatial grid + feature store
                                  /             \
                                 v               v
                        urban transition     price estimation
                             model                 model
                                 \               /
                                  v             v
                                forecasting / scenarios
                                        |
                                        v
                             evaluation + uncertainty
                                        |
                                        v
                           maps, tables and research report
```

## Current package boundaries

- `data`: source ingestion, schemas and provenance metadata.
- `geospatial`: study boundary, grid, geometry and spatial joins.
- `features`: infrastructure, demographic, environmental and temporal features.
- `models`: urban transition, land-price regression and forecasting interfaces.
- `evaluation`: spatial/temporal splitters, metrics and diagnostics.
- `cli.py`: minimal command-line entry point and configuration checks.

## Spatial reference system

Use EPSG:4326 for data interchange. Use an appropriate projected CRS for metric operations. EPSG:32645 is the initial candidate for the Kolkata region; confirm the full boundary and area of use before freezing it. Do not calculate metric distances or areas directly in longitude/latitude degrees.

## Grid design

The initial target is a 500 m square grid, with a 1 km sensitivity analysis. The projected grid origin and extent must be fixed and stored in metadata. Each cell should have a stable identifier that does not depend on row ordering. Retain the cell geometry and the relationship to administrative units.

## Storage

- Raw and intermediate source files: local data store; excluded from Git by default.
- Vector layers and feature tables: GeoParquet / GeoPackage where appropriate.
- Raster imagery and derived raster layers: Cloud Optimized GeoTIFF where appropriate.
- Future multi-user spatial querying: PostgreSQL + PostGIS.
- Future data/version tracking: DVC or a documented immutable data-release mechanism.

## Reproducibility metadata

Each output should record source dataset IDs, access dates, licence/terms, processing code version, configuration hash, CRS, temporal interval, spatial extent, software versions and validation status.

## Future service layer

A dashboard/API is intentionally out of scope for the foundation milestone. Once research outputs are stable, a service layer can expose versioned model predictions and map tiles without mixing research logic into UI code.
