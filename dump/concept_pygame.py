import sys
from PySide6.QtWidgets import QApplication, QMainWindow
from PySide6.QtOpenGLWidgets import QOpenGLWidget
from PySide6.QtCore import Qt, QTimer
from OpenGL.GL import *
from OpenGL.GLU import *


class GLWidget(QOpenGLWidget):
    def __init__(self):
        super().__init__()

        self.squares = {Qt.Key_A: [0, 0], Qt.Key_S: [5, -5], Qt.Key_D: [-5, -5]}
        self.timer = QTimer()
        self.timer.timeout.connect(self.update)
        self.timer.start(16)  # ~60 FPS

    def initializeGL(self):
        glClearColor(0.1, 0.1, 0.15, 1.0)
        glEnable(GL_DEPTH_TEST)

    def resizeGL(self, w, h):
        glViewport(0, 0, w, h)
        glMatrixMode(GL_PROJECTION)
        glLoadIdentity()
        gluPerspective(45.0, w / h if h else 1, 0.1, 100.0)
        glMatrixMode(GL_MODELVIEW)

    def paintGL(self):
        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
        glLoadIdentity()
        glTranslatef(0.0, -2.0, -20.0)

        self.draw_landscape()
        for (x, z) in self.squares.values():
            self.draw_square(x, z)

    def draw_landscape(self):
        glColor3f(0.2, 0.7, 0.2)
        glBegin(GL_LINES)
        for i in range(-50, 51):
            glVertex3f(i, 0, -50)
            glVertex3f(i, 0, 50)
            glVertex3f(-50, 0, i)
            glVertex3f(50, 0, i)
        glEnd()

    def draw_square(self, x, z, size=1):
        glColor3f(0.8, 0.2, 0.2)
        y = 0.5
        glBegin(GL_QUADS)
        glVertex3f(x-size, y, z-size)
        glVertex3f(x+size, y, z-size)
        glVertex3f(x+size, y, z+size)
        glVertex3f(x-size, y, z+size)
        glEnd()

    def keyPressEvent(self, event):
        if event.key() in self.squares:
            x, z = self.squares[event.key()]
            self.squares[event.key()] = [x, z - 1]  # move back a bit


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("PySide6 3D Landscape")
        self.setCentralWidget(GLWidget())
        self.resize(800, 600)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
