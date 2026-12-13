import pytest
import yaml

from pathlib import Path

from terrascope.config import ConfigError, load_config


PROJECT_ROOT = Path(__file__).resolve().parents[1]


def test_project_config_loads() -> None:
    config = load_config(PROJECT_ROOT / "configs" / "project.yaml")

    assert config["project"]["name"] == "TerraScope"
    assert config["study_area"]["name"] == "Kolkata Metropolitan Area"
    assert config["grid"]["cell_size_m"] == 500


def test_missing_config_raises(tmp_path: Path) -> None:
    with pytest.raises(ConfigError, match="not found"):
        load_config(tmp_path / "missing.yaml")


def test_non_mapping_config_raises(tmp_path: Path) -> None:
    path = tmp_path / "invalid.yaml"
    path.write_text(yaml.safe_dump(["not", "a", "mapping"]), encoding="utf-8")

    with pytest.raises(ConfigError, match="root"):
        load_config(path)
