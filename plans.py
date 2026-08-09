import re
import subprocess

import settings

ULTIMATE_GUID = "e9a42b02-d5df-448d-aa00-03f14749eb61"
POWER_SAVER_GUID = "a1841308-3541-4fab-bc81-f71556f20b4a"


def run(command):
    result = subprocess.run(
        command,
        capture_output=True,
        text=True,
        check=True
    )
    return result.stdout.strip()


def create_plan(template_guid, name):
    output = run(
        ["powercfg", "-duplicatescheme", template_guid]
    )

    guid = re.search(
        r"([0-9a-fA-F-]{36})",
        output
    ).group(1)

    run(
        ["powercfg", "-changename", guid, name]
    )

    return guid


def plan_exists(guid):
    if not guid:
        return False

    try:
        subprocess.run(
            ["powercfg", "/query", guid],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            check=True
        )
        return True

    except subprocess.CalledProcessError:
        return False


def setup_plans(config):

    changed = False

    if not plan_exists(config["dev_guid"]):
        print("Creating Apex...")
        config["dev_guid"] = create_plan(
            ULTIMATE_GUID,
            "Apex"
        )
        changed = True

    if not plan_exists(config["battery_guid"]):
        print("Creating Battery Smart...")
        config["battery_guid"] = create_plan(
            POWER_SAVER_GUID,
            "Battery Smart"
        )
        changed = True

    if not plan_exists(config["emergency_guid"]):
        print("Creating Emergency Battery...")
        config["emergency_guid"] = create_plan(
            POWER_SAVER_GUID,
            "Emergency Battery"
        )
        changed = True

    if changed:
        settings.save_config(config)

    return config