from terrascope.cli import main


def test_validate_config_command() -> None:
    assert main(["validate-config"]) == 0


def test_project_info_command(capsys) -> None:
    assert main(["project-info"]) == 0
    output = capsys.readouterr().out
    assert "Kolkata Metropolitan Area" in output
