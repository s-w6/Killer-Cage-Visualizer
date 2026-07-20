from PySide6.QtWidgets import (
    QGraphicsView,
    QGraphicsScene,
)
from PySide6.QtGui import QPainter
from PySide6.QtCore import Qt

from models import CageModel
from cage_widget import CageGraphicsObject


class Workspace(QGraphicsView):
    def __init__(self):
        super().__init__()

        self.scene = QGraphicsScene()

        self.setScene(self.scene)

        self.scene.setSceneRect(-5000, -5000, 10000, 10000)

        self.setRenderHint(QPainter.Antialiasing)

        self.setDragMode(QGraphicsView.NoDrag)

        self.setHorizontalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        self.setVerticalScrollBarPolicy(Qt.ScrollBarAsNeeded)

        self.setBackgroundBrush(Qt.lightGray)

        self.next_position = 0

    def add_cage(self, size, total):

        model = CageModel(size, total)

        cage = CageGraphicsObject(model)

        cage.setPos(self.next_position, self.next_position)

        self.next_position += 30

        self.scene.addItem(cage)