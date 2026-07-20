from PySide6.QtCore import QRectF, Qt, Signal
from PySide6.QtGui import (
    QColor,
    QFont,
    QFontMetrics,
    QPainter,
    QPen,
    QBrush,
)
from PySide6.QtWidgets import (
    QGraphicsObject,
)

from models import CageModel


class CageGraphicsObject(QGraphicsObject):

    changed = Signal()

    PADDING = 10
    HEADER_HEIGHT = 32
    ROW_HEIGHT = 22
    CORNER_RADIUS = 8

    def __init__(self, model: CageModel):
        super().__init__()

        self.model = model

        self.setAcceptHoverEvents(True)

        self.setFlag(QGraphicsObject.ItemIsSelectable)

        self.hovered_row = -1

        self.dragging = False

        self.row_rects = []

        self.calculate_geometry()

    def calculate_geometry(self):

        font = QFont()
        font.setPointSize(10)

        metrics = QFontMetrics(font)

        longest = max(
            metrics.horizontalAdvance("".join(map(str, c.digits)))
            for c in self.model.combinations
        )

        self.width = max(
            140,
            longest + self.PADDING * 2 + 20,
        )

        self.height = (
            self.HEADER_HEIGHT
            + len(self.model.combinations) * self.ROW_HEIGHT
            + self.PADDING
            + 18 #Footer padding
        )

        self.row_rects.clear()

        y = self.HEADER_HEIGHT

        for _ in self.model.combinations:

            self.row_rects.append(
                QRectF(
                    0,
                    y,
                    self.width,
                    self.ROW_HEIGHT,
                )
            )

            y += self.ROW_HEIGHT

    def boundingRect(self):

        return QRectF(
            0,
            0,
            self.width,
            self.height,
        )
    
    def paint(self, painter, option, widget):

        painter.setRenderHint(QPainter.Antialiasing)

        rect = self.boundingRect()

        painter.setBrush(QBrush(QColor(255,255,245)))
        painter.setPen(QPen(Qt.black,2))

        painter.drawRoundedRect(
            rect,
            self.CORNER_RADIUS,
            self.CORNER_RADIUS
        )

        painter.drawLine(
            0,
            self.HEADER_HEIGHT,
            self.width,
            self.HEADER_HEIGHT,
        )

        header_font = QFont()
        header_font.setBold(True)
        header_font.setPointSize(12)

        painter.setFont(header_font)

        painter.drawText(
            8,
            21,
            str(self.model.total)
        )

        body_font = QFont()
        body_font.setPointSize(10)

        painter.setFont(body_font)

        y = self.HEADER_HEIGHT

        for i, combo in enumerate(self.model.combinations):

            if i == self.hovered_row:

                painter.fillRect(
                    self.row_rects[i],
                    QColor(220,235,255),
                )

            if combo.enabled:
                painter.setPen(Qt.black)
            else:
                painter.setPen(QColor(150,150,150))

            painter.drawText(
                10,
                y + 16,
                "".join(map(str, combo.digits))
            )

            y += self.ROW_HEIGHT

        painter.setPen(QColor(120,120,120))

        footer = f"{self.model.remaining}/{len(self.model.combinations)} remaining"

        painter.drawText(
            8,
            self.height - 6,
            footer,
        )

    def hoverMoveEvent(self, event):

        self.hovered_row = -1

        for i, rect in enumerate(self.row_rects):

            if rect.contains(event.pos()):

                self.hovered_row = i
                break

        self.update()

        super().hoverMoveEvent(event)


    def hoverLeaveEvent(self, event):

        self.hovered_row = -1
        self.update()

        super().hoverLeaveEvent(event)

    def mousePressEvent(self, event):

        # Header drag

        if event.pos().y() <= self.HEADER_HEIGHT:

            self.dragging = True
            self.drag_offset = event.pos()

            self.setZValue(self.zValue() + 1)

            super().mousePressEvent(event)
            return

        # Row click

        for i, rect in enumerate(self.row_rects):

            if rect.contains(event.pos()):

                self.model.toggle(i)

                self.calculate_geometry()

                self.prepareGeometryChange()

                self.update()

                return

        super().mousePressEvent(event)


    def mouseMoveEvent(self, event):

        if self.dragging:

            self.setPos(
                event.scenePos() - self.drag_offset
            )

        else:

            super().mouseMoveEvent(event)


    def mouseReleaseEvent(self, event):

        self.dragging = False

        super().mouseReleaseEvent(event)

    #Testing Purposses Only
    def mouseDoubleClickEvent(self, event):

        for i, rect in enumerate(self.row_rects):

            if rect.contains(event.pos()):

                print(
                    self.model.combinations[i]
                )

                break

        super().mouseDoubleClickEvent(event)