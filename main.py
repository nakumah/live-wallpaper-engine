"""ActiveWallpaper - Interactive OpenGL wallpaper engine.

This module serves as the entry point for the ActiveWallpaper application.
It initializes the Qt application, creates the main window, and sets up the
MVC architecture for the interactive wallpaper.

The application responds to keyboard input and ambient sound to create
real-time visual effects using OpenGL.

Example:
    Run the application directly::

        python main.py

Attributes:
    None

Note:
    This is the main entry point for the application. The application uses:
    - PySide6 for the GUI framework
    - OpenGL for rendering
    - PyAudio for sound input
    - PyInput for keyboard handling

"""
import os
import sys

from PySide6.QtWidgets import QApplication

from controllers.main_window_controller import MainWindowController
from views.main_window import MainWindow

# os.environ["QT_QPA_PLATFORM"] = "windows:darkmode=0"  # disable dark mode support

if __name__ == "__main__":
    """Initialize and run the ActiveWallpaper application.

    This creates the Qt application, initializes the main window,
    sets up the controller, and starts the event loop.

    The application flow:
    1. Create Qt application
    2. Create main window (UI)
    3. Create main controller (logic)
    4. Show window
    5. Enter event loop
    """
    app = QApplication(sys.argv)
    window = MainWindow()
    mainController = MainWindowController(view=window)
    window.show()
    sys.exit(app.exec())
