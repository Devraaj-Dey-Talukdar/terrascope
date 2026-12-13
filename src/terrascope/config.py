"""Load and validate TerraScope project configuration."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import yaml


class ConfigError(ValueError):
    """Raised when the project configuration is missing or invalid."""


def load_config(path: str | Path = "configs/project.yaml") -> dict[str, Any]:
    """Load a YAML configuration file and perform basic structural checks."""
    config_path = Path(path)
    if not config_path.is_file():
        raise ConfigError(f"Configuration file not found: {config_path}")

    try:
        with config_path.open("r", encoding="utf-8") as file:
            config = yaml.safe_load(file)
    except yaml.YAMLError as exc:
        raise ConfigError(f"Invalid YAML in {config_path}: {exc}") from exc

    if not isinstance(config, dict):
        raise ConfigError("The configuration root must be a YAML mapping.")

    required_sections = {"project", "study_area", "grid", "periods", "paths"}
    missing = required_sections.difference(config)
    if missing:
        raise ConfigError(
            "Missing required configuration section(s): " + ", ".join(sorted(missing))
        )

    cell_size = config["grid"].get("cell_size_m")
    if not isinstance(cell_size, int) or cell_size <= 0:
        raise ConfigError("grid.cell_size_m must be a positive integer.")

    start_year = config["periods"].get("historical_start_year")
    end_year = config["periods"].get("historical_end_year")
    if not isinstance(start_year, int) or not isinstance(end_year, int) or start_year > end_year:
        raise ConfigError("Historical start/end years must be integers with start <= end.")

    return config
