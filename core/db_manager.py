import sqlite3
import uuid
from typing import Callable, Any

from PySide6.QtCore import QObject, Signal


class DatabaseResults:
    def __init__(self, state: bool, value: Any, error: Exception | None, taskId: str = None):
        self.__state = state
        self.__value = value
        self.__error = error
        self.__taskId = taskId or str(uuid.uuid4())

    def state(self) -> bool:
        return self.__state

    def value(self) -> Any:
        return self.__value

    def taskId(self) -> str:
        return self.__taskId

    def error(self) -> Exception | None:
        return self.__error

    def setState(self, state: bool):
        self.__state = state

    def setValue(self, value):
        self.__value = value

    def setError(self, error: Exception | None):
        self.__error = error

class DatabaseManager(QObject):
    started = Signal()
    finished = Signal()
    resultReady = Signal(DatabaseResults)

    def __init__(self, parent=None):
        super().__init__(parent=parent)

        self.__file = "keystrokes.db"
        self.__conn = None

    def initialize(self):
        self.__conn = sqlite3.connect(self.__file)
        self.started.emit()

    def shutdown(self):
        if self.__conn is not None:
            self.__conn.close()
            self.__conn = None

        self.finished.emit()

    def setFile(self, file: str):
        self.__file = file

    def execute(self, task: Callable[[sqlite3.Connection, ...] , ...], args: tuple[...], taskId: str = None):
        """
        Executes the task on the database.
        The task must take the connection parameter and its optional arguments
        Every task has a task id, either provided by the user or generated randomly at runtime
        When a task completes, it emits the `resultsReady` signal carrying the results of the executions.
        See `DatabaseResults` for more information.

        if a connection fails, it will attempt to reconnect to the database, before running the task.

        Arguments:
            task (Callable[[sqlite3.Connection, ...], ...]): The task to be executed.
            args (tuple[sqlite3.Connection, ...]): arguments passed to the task.
            taskId (str): the task identifier. this is passed to the results to facilitate tracking

        Returns:
            None
        """
        try:
            if not isinstance(self.__conn, sqlite3.Connection):
                self.__conn = sqlite3.connect(self.__file)
            res = task(self.__conn, *args)
            self.__conn.commit()
            res = DatabaseResults(state=True, value=res, error=None, taskId=taskId)
        except Exception as e:
            self.__conn.rollback()
            res = DatabaseResults(state=False, value=None, error=e, taskId=taskId)

        self.resultReady.emit(res)