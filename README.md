# PowerPilot

PowerPilot is a Windows power-management utility built with Python. It monitors the laptop's battery and power state and automatically switches between different Windows power profiles.

The goal is to make switching between performance, balanced usage, and emergency battery-saving behavior automatic while still providing manual controls through the Windows system tray.

> **Status:** 🚧 Early development / WIP  
> The core power-profile switching, automatic battery monitoring, system tray controls, notifications, configuration, and power-plan provisioning are implemented. Startup integration and further refinement are still in progress.

## Features

### 🚀 Apex Mode
Performance-focused power profile.

When the laptop is connected to AC power, Automatic Mode selects the Apex profile.

### 💻 Battery Smart
Balanced everyday power profile.

When the laptop is unplugged and its battery is above the configured threshold, Automatic Mode selects Battery Smart.

### 🔋 Emergency Battery
Power-saving profile for low battery situations.

When the battery reaches the configured automatic threshold, Automatic Mode switches to Emergency Battery.

There is also an additional safety rule: when the battery reaches **6% or below while a manual profile is selected**, PowerPilot automatically leaves Manual Mode and forces Emergency Battery.

### 🤖 Automatic Mode

PowerPilot continuously checks the current power state.

The current logic is:

```text
                    ┌── Plugged in ──────────► 🚀 Apex
                    │
Battery / AC state ─┤
                    │
                    ├── Unplugged + battery > threshold
                    │                         └────► 💻 Battery Smart
                    │
                    └── Unplugged + battery ≤ threshold
                                              └────► 🔋 Emergency Battery
```

The default battery threshold is **20%** and the polling interval is **10 seconds**.

### 🎛️ Manual Mode

The system tray menu allows the user to manually select:

- Apex Mode
- Battery Smart
- Emergency Battery
- Automatic Mode

Changing the manual profile immediately wakes the main monitoring loop rather than waiting for the next polling interval.

### 🖥️ System Tray

PowerPilot runs in the background with a system-tray icon.

The icon changes according to the active profile:

- Apex
- Battery Smart
- Emergency Battery

### 🔔 Windows Notifications

PowerPilot can display a Windows notification whenever a profile is activated.

### ⚡ Automatic Power-Plan Provisioning

On startup, PowerPilot checks whether the configured power-plan GUIDs exist.

If a configured plan is missing, `plans.py` can create a new plan by duplicating a Windows power-plan template and rename it appropriately.

The created GUIDs are saved to the user's PowerPilot configuration.

Current templates:

- Apex → Ultimate Performance template
- Battery Smart → Power Saver template when provisioning is required
- Emergency Battery → Power Saver template when provisioning is required

> **Note:** The default configuration currently uses Windows' documented built-in schemes for High Performance, Balanced, and Power Saver. Provisioning is used when the configured GUID is not available.

## How It Works

PowerPilot is split into small Python modules, each responsible for a specific part of the application.

```text
                    ┌─────────────────┐
                    │     main.py     │
                    │ Application loop│
                    └────────┬────────┘
                             │
          ┌──────────────────┼──────────────────┐
          ▼                  ▼                  ▼
   ┌─────────────┐    ┌─────────────┐    ┌─────────────┐
   │  battery.py │    │  profiles.py│    │   tray.py   │
   │ Battery/AC  │    │ powercfg    │    │ System tray │
   │ detection   │    │ switching   │    │ controls    │
   └─────────────┘    └─────────────┘    └─────────────┘
          │                  │                  │
          └──────────────────┼──────────────────┘
                             ▼
                    ┌─────────────────┐
                    │   settings.py  │
                    │ Configuration   │
                    └─────────────────┘
                             │
                             ▼
                    %APPDATA%\PowerPilot
                         config.json

                    ┌─────────────────┐
                    │    plans.py     │
                    │ Plan detection  │
                    │ and provisioning│
                    └─────────────────┘

                    ┌─────────────────┐
                    │notifications.py │
                    │ Windows toasts  │
                    └─────────────────┘
```

### Main loop

`main.py`:

1. Loads the configuration.
2. Checks/provisions configured power plans.
3. Starts the system tray in a background thread.
4. Checks the current battery and AC state.
5. Determines the target power profile.
6. Activates the Windows power plan using `powercfg`.
7. Updates the tray icon.
8. Shows a notification when the profile changes.
9. Waits for either a tray action or the next polling interval.

### Battery detection

`battery.py` uses `psutil.sensors_battery()` to obtain:

- Battery percentage
- Whether the charger is connected

The result is used to determine which profile should be active.

### Power-plan switching

`profiles.py` calls Windows' built-in `powercfg` command:

```text
powercfg /setactive <GUID>
```

This allows PowerPilot to activate the appropriate Windows power scheme.

### Power-plan provisioning

`plans.py` uses:

```text
powercfg -duplicatescheme
powercfg -changename
powercfg /query
```

to detect existing configured plans and create missing plans from Windows templates.

## Configuration

PowerPilot stores its configuration outside the source directory:

```text
%APPDATA%\PowerPilot\config.json
```

A default configuration is created automatically if the file does not exist.

Example:

```json
{
    "dev_guid": "8c5e7fda-e8bf-4a96-9a85-a6e23a8c635c",
    "battery_guid": "381b4222-f694-41f0-9685-ff5bb260df2e",
    "emergency_guid": "a1841308-3541-4fab-bc81-f71556f20b4a",
    "battery_threshold": 20,
    "auto_switch": true,
    "startup": true,
    "show_notifications": true,
    "poll_interval": 10,
    "mode": "auto",
    "manual_profile": "battery"
}
```

