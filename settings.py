import json
from pathlib import Path

APP_DIR = Path.home() / "AppData" / "Roaming" / "PowerPilot"
CONFIG_FILE = APP_DIR / "config.json"

DEFAULT_CONFIG = {
    "dev_guid": "8c5e7fda-e8bf-4a96-9a85-a6e23a8c635c",
    "battery_guid": "381b4222-f694-41f0-9685-ff5bb260df2e",
    "emergency_guid": "a1841308-3541-4fab-bc81-f71556f20b4a",
    "battery_threshold": 20 ,
    "auto_switch": True,
    "startup": True,
    "show_notifications": True,
    "poll_interval": 10,
    "mode": "auto",
    "manual_profile": "battery"
}


def load_config():
    APP_DIR.mkdir(parents=True, exist_ok=True)

    if not CONFIG_FILE.exists():
        save_config(DEFAULT_CONFIG.copy())

    with open(CONFIG_FILE, "r") as file:
        return json.load(file)


def save_config(config):
    APP_DIR.mkdir(parents=True, exist_ok=True)

    with open(CONFIG_FILE, "w") as file:
        json.dump(config, file, indent=4)