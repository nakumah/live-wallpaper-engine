import numpy as np
from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GLUT import (glutBitmapCharacter, GLUT_BITMAP_HELVETICA_18, glutInit, glutInitDisplayMode, GLUT_DOUBLE,
                         GLUT_RGB)
from PySide6.QtCore import QTimer, Qt
from PySide6.QtGui import QColor, QVector3D, QMatrix4x4, QVector2D
from PySide6.QtOpenGLWidgets import QOpenGLWidget

from core.app_colors import appColors
from core.helpers import radial_decay_waves
from models.camera import Camera
from models.node import Node


class GLWidget(QOpenGLWidget):
    def __init__(self):
        super().__init__()

        self.__lineColor = QColor(appColors.light_rbg)
        self.__backgroundColor = QColor(appColors.dark_rbg)
        self.__textColor = QColor(appColors.danger_rbg)
        self.__landscapeSize = 50
        self.__landscape = self.__createLandscape(self.__landscapeSize)
        self.__baseLandscape = self.__landscape.copy()
        self.__landscapeUpdateIndex = 0

        self.__slotGridIndex = self.__deriveSubGridIndices(30, 30)
        self.__slots = np.zeros((self.__slotGridIndex.shape[0], self.__slotGridIndex.shape[1]))
        self.__currentSlot = (0, 0)
        self.__aliveNodes: dict[str, Node] = {}

        self.__landscapeTimer = QTimer()
        self.__landscapeTimer.setSingleShot(False)
        self.__landscapeTimer.setInterval(30)  # every 0.2 second
        self.__landscapeTimer.timeout.connect(self.__updateLandscape)
        self.__landscapeTimer.start()

        self.__frameTimer = QTimer()
        self.__frameTimer.setSingleShot(False)
        self.__frameTimer.setInterval(16)  # ~60 FPS
        self.__frameTimer.timeout.connect(self.__handleFrameTimer)
        self.__frameTimer.start()

        self.__camera = Camera(self)
        self.__camera.loadCamera("camera.csv")
        self.__mousePos: QVector2D = QVector2D(0, 0)

        self.__axes = [
            {
                "text": "x",
                "pos": [1, 0, 0],
                "color": QColor(appColors.danger_rbg)
            },
            {
                "text": "y",
                "pos": [0, 1, 0],
                "color": QColor(appColors.success_rbg)
            },
            {
                "text": "z",
                "pos": [0, 0, 1],
                "color": QColor(appColors.warning_rbg)
            },
        ]

        self.__waves = [
            # Longitudinal wave traveling along +Z, displacing along k (ripple)
            {'A': 0.3, 'k': [0, 0, 2 * np.pi / 8], 'omega': 5.0, 'phi': 0.0, 'dir': None},
            # Transverse wave traveling along +X, displacing along +Y (flag-like)
            {'A': 0.8, 'k': [2 * np.pi / 12, 0, 0], 'omega': 8.0, 'phi': 0.5, 'dir': [0, 1, 0]},
        ]
        t = np.linspace(0, 60, 60)
        self.__timesScale = t
        self.__noiseAmplitude = 0.2


    def viewMatrix(self):
        matrix = QMatrix4x4()
        matrix.lookAt(self.__camera.location(), self.__camera.focusPoint(), self.__camera.up())

    # region event handlers

    def __handleFrameTimer(self):
        aliveNodes = list(self.__aliveNodes.values())
        for node in aliveNodes:
            # let the nodes move with the landscape
            node.setCenter(self.__getVertexAtSlot(node.slot()))
            node.hurt()

        self.update()

    # endregion

    # region override

    def mousePressEvent(self, event):
        self.__mousePos = QVector2D(event.localPos())

    def mouseReleaseEvent(self, event, /):
        self.__mousePos = QVector2D(event.localPos())

    def mouseDoubleClickEvent(self, event, /):
        if event.buttons() == Qt.MouseButton.LeftButton:
            self.__resetCamera()
        else:
            self.__saveCamera()
        return super().mouseDoubleClickEvent(event)

    def mouseMoveEvent(self, event):
        # if not self.__mousePos:
        #     return

        pos = QVector2D(event.localPos())
        diff = pos - self.__mousePos
        focusVector = self.__camera.location() - self.__camera.focusPoint()
        up = self.__camera.up().normalized()
        right = QVector3D.crossProduct(self.__camera.up(), focusVector)

        if event.buttons() == Qt.MouseButton.LeftButton:
            matrix = QMatrix4x4()
            matrix.rotate(-diff.x(), up)
            matrix.rotate(-diff.y(), right)

            newFocusVector = matrix.map(focusVector)
            newCameraPos = newFocusVector + self.__camera.focusPoint()

            self.__camera.setLocation(newCameraPos)
            self.__camera.setUp(matrix.mapVector(up))

            dt = QVector3D.dotProduct(self.__camera.up(), newFocusVector)
            v = QVector3D(self.__camera.up())
            v.setX(v.x() * dt)
            v.setY(v.y() * dt)
            v.setZ(v.z() * dt)
            self.__camera.setUp(self.__camera.up() - (v * self.__camera.up()).normalized())

        if event.buttons() == Qt.MouseButton.RightButton:
            pdr = QVector3D(right)
            pdr.setX(-diff.x() / self.width() * right.x())
            pdr.setY(-diff.x() / self.width() * right.y())
            pdr.setZ(-diff.x() / self.width() * right.z())

            pdu = QVector3D(up)
            pdu.setX(-diff.y() / self.height() * up.x())
            pdu.setY(-diff.y() / self.height() * up.y())
            pdu.setZ(-diff.y() / self.height() * up.z())
            panDelta = pdr + pdu

            self.__camera.setLocation(self.__camera.location() + panDelta)
            self.__camera.setFocusPoint(self.__camera.focusPoint() + panDelta)

        self.__mousePos = QVector2D(event.localPos())

    def wheelEvent(self, event):
        delta = event.angleDelta().y()
        focusVector = self.__camera.location() - self.__camera.focusPoint()
        mul = -delta / 1000.0

        loc = QVector3D(self.__camera.location())
        loc.setX(mul * focusVector.x() + loc.x())
        loc.setY(mul * focusVector.y() + loc.y())
        loc.setZ(mul * focusVector.z() + loc.z())
        self.__camera.setLocation(loc)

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

    def paintGL(self):
        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
        glLoadIdentity()
        gluLookAt(
            self.__camera.location().x(), self.__camera.location().y(), self.__camera.location().z(),
            self.__camera.focusPoint().x(), self.__camera.focusPoint().y(), self.__camera.focusPoint().z(),
            self.__camera.up().x(), self.__camera.up().y(), self.__camera.up().z(),
        )

        # self.__drawAxes()
        # self.__drawText()
        self.__drawLandscape()
        self.__drawNodes()

    def resizeGL(self, w, h):
        glViewport(0, 0, w, h)
        glMatrixMode(GL_PROJECTION)
        glLoadIdentity()
        gluPerspective(60.0, w / h if h else 1, 0.1, 100.0)
        glMatrixMode(GL_MODELVIEW)

    # endregion

    # region workers

    def addNode(self, pid: str) -> str:
        return self.__createNode(pid)

    def __createNode(self, pid: str) -> str:

        if pid in self.__aliveNodes.keys():
            node = self.__aliveNodes[pid]
            node.heal()
            self.__currentSlot = node.slot()
            return pid

        node = Node(pid)

        slot = self.__getEmptySlot()
        pos = self.__getVertexAtSlot(slot)
        node.setCenter(pos)
        node.setSlot(slot)
        self.__currentSlot = slot

        node.dead.connect(self.__removeNode)

        self.__aliveNodes[pid] = node
        self.__flagSlot(slot)

        return pid

    def __removeNode(self, pid: str):
        node = self.__aliveNodes.pop(pid, None)
        if node:
            node.deleteLater()
            self.__unflagSlot(node.slot())


    def __flagSlot(self, slot: tuple[int, int]) -> bool:

        try:
            self.__slots[slot[0], slot[1]] = 1
            return True
        except IndexError:
            return False


    def __unflagSlot(self, slot: tuple[int, int]) -> bool:

        try:
            self.__slots[slot[0], slot[1]] = 0
            return True
        except IndexError:
            return False


    def __drawAxes(self):
        for axis in self.__axes:

            # draw line
            glPolygonMode(GL_FRONT_AND_BACK, GL_LINE)
            glLineWidth(1.5)
            glColor4f(axis["color"].redF(), axis["color"].greenF(), axis["color"].blueF(), 1.0)

            glBegin(GL_LINES)
            glVertex3f(0.0, 0.0, 0.0)
            glVertex3f(*axis["pos"])
            glEnd()

            glColor3f(axis["color"].redF(), axis["color"].greenF(), axis["color"].blueF())
            glRasterPos(*axis["pos"])
            for ch in axis["text"]:
                glutBitmapCharacter(GLUT_BITMAP_HELVETICA_18, ord(ch))

    def __drawNodes(self):
        nodes = list(self.__aliveNodes.values())
        for node in nodes:
            node.draw()

    def __drawText(self):
        rows, cols, _ = self.__landscape.shape

        gridRect = (10, 15, 6, 20)  # x, y, w, h
        sgX = np.arange(gridRect[0], gridRect[0] + gridRect[2] + 1)
        sgY = np.arange(gridRect[1], gridRect[1] + gridRect[3] + 1)

        for i in range(sgX.shape[0]):
            for j in range(sgY.shape[0]):
                v1 = self.__landscape[int(sgX[i]), int(sgY[j])]
                glColor3f(self.__textColor.redF(), self.__textColor.greenF(), self.__textColor.blueF())
                glRasterPos(v1[0], v1[1], v1[2])
                for ch in "A":
                    glutBitmapCharacter(GLUT_BITMAP_HELVETICA_18, ord(ch))

    def __drawLandscape(self):
        rows, cols, _ = self.__landscape.shape

        # --- PASS 1: transparent faces ---
        glPolygonMode(GL_FRONT_AND_BACK, GL_FILL)
        for i in range(rows - 1):
            glBegin(GL_TRIANGLE_STRIP)
            for j in range(cols):
                v1 = self.__landscape[i, j]
                v2 = self.__landscape[i + 1, j]

                glColor4f(self.__lineColor.redF(), self.__lineColor.greenF(), self.__lineColor.blueF(),
                          0.3)  # RGBA, alpha = 0.3
                glVertex3f(*v1)
                glVertex3f(*v2)
            glEnd()

        # --- PASS 2: solid mesh lines ---
        glPolygonMode(GL_FRONT_AND_BACK, GL_LINE)
        glLineWidth(1.5)
        glColor4f(self.__lineColor.redF(), self.__lineColor.greenF(), self.__lineColor.blueF(), 1.0)  # solid lines
        for i in range(rows - 1):
            glBegin(GL_TRIANGLE_STRIP)
            for j in range(cols):
                v1 = self.__landscape[i, j]
                v2 = self.__landscape[i + 1, j]
                glVertex3f(*v1)
                glVertex3f(*v2)
            glEnd()

        # Reset back to fill mode (for other objects like squares)
        glPolygonMode(GL_FRONT_AND_BACK, GL_FILL)

    @staticmethod
    def __createLandscape(size: int) -> np.ndarray:

        a = 1.0
        dc = 2e-5
        f = 1 * np.pi

        x = np.linspace(-size, size, size)
        z = np.linspace(-size, size, size)
        xx, zz = np.meshgrid(x, z)

        # ds = xx ** 2 + zz ** 2
        ds = x ** 2 + z ** 2
        # decay = a * np.exp(-dc * ds)
        # sigmoid = 1 / (1 + np.exp(-x))
        curve = 2 * np.log(np.linspace(1, size, size))
        # print(curve)
        # cosinef = np.cos(f * zz)
        y =  np.cos(f * z)
        yy = np.full(xx.shape, y).T * curve
        # yy =  cosinef

        stack = np.dstack([xx, yy, zz])

        return stack  # shape (N, N, 3)

    def __updateLandscape(self):
        size = self.__landscapeSize
        i = self.__landscapeUpdateIndex % size
        i = i if i > 0 else 0
        X, V = radial_decay_waves(
            X0=self.__baseLandscape.reshape((size * size, 3)),
            t=float(self.__timesScale[i]),
            waves=self.__waves,
            origin=self.__getVertexAtSlot(self.__currentSlot),
            decay=self.__noiseAmplitude,
            mode="exp"
        )
        self.__landscapeUpdateIndex += 1
        if self.__landscapeUpdateIndex >= size:
            self.__landscapeUpdateIndex = 0
            # self.__timesScale = np.flip(self.__timesScale)

        self.__landscape = X.reshape((size, size, 3))

    def __saveCamera(self):
        arr = np.array([(self.__camera.location().x(), self.__camera.location().y(), self.__camera.location().z()),
                        (self.__camera.focusPoint().x(), self.__camera.focusPoint().y(),
                         self.__camera.focusPoint().z()),
                        (self.__camera.up().x(), self.__camera.up().y(), self.__camera.up().z()), ])

        np.savetxt("temp_camera.csv", arr, delimiter=",")

    def __resetCamera(self):
        self.__camera.loadCamera("camera.csv")

    def __deriveSubGridIndices(self, row: int, col: int) -> np.ndarray:
        size = self.__landscapeSize

        start = int(.5 * (size - row))
        _x = np.arange(start, start + row)

        start = int(.5 * (size - col))
        _y = np.arange(start, start + col)
        return np.dstack(np.meshgrid(_x, _y))

    def __getEmptySlot(self) -> tuple[int, int] | None:
        emptySlots = np.where(self.__slots == 0)
        rows, cols = emptySlots[0], emptySlots[1]
        if len(rows) == 0 or len(cols) == 0:
            return None

        rI = np.random.choice(len(rows))
        rJ = np.random.choice(len(cols))
        i, j = int(rows[rI]), int(cols[rJ])

        return i, j

    def __getVertexAtSlot(self, slot: tuple[int, int]) -> np.ndarray:
        try:
            idx = self.__slotGridIndex[slot[0], slot[1]]
            vert = self.__landscape[idx[0], idx[1]]
        except IndexError:
            # if error, return midpoint
            i = j = int(self.__landscapeSize / 2)
            vert = self.__landscape[i, j]
        except Exception:
            vert = self.__landscape[0,0]

        return vert
    # endregion

    # region setters

    def setNoiseAmplitude(self, amp: float):
        self.__noiseAmplitude = amp * 1e5

    # endregion
