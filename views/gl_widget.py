import numpy as np
import time
from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GLUT import (glutBitmapCharacter, GLUT_BITMAP_HELVETICA_18, glutInit, glutInitDisplayMode, GLUT_DOUBLE,
                         GLUT_RGB)
from PySide6.QtCore import QTimer, Qt
from PySide6.QtGui import QColor, QVector3D, QMatrix4x4, QVector2D
from PySide6.QtOpenGLWidgets import QOpenGLWidget

from core.app_colors import appColors
from models.axes import Axes
from models.camera import Camera
from models.landscape import Landscape
from models.node import Node


class GLWidget(QOpenGLWidget):
    def __init__(self):
        super().__init__()

        self.__backgroundColor = QColor(appColors.dark_rbg)
        self.__textColor = QColor(appColors.danger_rbg)

        self.__landscape = Landscape()
        self.__axes = Axes()

        self.__aliveNodes: dict[str, Node] = {}

        # self.__landscapeTimer = QTimer()
        # self.__landscapeTimer.setSingleShot(False)
        # self.__landscapeTimer.setInterval(30)  # every 0.2 second
        # self.__landscapeTimer.timeout.connect(self.__updateLandscape)
        # self.__landscapeTimer.start()

        self.__frameTimer = QTimer()
        self.__frameTimer.setSingleShot(False)
        self.__frameTimer.setInterval(16)  # ~60 FPS
        self.__frameTimer.timeout.connect(self.__handleFrameTimer)
        self.__frameTimer.start()

        self.__camera = Camera(self)
        self.__camera.loadCamera("camera.csv")
        self.__mousePos: QVector2D = QVector2D(0, 0)
        self.__t0 = time.time()

    # region event handlers

    def __handleFrameTimer(self):
        self.__landscape.setTimeStep(time.time() - self.__t0)

        aliveNodes = list(self.__aliveNodes.values())
        for node in aliveNodes:
            # let the nodes move with the landscape
            node.setCenter(self.__landscape.getVertexAtSlot(node.slot()))
            node.hurt()

        self.update()

    # endregion

    # region camera interactions

    # def mousePressEvent(self, event):
    #     self.__mousePos = QVector2D(event.localPos())
    #
    # def mouseReleaseEvent(self, event, /):
    #     self.__mousePos = QVector2D(event.localPos())
    #
    # def mouseDoubleClickEvent(self, event, /):
    #     if event.buttons() == Qt.MouseButton.LeftButton:
    #         self.__resetCamera()
    #     else:
    #         self.__saveCamera()
    #     return super().mouseDoubleClickEvent(event)
    #
    # def mouseMoveEvent(self, event):
    #     # if not self.__mousePos:
    #     #     return
    #
    #     pos = QVector2D(event.localPos())
    #     diff = pos - self.__mousePos
    #     focusVector = self.__camera.location() - self.__camera.focusPoint()
    #     up = self.__camera.up().normalized()
    #     right = QVector3D.crossProduct(self.__camera.up(), focusVector)
    #
    #     if event.buttons() == Qt.MouseButton.LeftButton:
    #         matrix = QMatrix4x4()
    #         matrix.rotate(-diff.x(), up)
    #         matrix.rotate(-diff.y(), right)
    #
    #         newFocusVector = matrix.map(focusVector)
    #         newCameraPos = newFocusVector + self.__camera.focusPoint()
    #
    #         self.__camera.setLocation(newCameraPos)
    #         self.__camera.setUp(matrix.mapVector(up))
    #
    #         dt = QVector3D.dotProduct(self.__camera.up(), newFocusVector)
    #         v = QVector3D(self.__camera.up())
    #         v.setX(v.x() * dt)
    #         v.setY(v.y() * dt)
    #         v.setZ(v.z() * dt)
    #         self.__camera.setUp(self.__camera.up() - (v * self.__camera.up()).normalized())
    #
    #     if event.buttons() == Qt.MouseButton.RightButton:
    #         pdr = QVector3D(right)
    #         pdr.setX(-diff.x() / self.width() * right.x())
    #         pdr.setY(-diff.x() / self.width() * right.y())
    #         pdr.setZ(-diff.x() / self.width() * right.z())
    #
    #         pdu = QVector3D(up)
    #         pdu.setX(-diff.y() / self.height() * up.x())
    #         pdu.setY(-diff.y() / self.height() * up.y())
    #         pdu.setZ(-diff.y() / self.height() * up.z())
    #         panDelta = pdr + pdu
    #
    #         self.__camera.setLocation(self.__camera.location() + panDelta)
    #         self.__camera.setFocusPoint(self.__camera.focusPoint() + panDelta)
    #
    #     self.__mousePos = QVector2D(event.localPos())
    #
    # def wheelEvent(self, event):
    #     delta = event.angleDelta().y()
    #     focusVector = self.__camera.location() - self.__camera.focusPoint()
    #     mul = -delta / 1000.0
    #
    #     loc = QVector3D(self.__camera.location())
    #     loc.setX(mul * focusVector.x() + loc.x())
    #     loc.setY(mul * focusVector.y() + loc.y())
    #     loc.setZ(mul * focusVector.z() + loc.z())
    #     self.__camera.setLocation(loc)
    #
    # endregion

    # region openGL
    def initializeGL(self):
        glClearColor(self.__backgroundColor.redF(), self.__backgroundColor.greenF(), self.__backgroundColor.blueF(),
                     1.0)
        glEnable(GL_DEPTH_TEST)

        # Enable blending for transparency
        glEnable(GL_BLEND)
        glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)

        # prime text rendering
        glutInit()
        glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB)

        # prime the axis
        self.__axes.initializeGL()
        self.__landscape.initializeGL()

    def paintGL(self):
        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
        glLoadIdentity()
        gluLookAt(
            self.__camera.location().x(), self.__camera.location().y(), self.__camera.location().z(),
            self.__camera.focusPoint().x(), self.__camera.focusPoint().y(), self.__camera.focusPoint().z(),
            self.__camera.up().x(), self.__camera.up().y(), self.__camera.up().z(),
        )

        # self.__axes.draw(self.__camera)
        self.__landscape.draw(self.__camera)
        self.__drawNodes()

    def resizeGL(self, w, h):
        self.__camera.setAspectRatio(w / h if h else 1.0)
        glViewport(0, 0, w, h)

    # endregion

    # region workers

    def addNode(self, pid: str) -> str:
        return self.__createNode(pid)

    def __createNode(self, pid: str) -> str:

        if pid in self.__aliveNodes.keys():
            node = self.__aliveNodes[pid]
            node.heal()
            self.__landscape.setCurrentSlot(node.slot())
            return pid

        node = Node(pid)

        slot = self.__landscape.getEmptySlot()
        pos = self.__landscape.getVertexAtSlot(slot)
        node.setCenter(pos)
        node.setSlot(slot)
        self.__landscape.setCurrentSlot(slot)

        node.dead.connect(self.__removeNode)

        self.__aliveNodes[pid] = node
        self.__landscape.flagSlot(slot)

        return pid

    def __removeNode(self, pid: str):
        node = self.__aliveNodes.pop(pid, None)
        if node:
            node.deleteLater()
            self.__landscape.unflagSlot(node.slot())

    def __drawNodes(self):
        nodes = list(self.__aliveNodes.values())
        for node in nodes:
            node.draw(self.__landscape.shader)

    def __drawText(self):
        rows, cols, _ = self.__landscape.vertices()

        gridRect = (10, 15, 6, 20)  # x, y, w, h
        sgX = np.arange(gridRect[0], gridRect[0] + gridRect[2] + 1)
        sgY = np.arange(gridRect[1], gridRect[1] + gridRect[3] + 1)

        for i in range(sgX.shape[0]):
            for j in range(sgY.shape[0]):
                v1 = self.__landscape.vertices()[int(sgX[i]), int(sgY[j])]
                glColor3f(self.__textColor.redF(), self.__textColor.greenF(), self.__textColor.blueF())
                glRasterPos(v1[0], v1[1], v1[2])
                for ch in "A":
                    glutBitmapCharacter(GLUT_BITMAP_HELVETICA_18, ord(ch))

    def __saveCamera(self):
        arr = np.array([(self.__camera.location().x(), self.__camera.location().y(), self.__camera.location().z()),
                        (self.__camera.focusPoint().x(), self.__camera.focusPoint().y(),
                         self.__camera.focusPoint().z()),
                        (self.__camera.up().x(), self.__camera.up().y(), self.__camera.up().z()), ])

        np.savetxt("temp_camera.csv", arr, delimiter=",")

    def __resetCamera(self):
        self.__camera.loadCamera("camera.csv")
    # endregion

    # region setters

    def applyNoise(self, amp: float):
        self.__landscape.setNoiseAmplitude(amp)

    # endregion