### Configuration options

| Option | Purpose |
|---|---|
| `dev_guid` | Windows power-plan GUID used for Apex |
| `battery_guid` | Windows power-plan GUID used for Battery Smart |
| `emergency_guid` | Windows power-plan GUID used for Emergency Battery |
| `battery_threshold` | Battery percentage at which Automatic Mode enters Emergency Battery |
| `auto_switch` | Reserved setting for automatic switching behavior |
| `startup` | Reserved setting for startup integration |
| `show_notifications` | Reserved setting for notification preferences |
| `poll_interval` | Number of seconds between automatic checks |
| `mode` | `auto` or `manual` |
| `manual_profile` | Selected manual profile |

## Default Windows Power Plans

The current default configuration uses these documented Windows power-scheme GUIDs:

| Power scheme | GUID | PowerPilot profile |
|---|---|---|
| High Performance | `8c5e7fda-e8bf-4a96-9a85-a6e23a8c635c` | 🚀 Apex |
| Balanced | `381b4222-f694-41f0-9685-ff5bb260df2e` | 💻 Battery Smart |
| Power Saver | `a1841308-3541-4fab-bc81-f71556f20b4a` | 🔋 Emergency Battery |

The project is designed to be able to provision replacement plans if configured GUIDs are not available.

## Project Structure

```text
PowerPilot/
│
├── assets/
│   ├── PowerPilot.ico
│   ├── apex.png
│   ├── automode.png
│   ├── battery.png
│   └── emergency.png
│
├── battery.py          # Battery and AC-state detection
├── main.py             # Main application loop
├── notifications.py    # Windows toast notifications
├── plans.py            # Power-plan detection/provisioning
├── profiles.py         # Activates Windows power plans
├── settings.py         # Configuration management
├── startup.py          # Startup integration (currently WIP)
├── tray.py             # System-tray interface
├── requirements.txt    # Python dependencies
└── .gitignore
```

## Tech Stack

### Language

- Python

### Libraries

- **psutil** — battery and power-state detection
- **Pillow** — loading tray icons
- **pystray** — Windows system-tray interface
- **Windows-Toasts** — Windows notifications

### Windows APIs / tools

- `powercfg` — Windows power-plan management
- Windows power schemes — profile switching and power configuration

### Packaging

- PyInstaller — packaging the Python application as a Windows executable

## Running From Source

PowerPilot is currently designed for Windows.

### 1. Clone the repository

```powershell
git clone https://github.com/SamuelSanthosamS/PowerPilot.git
cd PowerPilot
```

### 2. Create a virtual environment

```powershell
python -m venv .venv
```

Activate it:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```powershell
pip install -r requirements.txt
```

### 4. Run PowerPilot

```powershell
python main.py
```

PowerPilot will run in the background and provide its controls through the system tray.

> **Windows requirement:** PowerPilot uses the Windows `powercfg` command and is therefore intended for Windows systems.

## Building the Executable

The project can be packaged with PyInstaller.

The executable build process is still being refined. A future public release will provide a tested standalone executable through GitHub Releases rather than committing the executable directly to the source repository.

## Current Status

### Working

- [x] Battery percentage monitoring
- [x] AC/charger detection
- [x] Automatic profile selection
- [x] Manual profile selection
- [x] Windows power-plan activation
- [x] System tray interface
- [x] Dynamic tray icons
- [x] Profile-change notifications
- [x] Persistent configuration
- [x] Configuration stored in AppData
- [x] Power-plan existence checking
- [x] Missing power-plan provisioning

### In Development

- [ ] Finalize automatic power-plan customization
- [ ] Complete Windows startup integration
- [ ] Improve first-run setup
- [ ] Improve error handling
- [ ] Add robust configuration validation
- [ ] Test standalone EXE on clean Windows installations
- [ ] Prepare the first public release

## Roadmap

### v0.1 — Core Application

- Core automatic switching
- Manual controls
- Tray interface
- Notifications
- Persistent configuration

### v0.2 — Automated Setup

- Reliable first-run power-plan setup
- Custom Apex profile
- Custom Battery Smart profile
- Custom Emergency Battery profile
- Better validation and recovery

### v0.3 — User Experience

- Startup integration
- Better settings/configuration interface
- Improved notifications
- Better error messages
- Additional customization options

### v1.0 — Public Release

- Stable standalone EXE
- Tested clean installation
- Complete documentation
- GitHub Release
- Installation instructions
- Reliable upgrade behavior

## Known Limitations

PowerPilot is currently a Windows-focused early-development project.

Some configuration options are present for planned functionality but are not yet fully wired into the application.

The power-plan provisioning system currently uses Windows power-plan templates and does not yet apply all of the custom performance and battery-saving settings planned for the final profiles.

The standalone executable is not yet considered a stable public release.

## Why I Built It

PowerPilot started as a project to understand how Windows power management works and to build a lightweight utility around it.

Instead of manually changing Windows power plans, the goal is to let the system automatically choose an appropriate profile based on whether the laptop is plugged in and how much battery remains, while still allowing the user to override the decision from the system tray.

## License

License information will be added before the first public release.

## Project Status

PowerPilot is an independent personal software project and is currently under active development.

GitHub repository:

https://github.com/SamuelSanthosamS/PowerPilot
