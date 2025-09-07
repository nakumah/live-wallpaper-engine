import numpy as np
from OpenGL.GL import *
from OpenGL.GLUT import (GLUT_BITMAP_HELVETICA_18)
from PySide6.QtCore import QObject, Signal
from PySide6.QtGui import QColor

from core.app_colors import appColors
from core.helpers import radial_decay_waves


class Landscape(QObject):

    ready = Signal()

    def __init__(self, parent=None):
        super(Landscape, self).__init__(parent)

        self.__noiseAmplitude: float = 1.0
        self.__faceColor = QColor(appColors.light_tint_rbg)
        self.__lineColor = QColor(appColors.light_shade_rbg)
        self.__landscapeSize = 50
        self.__vertices = self.__createLandscape(self.__landscapeSize)
        self.__baseLandscape = self.__vertices.copy()
        self.__landscapeUpdateIndex = 0

        self.__slotGridIndex = self.__deriveSubGridIndices(30, 30)
        self.__slots = np.zeros((self.__slotGridIndex.shape[0], self.__slotGridIndex.shape[1]))
        self.__currentSlot = (0, 0)

        self.__waves = [
            # Longitudinal wave traveling along +Z, displacing along k (ripple)
            {'A': 0.3, 'k': [0, 0, 2 * np.pi / 8], 'omega': 5.0, 'phi': 0.0, 'dir': None},
            # Transverse wave traveling along +X, displacing along +Y (flag-like)
            {'A': 0.8, 'k': [2 * np.pi / 12, 0, 0], 'omega': 8.0, 'phi': 0.5, 'dir': [0, 1, 0]},
        ]

        self.__timeStep = 1.0

    # region OpenGL

    def initializeGL(self):
        pass

    def draw(self):
        rows, cols, _ = self.__vertices.shape

        # --- PASS 1: transparent faces ---
        glPolygonMode(GL_FRONT_AND_BACK, GL_FILL)
        for i in range(rows - 1):
            glBegin(GL_TRIANGLE_STRIP)
            for j in range(cols):
                v1 = self.__vertices[i, j]
                v2 = self.__vertices[i + 1, j]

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
                v1 = self.__vertices[i, j]
                v2 = self.__vertices[i + 1, j]
                glVertex3f(*v1)
                glVertex3f(*v2)
            glEnd()

        # Reset back to fill mode (for other objects like squares)
        glPolygonMode(GL_FRONT_AND_BACK, GL_FILL)

    # endregion

    # region workers

    def __updateLandscape(self):
        size = self.__landscapeSize
        i = self.__landscapeUpdateIndex % size
        i = i if i > 0 else 0
        X, V = radial_decay_waves(
            X0=self.__baseLandscape.reshape((size * size, 3)),
            t=float(self.__timeStep),
            waves=self.__waves,
            origin=self.getVertexAtSlot(self.__currentSlot),
            decay=self.__noiseAmplitude,
            mode="exp"
        )
        self.__landscapeUpdateIndex += 1
        if self.__landscapeUpdateIndex >= size:
            self.__landscapeUpdateIndex = 0
            # self.__timesScale = np.flip(self.__timesScale)

        self.__vertices = X.reshape((size, size, 3))

    def __deriveSubGridIndices(self, row: int, col: int) -> np.ndarray:
        size = self.__landscapeSize

        start = int(.5 * (size - row))
        _x = np.arange(start, start + row)

        start = int(.5 * (size - col))
        _y = np.arange(start, start + col)
        return np.dstack(np.meshgrid(_x, _y))

    @staticmethod
    def __createLandscape(size: int) -> np.ndarray:
        f = 1 * np.pi
        x = np.linspace(-size, size, size)
        z = np.linspace(-size, size, size)
        xx, zz = np.meshgrid(x, z)
        curve = 2 * np.log(np.linspace(1, size, size))
        y =  np.cos(f * z)
        yy = np.full(xx.shape, y).T * curve

        stack = np.dstack([xx, yy, zz])

        return stack  # shape (N, N, 3)

    def flagSlot(self, slot: tuple[int, int]) -> bool:
        try:
            self.__slots[slot[0], slot[1]] = 1
            return True
        except IndexError:
            return False

    def unflagSlot(self, slot: tuple[int, int]) -> bool:
        try:
            self.__slots[slot[0], slot[1]] = 0
            return True
        except IndexError:
            return False
    # endregion

    # region getters

    def getEmptySlot(self) -> tuple[int, int] | None:
        emptySlots = np.where(self.__slots == 0)
        rows, cols = emptySlots[0], emptySlots[1]
        if len(rows) == 0 or len(cols) == 0:
            return None

        rI = np.random.choice(len(rows))
        rJ = np.random.choice(len(cols))
        i, j = int(rows[rI]), int(cols[rJ])

        return i, j

    def getVertexAtSlot(self, slot: tuple[int, int]) -> np.ndarray:
        try:
            idx = self.__slotGridIndex[slot[0], slot[1]]
            vert = self.__vertices[idx[0], idx[1]]
        except IndexError:
            # if error, return midpoint
            i = j = int(self.__landscapeSize / 2)
            vert = self.__vertices[i, j]
        except Exception:
            vert = self.__vertices[0, 0]

        return vert

    def vertices(self) -> np.ndarray:
        return self.__vertices

    def glVertices(self) -> np.ndarray:
        return self.__vertices.astype(np.float32).reshape(-1, 3)

    # endregion

    # region setters

    def setTimeStep(self, timeStep: float) -> None:
        self.__timeStep = timeStep

    def setNoiseAmplitude(self, amp: float) -> None:
        self.__noiseAmplitude = amp
    # endregion