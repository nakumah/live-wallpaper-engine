import os
import sys

from PySide6.QtWidgets import QApplication

from controllers.main_window_controller import MainWindowController
from views.main_window import MainWindow

# os.environ["QT_QPA_PLATFORM"] = "windows:darkmode=0"  # disable dark mode support

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    mainController = MainWindowController(view=window)
    window.show()
    sys.exit(app.exec())
