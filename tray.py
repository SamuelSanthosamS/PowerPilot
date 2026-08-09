from pathlib import Path

import settings

from PIL import Image
from pystray import Icon, Menu, MenuItem

ASSETS = Path(__file__).parent / "assets"

config = None
wake_up = None


def initialize(app_config, event):
    global config, wake_up

    config = app_config
    wake_up = event


def load_icon(icon_name):
    return Image.open(ASSETS / icon_name)


def set_icon(profile):
    if profile == "apex":
        icon.icon = load_icon("apex.png")

    elif profile == "battery":
        icon.icon = load_icon("battery.png")

    elif profile == "emergency":
        icon.icon = load_icon("emergency.png")


def apex_mode(icon, item):
    config["mode"] = "manual"
    config["manual_profile"] = "apex"
    settings.save_config(config)

    wake_up.set()


def battery_smart(icon, item):
    config["mode"] = "manual"
    config["manual_profile"] = "battery"
    settings.save_config(config)

    wake_up.set()


def emergency_battery(icon, item):
    config["mode"] = "manual"
    config["manual_profile"] = "emergency"
    settings.save_config(config)

    wake_up.set()


def automatic_mode(icon, item):
    config["mode"] = "auto"
    settings.save_config(config)

    wake_up.set()


menu = Menu(
    MenuItem("🚀 Apex Mode", apex_mode),
    MenuItem("💻 Battery Smart", battery_smart),
    MenuItem("🔋 Emergency Battery", emergency_battery),
    MenuItem("🤖 Automatic Mode", automatic_mode),
)

icon = Icon(
    "PowerPilot",
    load_icon("battery.png"),
    "PowerPilot",
    menu,
)


def start():
    icon.run()