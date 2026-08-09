import threading

import battery
import notifications
import plans
import profiles
import settings
import tray

config = settings.load_config()

config = plans.setup_plans(config)

wake_up = threading.Event()

tray.initialize(config, wake_up)

threading.Thread(
    target=tray.start,
    daemon=True
).start()

current_profile = None

while True:
    wake_up.clear()

    target_profile = battery.get_target_profile(config)

    if target_profile != current_profile:
        profiles.activate_profile(target_profile)
        current_profile = target_profile

        if target_profile == config["dev_guid"]:
            tray.set_icon("apex")
            notifications.show_profile_notification("apex")

        elif target_profile == config["battery_guid"]:
            tray.set_icon("battery")
            notifications.show_profile_notification("battery")

        elif target_profile == config["emergency_guid"]:
            tray.set_icon("emergency")
            notifications.show_profile_notification("emergency")

    wake_up.wait(timeout=config["poll_interval"])
    