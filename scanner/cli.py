import argparse
from pathlib import Path


def parse_args(argv=None):
    parser = argparse.ArgumentParser(
        description="REST API Access Control Security Scanner"
    )

    parser.add_argument(
        "--mode",
        choices=["all", "bola", "bfla"],
        default="all",
        help="Select scanning mode (default: all)",
    )

    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path(__file__).resolve().parent / "reports",
        help="Directory for saving scan reports",
    )

    return parser.parse_args(argv)