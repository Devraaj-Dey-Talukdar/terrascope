# Work Log

## 2026-12-13 — Project foundation

### Established

- Project name: TerraScope.
- Study region: Kolkata Metropolitan Area.
- Research objective: urban expansion analysis plus land-price estimation/forecasting.
- Initial grid: 500 m, with a 1 km sensitivity analysis.
- Initial metric CRS candidate: EPSG:32645, pending boundary-level verification.
- Historical window: 2015–2026, subject to source coverage.
- Forecast horizons: 2028, 2030 and 2035.

### Created

- Python package and minimal CLI scaffold.
- Project configuration file.
- Research plan, architecture, data dictionary and governance documentation.
- Test and lint configuration.

### Not yet done

- Authoritative KMA boundary selection.
- Dataset acquisition or licence verification.
- Grid generation and OSM extraction.
- Satellite image processing.
- Property-price data access audit.
- Model training or predictive claims.

### Next milestone

Select and document the authoritative KMA boundary, build the stable 500 m grid, and implement the first OSM ingestion pipeline.
