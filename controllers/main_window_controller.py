from traceback import print_exception

from PySide6.QtCore import QThread

from core.api.key_logger import api_log_key
from core.db_manager import DatabaseManager, DatabaseResults
from core.key_logger import KeyLoggerWorker
from core.sound_listener import SoundListener
from views.main_window import MainWindow


class MainWindowController:
    def __init__(self, view: MainWindow):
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
        self.keyLogger.keyReleased.connect(self.handleLoggerKeyPressed)
        self.keyLogger.error.connect(self.handleKeyLoggerError)

        # self.dbManager.resultReady.connect(self.handleDBResults)

        self.soundListener.ampReady.connect(self.handleListenerReady)


    # region event handlers
    def handleListenerReady(self, amp: float):
        self.view.glWidget.setNoiseAmplitude(amp)

    def handleDBResults(self, res: DatabaseResults):
        print(res.taskId())
        if not res.state():
            print_exception(res.error())
            return

        if res.taskId() == "log_key":
            pass

    def handleLoggerKeyPressed(self, key: str):
        # self.dbManager.execute(api_log_key, (key,), "log_key")
        self.view.glWidget.addNode(key)

    def handleKeyLoggerError(self, error: Exception):
        print_exception(error)

    # endregion
    # region setters

    def setView(self, view: MainWindow):
        self.__view = view

    # endregion

    # region getters
    @property
    def view(self):
        return self.__view

    # endregion
