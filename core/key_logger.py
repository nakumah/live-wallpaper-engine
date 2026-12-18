"""Keyboard input monitoring and event handling.

This module provides real-time keyboard monitoring using the pynput library.
It runs in a separate thread to avoid blocking the main UI thread.

The KeyLoggerWorker is a Qt worker object that emits signals when keyboard
events occur, allowing the main thread to respond to key presses without
blocking on input.

Attributes:
    KeyLoggerWorker: Qt worker for keyboard monitoring.

Example:
    Use in a Qt application::

        from core.key_logger import KeyLoggerWorker
        from PySide6.QtCore import QThread

        # Create worker and thread
        worker = KeyLoggerWorker()
        thread = QThread()

        # Move worker to thread
        worker.moveToThread(thread)

        # Connect signals
        worker.keyReleased.connect(handle_key)

        # Start
        thread.start()
        worker.start()
"""
from uuid import uuid4

from pynput.keyboard import Key, KeyCode, Listener

from PySide6.QtCore import Signal, QObject


class KeyLoggerWorker(QObject):
    """Qt worker for monitoring keyboard input.

    This class monitors keyboard input using pynput's Listener and emits
    Qt signals when keys are pressed or released. It's designed to run
    in a separate thread to maintain UI responsiveness.

    The worker can be used with Qt's thread infrastructure via moveToThread()
    and communicates with the main thread through signals.

    Attributes:
        keyPressed (Signal): Emitted when a key is pressed.
            Args: str - The key that was pressed.
        keyReleased (Signal): Emitted when a key is released.
            Args: str - The key that was released.
        started (Signal): Emitted when monitoring starts.
        stopped (Signal): Emitted when monitoring stops.
        error (Signal): Emitted when an error occurs.
            Args: Exception - The error that occurred.

    Args:
        __loggerId (str, optional): Unique identifier for this logger.
            Defaults to a UUID if not provided.
        parent (QObject, optional): Qt parent object.

    Example:
        Monitor keyboard input::

            worker = KeyLoggerWorker()

            def on_key_released(key):
                print(f"Key released: {key}")

            worker.keyReleased.connect(on_key_released)
            worker.start()

            # In a Qt thread context
            # worker.stop() to stop monitoring

    Note:
        - This worker should be run in a separate QThread
        - Use signals to communicate with the main thread
        - Call start() to begin monitoring
        - Call stop() to end monitoring
        - Requires pynput library with keyboard access permissions
    """

    keyPressed = Signal(str)
    keyReleased = Signal(str)
    started = Signal()
    stopped = Signal()
    error = Signal(object)

    def __init__(self, __loggerId: str = None, parent=None):
        """Initialize the KeyLoggerWorker.

        Args:
            __loggerId (str, optional): Unique identifier for this logger instance.
                If not provided, a UUID will be generated.
            parent (QObject, optional): Qt parent object for memory management.

        Note:
            The double underscore prefix on __loggerId makes it a name-mangled
            private attribute, following Python conventions.
        """
        super().__init__(parent=parent)
        self.__loggerId: str = __loggerId or str(uuid4())
        self.__listener: Listener | None = None

        self.__initialize()

    # region initialize

    def __initialize(self):
        """Initialize the worker's internal state.

        This method is called during initialization. Currently it's a
        placeholder for any future initialization logic.

        Note:
            The listener is not created here to allow proper error handling
            when start() is called.
        """
        pass

    # endregion

    # region event handlers
    def onKeyPress(self, key: Key | KeyCode | None):
        """Handle keyboard press events.

        Called by pynput's Listener when a key is pressed. Processes the key
        and emits the keyPressed signal.

        Args:
            key (Key | KeyCode | None): The key that was pressed.
                Can be a special Key enum or a KeyCode with character.

        Note:
            This is called from the pynput listener's internal thread.
            Signal emission is thread-safe.

        See Also:
            __processKey: Internal method that processes the key
        """
        self.__processKey(key, self.keyPressed)

    def onKeyRelease(self, key: Key | KeyCode | None):
        """Handle keyboard release events.

        Called by pynput's Listener when a key is released. Processes the key
        and emits the keyReleased signal.

        Args:
            key (Key | KeyCode | None): The key that was released.
                Can be a special Key enum or a KeyCode with character.

        Note:
            This is called from the pynput listener's internal thread.
            Signal emission is thread-safe.

        See Also:
            __processKey: Internal method that processes the key
        """
        self.__processKey(key, self.keyReleased)

    # endregion

    # region workers
    @staticmethod
    def __processKey(key: Key | KeyCode | None, _signal):
        """Process a keyboard key and emit appropriate signal.

        Converts key objects to strings and emits the provided signal.
        Handles special keys and character keys uniformly.

        Args:
            key (Key | KeyCode | None): The key to process. Can be:
                - Key enum value (special keys like Shift, Enter, etc.)
                - KeyCode with a character
                - None (invalid key)
            _signal (Signal): The Qt signal to emit with the key string.

        Returns:
            None: Always returns None for compatibility.

        Note:
            - None keys are silently ignored
            - Invalid key types are silently ignored
            - The signal is emitted with the string representation of the key

        Example:
            This method converts key objects to strings::

                Key.shift → "Key.shift"
                KeyCode(char='a') → "a"
                None → (ignored, no signal)
        """
        if key is None:
            return None
        elif isinstance(key, (Key, KeyCode)):
            val = str(key)
        else:
            return None
        _signal.emit(val)
        return None

    def start(self):
        """Start monitoring keyboard input.

        Creates a pynput Listener for keyboard events and starts it.
        Emits the 'started' signal on success or 'error' signal on failure.

        The listener runs in a background thread managed by pynput, allowing
        the Qt worker to remain responsive.

        Raises:
            Silently catches exceptions and emits them via the error signal
            instead of raising. This allows the application to continue
            running even if keyboard monitoring fails.

        Signals:
            started: Emitted when listener is successfully started.
            error: Emitted if listener creation or starting fails.
                Args: Exception - The error that occurred

        Example:
            Start monitoring with error handling::

                worker = KeyLoggerWorker()
                worker.error.connect(lambda e: print(f"Error: {e}"))
                worker.keyReleased.connect(lambda k: print(f"Key: {k}"))
                worker.start()

        Note:
            - Requires platform-specific keyboard permissions
            - On Windows: Usually works with admin or standard privileges
            - Previous listener is replaced if start() is called multiple times
        """
        try:
            self.__listener = Listener(on_press=self.onKeyPress, on_release=self.onKeyRelease)
            self.__listener.start()
            self.started.emit()
        except Exception as e:
            self.error.emit(e)
            self.__listener = None

    def stop(self):
        """Stop monitoring keyboard input.

        Stops the pynput listener if it's running and cleans up resources.
        Emits the 'stopped' signal when done.

        Signals:
            stopped: Emitted after listener is stopped.

        Note:
            - Safe to call even if listener isn't running
            - After calling stop(), the worker can be restarted with start()
            - Should be called before destroying the worker

        Example:
            Clean shutdown::

                worker.stop()
                thread.quit()
                thread.wait()
        """
        if self.__listener:
            self.__listener.stop()

        self.__listener = None
        self.stopped.emit()

    def dump(self):
        """Dump logging data (not implemented).

        This method is a placeholder for future functionality to export
        or display the logged key data.

        Raises:
            NotImplementedError: This feature is not yet implemented.

        Note:
            Currently, keys are not being logged to storage due to threading
            complexities with database access. This would be used to export
            any logged data once implemented.
        """
        raise NotImplementedError("Function not implemented")

    # endregion

    keyPressed = Signal(str)
    keyReleased = Signal(str)
    started = Signal()
    stopped = Signal()
    error = Signal(object)

    def __init__(self, __loggerId: str = None, parent=None):
        super().__init__(parent=parent)
        self.__loggerId: str = __loggerId or str(uuid4())
        self.__listener: Listener | None = None

        self.__initialize()

    # region initialize

    def __initialize(self):
        pass

    # endregion

    # region event handlers
    def onKeyPress(self, key: Key | KeyCode | None):
        self.__processKey(key, self.keyPressed)

    def onKeyRelease(self, key: Key | KeyCode | None):
        self.__processKey(key, self.keyReleased)

    # endregion

    # region workers
    @staticmethod
    def __processKey(key: Key | KeyCode | None, _signal):
        if key is None:
            return None
        elif isinstance(key, (Key, KeyCode)):
            val = str(key)
        else:
            return None
        _signal.emit(val)
        return None

    def start(self):
        try:
            self.__listener = Listener(on_press=self.onKeyPress, on_release=self.onKeyRelease)
            self.__listener.start()
            self.started.emit()
        except Exception as e:
            self.error.emit(e)
            self.__listener = None

    def stop(self):
        if self.__listener:
            self.__listener.stop()

        self.__listener = None
        self.stopped.emit()

    def dump(self):
        raise NotImplementedError("Function not implemented")

    # endregion

