import subprocess


def activate_profile(guid):
    subprocess.run(
        ["powercfg", "/setactive", guid],
        check=True
    )