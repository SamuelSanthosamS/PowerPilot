import psutil
import settings


def get_target_profile(config):
    battery = psutil.sensors_battery()

    print(f"Mode: {config['mode']}")
    print(f"Manual Profile: {config['manual_profile']}")
    print(f"Battery: {battery.percent}%")
    print(f"Plugged In: {battery.power_plugged}")

    if config["mode"] == "manual":

        if battery.percent <= 6:
            print("Battery <= 6%, forcing Emergency Battery")
            config["mode"] = "auto"
            settings.save_config(config)
            return config["emergency_guid"]

        if config["manual_profile"] == "apex":
            print(f"Returning Apex GUID: {config['dev_guid']}")
            return config["dev_guid"]

        elif config["manual_profile"] == "battery":
            print(f"Returning Battery GUID: {config['battery_guid']}")
            return config["battery_guid"]

        elif config["manual_profile"] == "emergency":
            print(f"Returning Emergency GUID: {config['emergency_guid']}")
            return config["emergency_guid"]

        else:
            print("ERROR: Unknown manual profile!")
            return None

    if battery.power_plugged:
        print(f"Auto -> Apex: {config['dev_guid']}")
        return config["dev_guid"]

    elif battery.percent > config["battery_threshold"]:
        print(f"Auto -> Battery Smart: {config['battery_guid']}")
        return config["battery_guid"]

    else:
        print(f"Auto -> Emergency: {config['emergency_guid']}")
        return config["emergency_guid"]