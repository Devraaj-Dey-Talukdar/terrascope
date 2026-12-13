# TerraScope

**A research-grade geospatial intelligence framework for urban expansion analysis and land-price forecasting in the Kolkata Metropolitan Area.**

> Status: project foundation / early research setup. No predictive models or verified land-price estimates have been produced yet.

TerraScope will integrate open geospatial data, satellite observations, infrastructure indicators, demographic information and appropriately sourced property-market observations to study where urban development is occurring and how land values vary across the Kolkata Metropolitan Area (KMA).

## Research objectives

1. Map and quantify historical land-cover and built-up expansion.
2. Identify spatial, infrastructure, demographic and environmental indicators associated with urban growth.
3. Estimate land prices from clearly labelled property observations and spatial features.
4. Evaluate whether urban-growth indicators add predictive value to future land-price forecasts.
5. Communicate outputs with uncertainty, provenance and spatial/temporal validation.

## Research questions

- Where has built-up land expanded, and how has the pattern changed over time?
- Which location and infrastructure characteristics are associated with observed urban transitions?
- How accurately can land prices be estimated for locations and time periods held out from model training?
- Do satellite-derived development indicators improve urban-growth and price models?
- How sensitive are future projections to alternative development and infrastructure scenarios?

## Scope and initial assumptions

| Setting | Initial value |
|---|---|
| Study region | Kolkata Metropolitan Area (KMA); authoritative boundary to be sourced and documented |
| Analysis unit | 500 m × 500 m grid, with 1 km sensitivity analysis |
| Metric analysis CRS | EPSG:32645 (UTM zone 45N); verify against the selected study boundary |
| Interchange CRS | EPSG:4326 |
| Historical study window | 2015–2026, subject to per-dataset availability and quality |
| Forecast horizons | 2028, 2030 and 2035; research scenarios, not guarantees |
| Main outputs | Urban transition probability, land-price estimates, scenario forecasts and uncertainty |

The boundary, grid origin, dates and feature definitions will be versioned. Do not compare results produced with different boundary or grid definitions without explicitly documenting the change.

## Repository structure

```text
terrascope/
├── configs/                 # Version-controlled project configuration
├── data/
│   ├── raw/                  # Original source data (not committed)
│   ├── interim/              # Temporary/partially processed data (not committed)
│   ├── processed/            # Analysis-ready datasets (not committed by default)
│   ├── features/             # Model feature tables (not committed by default)
│   └── README.md             # Data layout and provenance rules
├── docs/                     # Research and technical specifications
├── notebooks/                # Exploratory and research notebooks
├── reports/                  # Generated reports and figures
├── src/terrascope/           # Reusable Python package
│   ├── data/                 # Ingestion and data validation
│   ├── features/             # Spatial and temporal feature engineering
│   ├── geospatial/           # Grid, geometry and spatial operations
│   ├── models/               # Model training and inference
│   └── evaluation/           # Spatial/temporal validation and metrics
└── tests/                    # Automated tests
```

## Getting started

### 1. Requirements

- Python 3.11 or 3.12
- Git
- A virtual environment

### 2. Create an environment

**Windows PowerShell**

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -e ".[geo,dev]"
```

**macOS / Linux**

```bash
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -e ".[geo,dev]"
```

Install additional groups only when needed:

```bash
pip install -e ".[ml,satellite,research]"
```

Some satellite services require separate accounts, API credentials or terms acceptance. Credentials belong in local environment variables or an ignored `.env` file, never in Git.

### 3. Check the project configuration

```bash
terrascope validate-config
terrascope project-info
```

The commands read `configs/project.yaml` by default. Supply `--config path/to/file.yaml` to use another configuration.

### 4. Run tests

```bash
pytest
```

## Data principles

- Record the source, access date, licence/terms, spatial and temporal coverage, processing steps and limitations for every dataset.
- Keep transaction prices, government guideline/market values and advertised listing prices as distinct target types.
- Never describe asking prices as verified transaction prices.
- Do not fabricate missing observations or silently interpret missing POIs as absence of infrastructure.
- Preserve raw source data where permitted; keep raw datasets out of Git unless their licence and size explicitly permit versioning.
- Prefer reproducible scripts and documented transformations over manual edits.

See [Data governance](docs/DATA_GOVERNANCE.md) and [Data dictionary](docs/DATA_DICTIONARY.md).

## Research quality safeguards

- Use spatial block holdouts; random row splits can leak information between neighbouring cells.
- Use time-based backtests and ensure every feature was available at the forecast origin.
- Compare models against interpretable baselines.
- Report uncertainty and limitations alongside point estimates.
- Treat SHAP and other model explanations as descriptions of model behaviour, not causal evidence.
- Evaluate flood exposure, wetlands, water bodies, planning restrictions and other constraints separately from market potential.

## Current development stage

The initial commit establishes the package layout, configuration, documentation and tests. Data ingestion, KMA boundary selection, grid generation, satellite processing and predictive modelling are planned work—not completed capabilities.

See [Research plan](docs/RESEARCH_PLAN.md), [Architecture](docs/ARCHITECTURE.md) and [Work log](docs/WORKLOG.md).

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Research decisions, dataset changes and model experiments should be documented so results can be reproduced.

## Licence

No software licence has been selected yet. A licence will be added after project ownership and intended distribution are confirmed and dataset terms have been reviewed. Until then, do not assume that this repository or any associated data is licensed for reuse.
