import pytest
from pathlib import Path

from scanner.cli import parse_args


def test_default_arguments():
    args = parse_args([])

    assert args.mode == "all"
    assert args.output_dir.name == "reports"


@pytest.mark.parametrize("mode", ["all", "bola", "bfla"])
def test_valid_scan_modes(mode):
    args = parse_args(["--mode", mode])

    assert args.mode == mode


def test_custom_output_directory(tmp_path):
    output_dir = tmp_path / "custom-reports"

    args = parse_args([
        "--output-dir",
        str(output_dir),
    ])

    assert args.output_dir == output_dir
    assert isinstance(args.output_dir, Path)


def test_invalid_scan_mode():
    with pytest.raises(SystemExit) as exc:
        parse_args(["--mode", "invalid"])

    assert exc.value.code == 2