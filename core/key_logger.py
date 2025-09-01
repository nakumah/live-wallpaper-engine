from uuid import uuid4

from pynput.keyboard import Key, KeyCode, Listener

from PySide6.QtCore import Signal, QObject

class KeyLoggerWorker(QObject):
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

