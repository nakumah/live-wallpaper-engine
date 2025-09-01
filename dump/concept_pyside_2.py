import sys
import numpy as np
import sounddevice as sd
from PySide6.QtWidgets import QApplication, QMainWindow
from PySide6.QtOpenGLWidgets import QOpenGLWidget
from PySide6.QtCore import Qt, QTimer, QObject, Signal, QThread
from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GLUT import *

class SoundListener(QObject):

    ready = Signal(float)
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
        self.ready.emit(self.__amp)

    def audioCallback(self, indata, frames, time, status):
        """Called in audio thread. Compute average amplitude."""
        if status == sd.CallbackFlags.input_overflow:
            self.__amp = 0.0
            return
        self.__amp = np.linalg.norm(indata) / frames


class GLWidget(QOpenGLWidget):
    def __init__(self):
        super().__init__()
        self.timer = QTimer()
        self.timer.timeout.connect(self.update)
        self.timer.start(16)  # ~60 FPS

        # --- Generate base landscape grid ---
        self.size = 20
        x = np.linspace(-10, 10, self.size)
        z = np.linspace(-10, 10, self.size)
        self.X, self.Z = np.meshgrid(x, z)
        self.Y = np.zeros_like(self.X)  # start flat
        self.landscape = np.dstack((self.X, self.Y, self.Z))

        # Characters
        self.squares = {Qt.Key_A: [0, 0], Qt.Key_S: [3, -3], Qt.Key_D: [-3, -3]}

        # --- Audio stream ---
        self.audio_amplitude = 0.0
        self.listener = SoundListener(self)

        self.worker = QThread()
        self.listener.moveToThread(self.worker)
        self.listener.ready.connect(self.setAudioAmp)
        self.worker.start()
        self.listener.start()

    def setAudioAmp(self, amp: float) -> None:
        self.audio_amplitude = amp * self.size

    def initializeGL(self):
        glClearColor(0.1, 0.1, 0.15, 1.0)
        glEnable(GL_DEPTH_TEST)
        glEnable(GL_BLEND)
        glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)
        glutInit()
        glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB)

    def resizeGL(self, w, h):
        glViewport(0, 0, w, h)
        glMatrixMode(GL_PROJECTION)
        glLoadIdentity()
        gluPerspective(45.0, w / h if h else 1, 0.1, 100.0)
        glMatrixMode(GL_MODELVIEW)

    def paintGL(self):
        # --- Update landscape with audio ---
        self.Y = np.sin(self.X * 2 + self.audio_amplitude * 10) * \
                 np.cos(self.Z * 2 + self.audio_amplitude * 10) * \
                 (self.audio_amplitude * 5)
        self.landscape = np.dstack((self.X, self.Y, self.Z))

        # --- Render ---
        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
        glLoadIdentity()
        glTranslatef(0.0, -2.0, -25.0)
        glRotatef(30, 1, 0, 0)

        self.draw_landscape()
        for key, (x, z) in self.squares.items():
            self.draw_square(x, z)
            self.draw_text(f"{chr(key)}", x, 2.0, z)

    def draw_landscape(self):
        rows, cols, _ = self.landscape.shape

        # Transparent faces
        glPolygonMode(GL_FRONT_AND_BACK, GL_FILL)
        for i in range(rows - 1):
            glBegin(GL_TRIANGLE_STRIP)
            for j in range(cols):
                v1 = self.landscape[i, j]
                v2 = self.landscape[i + 1, j]
                glColor4f(0.2, 0.7, 0.2, 0.3)
                glVertex3f(*v1)
                glVertex3f(*v2)
            glEnd()

        # Mesh lines
        glPolygonMode(GL_FRONT_AND_BACK, GL_LINE)
        glLineWidth(1.5)
        glColor4f(0.0, 0.0, 0.0, 1.0)
        for i in range(rows - 1):
            glBegin(GL_TRIANGLE_STRIP)
            for j in range(cols):
                v1 = self.landscape[i, j]
                v2 = self.landscape[i + 1, j]
                glVertex3f(*v1)
                glVertex3f(*v2)
            glEnd()

        glPolygonMode(GL_FRONT_AND_BACK, GL_FILL)

    def draw_square(self, x, z, size=0.5):
        glColor3f(0.8, 0.2, 0.2)
        y = 1.0
        glBegin(GL_QUADS)
        glVertex3f(x-size, y, z-size)
        glVertex3f(x+size, y, z-size)
        glVertex3f(x+size, y, z+size)
        glVertex3f(x-size, y, z+size)
        glEnd()

    def draw_text(self, text, x, y, z):
        glColor3f(1.0, 1.0, 1.0)
        glRasterPos3f(x, y, z)
        for ch in text:
            glutBitmapCharacter(GLUT_BITMAP_HELVETICA_18, ord(ch))

    def keyPressEvent(self, event):
        if event.key() in self.squares:
            x, z = self.squares[event.key()]
            self.squares[event.key()] = [x, z - 1]


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Audio-Reactive Landscape")
        self.setCentralWidget(GLWidget())
        self.resize(800, 600)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
