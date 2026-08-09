from windows_toasts import WindowsToaster, Toast

toaster = WindowsToaster("PowerPilot")


def show_notification(title, message):

    toast = Toast()

    toast.text_fields = [
        title,
        message
    ]

    toaster.show_toast(toast)

def show_profile_notification(profile):
    if profile == "apex":
        show_notification(
            "Power Pilot",
            "Apex Mode Enabled"
        )
    elif profile == "battery":
        show_notification(
            "Power Pilot",
            "Smart Battery Mode Enabled"
        )
    elif profile == "auto":
        show_notification(
            "Power Pilot",
            "Automatic Mode Enabled"
        )
    elif profile == "emergency":
        show_notification(
            "Power Pilot",
            "Emergency Mode Enabled"
        )