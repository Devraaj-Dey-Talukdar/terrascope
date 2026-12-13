# Contributing to TerraScope

TerraScope is an early-stage research project. Changes should favour reproducibility, transparent assumptions and explicit data provenance.

## Development workflow

1. Create a focused branch from `main`.
2. Make a small, reviewable change.
3. Add or update tests for reusable code.
4. Run `pytest` and `ruff check .` before opening a pull request.
5. Update the relevant documentation and work log.

## Data contributions

Before adding a dataset, document:

- provider and exact dataset/product name;
- source URL and access date;
- licence, terms of use and attribution requirements;
- spatial and temporal coverage;
- coordinate reference system and units;
- known quality limitations and transformations;
- whether the data contains personal, sensitive or restricted information.

Do not commit API keys, credentials, personal information, restricted data or large raw datasets. Ask before adding a dataset when its licence or redistribution rights are unclear.

## Research contributions

- Keep training, validation and test boundaries explicit.
- Avoid spatial leakage and temporal look-ahead.
- Record random seeds, package versions, configuration and dataset versions.
- Compare new methods against suitable baselines.
- Report negative results and uncertainty; do not cherry-pick metrics.
- Do not describe model associations as causal effects.
