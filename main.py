from PyQt5 import QtWidgets, QtCore
from form import Ui_Form
import sys
import subprocess
import re

def run_command(cmd):
    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=3
        )
        return result.stdout
    except subprocess.TimeoutExpired:
        return ""

def connect():
    run_command(['warp-cli', 'connect'])

def disconnect():
    run_command(['warp-cli', 'disconnect'])

def get_status():
    temp = run_command(['warp-cli', 'status'])
    match = re.search(r"Status update:\s*(\w+)", temp)
    if match:
        return match.group(1)
    return "Unknown"


class App(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Form()
        self.ui.setupUi(self)

        self.connect_btn = self.ui.connect_btn
        self.disconnect_btn = self.ui.disconnect_btn

        self.connect_btn.clicked.connect(connect)
        self.disconnect_btn.clicked.connect(disconnect)

        # 🔥 Таймер замість while
        self.timer = QtCore.QTimer()
        self.timer.timeout.connect(self.update_ui)
        self.timer.start(500)  # кожну секунду

    def update_ui(self):
        status = get_status()

        if status == 'Connected':
            self.connect_btn.setEnabled(False)
            self.disconnect_btn.setEnabled(True)

        elif status == 'Disconnected':
            self.connect_btn.setEnabled(True)
            self.disconnect_btn.setEnabled(False)

        else:
            # якщо невідомий статус — обидві активні
            self.connect_btn.setEnabled(True)
            self.disconnect_btn.setEnabled(True)


app = QtWidgets.QApplication(sys.argv)
window = App()
window.show()
sys.exit(app.exec_())