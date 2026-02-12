import json
from pathlib import Path


def load_config():
    config_path = Path(__file__).parent / "config.json"

    try:
        with open(config_path, "r") as file:
            config = json.load(file)
    except FileNotFoundError:
        raise FileNotFoundError("config.json file not found")

    return config
