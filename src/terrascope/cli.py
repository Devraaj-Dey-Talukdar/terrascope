"""Command-line entry point for TerraScope."""

from __future__ import annotations

import argparse
import json
import sys
from collections.abc import Sequence
from pathlib import Path

from terrascope import __version__
from terrascope.config import ConfigError, load_config


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="terrascope",
        description="Research tools for urban expansion and land-price dynamics.",
    )
    parser.add_argument(
        "--config",
        default="configs/project.yaml",
        help="Path to the project YAML configuration (default: configs/project.yaml).",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)
    subparsers.add_parser("validate-config", help="Validate the project configuration.")
    subparsers.add_parser("project-info", help="Print a summary of the configured study area.")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        config = load_config(Path(args.config))
    except ConfigError as exc:
        print(f"Configuration error: {exc}", file=sys.stderr)
        return 2

    if args.command == "validate-config":
        print(f"Configuration valid: {args.config}")
        return 0

    if args.command == "project-info":
        summary = {
            "name": config["project"].get("name", "TerraScope"),
            "version": __version__,
            "study_area": config["study_area"].get("name"),
            "cell_size_m": config["grid"].get("cell_size_m"),
            "historical_period": [
                config["periods"].get("historical_start_year"),
                config["periods"].get("historical_end_year"),
            ],
            "forecast_years": config["periods"].get("forecast_years", []),
            "boundary_status": config["study_area"].get("boundary", {}).get("status"),
        }
        print(json.dumps(summary, indent=2))
        return 0

    return 1


if __name__ == "__main__":
    raise SystemExit(main())
