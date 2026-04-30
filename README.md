🚀 Setup & Run

🔹 1. Make main script executable

chmod +x warp-gui/main.py

🔹 2. Create desktop shortcut

Create a .desktop file:

~/.local/share/applications/warp-gui.desktop


🔹 3. Add configuration to .desktop file

[Desktop Entry]
Name=WARP GUI
Exec=python3 /path_to_warp-gui/main.py
Icon=network-vpn
Type=Application
Terminal=false
Categories=Network;

🔹 4. Notes

Replace /path_to_warp-gui/ with the absolute path to your project directory
Make sure python3 points to the correct environment (preferably venv if used)
If the application does not appear in the menu, refresh KDE cache:

kbuildsycoca5 --noincremental
