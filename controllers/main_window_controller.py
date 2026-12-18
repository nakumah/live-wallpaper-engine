"""Main application controller for ActiveWallpaper.

This module implements the Controller component of the Model-View-Controller
architecture. It manages the application's business logic, coordinates between
the view (MainWindow) and worker threads (KeyLoggerWorker, SoundListener),
and handles events from user input and audio.

The controller:
- Owns and manages the keyboard and audio worker threads
- Connects worker signals to event handlers
- Updates the view based on worker events
- Coordinates application state

Attributes:
    MainWindowController: The main application controller class.

Example:
    Usage in the application::

        from views.main_window import MainWindow
        from controllers.main_window_controller import MainWindowController

        window = MainWindow()
        controller = MainWindowController(view=window)
        window.show()
"""
from traceback import print_exception

from PySide6.QtCore import QThread

from core.api.key_logger import api_log_key
from core.db_manager import DatabaseManager, DatabaseResults
from core.key_logger import KeyLoggerWorker
from core.sound_listener import SoundListener
from views.main_window import MainWindow


class MainWindowController:
    """Main controller coordinating UI and worker threads.

    This class manages the application's MVC architecture, coordinating between
    the main window (view), worker threads (keyboard and audio), and the GL
    widget (view component).

    Key responsibilities:
    - Creating and managing worker threads
    - Handling keyboard input events
    - Handling audio events
    - Database operations (WIP)
    - Coordinating visual updates

    Attributes:
        __view (MainWindow): The main window view.
        keyLogger (KeyLoggerWorker): Worker for keyboard monitoring.
        soundListener (SoundListener): Worker for audio monitoring.
        loggerThread (QThread): Thread for keyboard worker.
        soundListenerThread (QThread): Thread for audio worker.
        dbThread (QThread): Thread for database worker (not used).
        dbManager (DatabaseManager): Database manager (commented out).

    Args:
        view (MainWindow): The main window to control.

    Example:
        Initialize and use the controller::

            window = MainWindow()
            controller = MainWindowController(view=window)

            # Keyboard and audio workers are automatically started
            # Events from workers trigger visual updates in the GL widget

    Note:
        - Workers are automatically started in __init__
        - Thread cleanup should be handled on application shutdown
        - Database functionality is currently disabled (threading issues)
        - All worker events are handled through Qt signals (thread-safe)

    Thread Architecture:
        Main Thread:
        - GUI rendering
        - Signal handling
        - Event loop

        KeyLogger Thread:
        - Monitors keyboard input
        - Emits keyReleased signal to main thread

        SoundListener Thread:
        - Monitors microphone
        - Emits ampReady signal to main thread

        Database Thread (disabled):
        - Manages database operations
        - Would handle async queries
    """
    def __init__(self, view: MainWindow):
        """Initialize the MainWindowController.

        Sets up worker threads and starts monitoring for keyboard and audio input.
        Workers run in separate threads to keep the UI responsive.

        Args:
            view (MainWindow): The main window to control.

        Workflow:
            1. Store reference to view
            2. Create KeyLoggerWorker for keyboard monitoring
            3. Create SoundListener for audio monitoring
            4. Create worker threads
            5. Move workers to threads
            6. Configure signal-slot connections
            7. Start threads and workers

        Note:
            - Database manager is commented out (threading issues)
            - Workers are started automatically
            - Cleanup should be handled in application shutdown

        Raises:
            Any exceptions from worker initialization are propagated.
        """
        self.__view = view
        self.keyLogger = KeyLoggerWorker()
        # self.dbManager = DatabaseManager()
        self.soundListener = SoundListener()

        self.loggerThread = QThread()
        self.dbThread = QThread()
        self.soundListenerThread = QThread()

        self.keyLogger.moveToThread(self.loggerThread)
        # self.dbManager.moveToThread(self.dbThread)
        self.soundListener.moveToThread(self.soundListenerThread)

        self.__configure()

        self.loggerThread.start()
        # self.dbThread.start()
        self.soundListenerThread.start()

        # self.dbManager.initialize()
        self.keyLogger.start()
        self.soundListener.start()



    def __configure(self):
        """Configure signal-slot connections for worker threads.

        Connects worker signals to event handler methods in the controller.
        This allows the controller to respond to events from worker threads.

        Connections:
            - keyLogger.keyReleased → handleLoggerKeyPressed
            - keyLogger.error → handleKeyLoggerError
            - soundListener.ampReady → handleListenerReady
            - (dbManager.resultReady → handleDBResults) [disabled]

        Note:
            Called automatically from __init__.
        """
        self.keyLogger.keyReleased.connect(self.handleLoggerKeyPressed)
        self.keyLogger.error.connect(self.handleKeyLoggerError)

        # self.dbManager.resultReady.connect(self.handleDBResults)

        self.soundListener.ampReady.connect(self.handleListenerReady)


    # region event handlers
    def handleListenerReady(self, amp: float):
        """Handle audio amplitude event from sound listener.

        Called when the SoundListener emits a new amplitude value.
        Applies audio-based visual effects to the GL widget.

        Args:
            amp (float): The normalized amplitude value from the microphone.
                Typically in range [0.0, 1.0+], but can exceed 1.0 for loud audio.

        Note:
            - Called approximately 10 times per second (100ms interval)
            - Runs in the main thread (signal execution)
            - Updates visual feedback in real-time
        """
        self.view.glWidget.applyNoise(amp)

    def handleDBResults(self, res: DatabaseResults):
        """Handle database operation results.

        Called when database operations complete (not currently used).

        Args:
            res (DatabaseResults): Result object containing query results or errors.

        Note:
            This feature is currently disabled due to threading complexities.
        """
        print(res.taskId())
        if not res.state():
            print_exception(res.error())
            return

        if res.taskId() == "log_key":
            pass

    def handleLoggerKeyPressed(self, key: str):
        """Handle keyboard input event from key logger.

        Called when the KeyLoggerWorker detects a key release.
        Creates a visual node at a random landscape position.

        Args:
            key (str): String representation of the key that was released.
                Examples: "Key.shift", "a", "1", etc.

        Note:
            - Called for every key release (very frequent during typing)
            - Runs in the main thread (signal execution)
            - Keys are logged here (database logging is disabled)
            - Visual node is created by GLWidget.addNode()
        """
        # self.dbManager.execute(api_log_key, (key,), "log_key")
        self.view.glWidget.addNode(key)

    def handleKeyLoggerError(self, error: Exception):
        """Handle errors from the key logger worker.

        Called when the KeyLoggerWorker encounters an error.
        Prints the error traceback for debugging.

        Args:
            error (Exception): The exception that occurred in the worker.

        Note:
            - Called only when errors occur (not for every key)
            - Runs in the main thread (signal execution)
            - Errors typically indicate hardware/permission issues
            - Application continues running even after errors
        """
        print_exception(error)

    # endregion
    # region setters

    def setView(self, view: MainWindow):
        """Set the view (main window) for this controller.

        Updates the reference to the main window. This allows changing
        which window the controller controls.

        Args:
            view (MainWindow): The new main window to control.

        Note:
            This method is typically not used after initialization.
            The view is set in __init__ and remains unchanged.
        """
        self.__view = view

    # endregion

    # region getters
    @property
    def view(self):
        """Get the controlled view (main window).

        Returns:
            MainWindow: The main window this controller manages.

        Example:
            Access GL widget through controller::

                controller = MainWindowController(window)
                gl_widget = controller.view.glWidget
        """
        return self.__view

    # endregion
