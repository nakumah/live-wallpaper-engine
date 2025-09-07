from OpenGL.GL import *
from OpenGL.GLUT import (glutBitmapCharacter, GLUT_BITMAP_HELVETICA_18)
from PySide6.QtCore import QObject
from PySide6.QtGui import QColor

from core.app_colors import appColors


class Axes(QObject):
    def __init__(self, scale: int = 3.0):
        super().__init__()

        self.__opts: dict[str, ...] = {
            "x":{
                "text": "x",
                "pos": [scale, 0, 0],
                "color": QColor(appColors.danger_rbg)
            },
            "y":{
                "text": "y",
                "pos": [0, scale, 0],
                "color": QColor(appColors.success_rbg)
            },
            "z":{
                "text": "z",
                "pos": [0, 0, scale],
                "color": QColor(appColors.warning_rbg)
            },
        }

    def initializeGL(self):
        pass

    def draw(self):
        for k, axis in self.__opts.items():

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

    def setScale(self, s: float) -> None:
        self.__opts["x"]["pos"] = [s, 0, 0]
        self.__opts["y"]["pos"] = [0, s, 0]
        self.__opts["z"]["pos"] = [0, 0, s]