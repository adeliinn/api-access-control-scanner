import json
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
CONFIG_DIR = BASE_DIR / "config"

CONFIG_PATH = CONFIG_DIR / "bola-test-config.json"
BFLA_CONFIG_PATH = CONFIG_DIR / "bfla-test-config.json"


def load_config():
    with CONFIG_PATH.open("r", encoding="utf-8") as file:
        return json.load(file)


def load_bfla_config():
    with BFLA_CONFIG_PATH.open("r", encoding="utf-8") as file:
        return json.load(file)