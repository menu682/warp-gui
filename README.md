# 🚀 WARP GUI

Simple GUI wrapper for `warp-cli` on Linux (Kubuntu).

## ⚙️ Setup & Run

Make the main script executable:
```bash
chmod +x warp-gui/main.py
```
Create a desktop shortcut file:
```bash
~/.local/share/applications/warp-gui.desktop
```
Add the following content to the .desktop file:
```bash
[Desktop Entry]
Name=WARP GUI
Exec=python3 /path_to_warp-gui/main.py
Icon=network-vpn
Type=Application
Terminal=false
Categories=Network;
```
If the application does not appear in the KDE menu, refresh the system application cache:
```bash
kbuildsycoca5 --noincremental
```
Alternatively, restart your KDE session.

⚠️ Notes
Replace /path_to_warp-gui/ with the absolute path to your project directory
It is recommended to use a virtual environment (venv) if dependencies are installed there
Ensure warp-cli is installed and available in the system PATH
