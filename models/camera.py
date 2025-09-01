import numpy as np
from OpenGL.GLUT import (GLUT_BITMAP_HELVETICA_18)
from PySide6.QtCore import QObject
from PySide6.QtGui import QVector3D


class Camera(QObject):
    def __init__(self, parent=None):
        super(Camera, self).__init__(parent)

        self.__focusPoint = QVector3D(0, 0, 0)
        self.__position = QVector3D(0, 0, -100)
        self.__up = QVector3D.crossProduct(QVector3D(-1, 0, 0), self.__position - self.__focusPoint).normalized()

    def focusPoint(self):
        return self.__focusPoint

    def location(self):
        return self.__position

    def up(self):
        return self.__up

    def setLocation(self, vec: QVector3D):
        self.__position = vec

    def setFocusPoint(self, vec: QVector3D):
        self.__focusPoint = vec

    def setUp(self, up: QVector3D):
        self.__up = up

    def loadCamera(self, file: str):
        arr = np.loadtxt(file, delimiter=",", dtype=float)
        self.__focusPoint = QVector3D(float(arr[0, 0]), float(arr[0, 1]), float(arr[0, 2]))
        self.__position = QVector3D(float(arr[1, 0]), float(arr[1, 1]), float(arr[1, 2]))
        self.__up = QVector3D(float(arr[2, 0]), float(arr[2, 1]), float(arr[2, 2]))

