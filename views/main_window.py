from PySide6.QtWidgets import QMainWindow
from PySide6.QtCore import Qt
from views.gl_widget import GLWidget


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.glWidget = GLWidget()

        self.setCentralWidget(self.glWidget)

        self.setWindowTitle("Active Wallpaper")
        self.resize(800, 600)


        self.setWindowFlag(Qt.FramelessWindowHint | Qt.Window)
        self.setWindowState(Qt.WindowState.WindowMaximized)


    def keyPressEvent(self, event, /):
        self.glWidget.addNode(str(event.key()))

    def keyReleaseEvent(self, event, /):
        return super().keyReleaseEvent(event)