import numpy as np
import sounddevice as sd
from PySide6.QtCore import QTimer, QObject, Signal


class SoundListener(QObject):

    ampReady = Signal(float)

    def __init__(self, parent=None):
        super().__init__(parent=parent)
        self.__amp = 1.0
        self.__timer = QTimer()
        self.__timer.setSingleShot(False)
        self.__timer.setInterval(100)
        self.__timer.timeout.connect(self.__handleTimerTimeout)

        self.__ipStream = sd.InputStream(callback=self.audioCallback, channels=2, samplerate=44100)

    def start(self):
        self.__ipStream.start()
        self.__timer.start()

    def stop(self):
        self.__ipStream.stop()
        self.__timer.start()

    def __handleTimerTimeout(self):
        self.ampReady.emit(self.__amp)

    def audioCallback(self, indata, frames, time, status):
        """Called in audio thread. Compute average amplitude."""
        if status == sd.CallbackFlags.input_overflow:
            self.__amp = 0.0
            return
        self.__amp = np.linalg.norm(indata) / frames

