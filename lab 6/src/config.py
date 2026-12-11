from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]


def load_config(path=ROOT / "configs" / "config.yaml"):
    with open(path, encoding="utf-8") as file:
        return yaml.safe_load(file)
