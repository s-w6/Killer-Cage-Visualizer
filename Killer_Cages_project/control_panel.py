from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QPushButton,
    QComboBox,
    QVBoxLayout,
)

from combination_generator import legal_sums


class ControlPanel(QWidget):
    def __init__(self):
        super().__init__()

        self.setFixedWidth(250)

        layout = QVBoxLayout(self)

        layout.addWidget(QLabel("Cage Size"))

        self.sizeBox = QComboBox()

        for i in range(1, 10):
            self.sizeBox.addItem(str(i))

        layout.addWidget(self.sizeBox)

        layout.addWidget(QLabel("Sum"))

        self.sumBox = QComboBox()

        layout.addWidget(self.sumBox)

        self.addButton = QPushButton("Add Cage")

        layout.addWidget(self.addButton)

        layout.addStretch()

        self.update_sums()

        self.sizeBox.currentIndexChanged.connect(self.update_sums)

    def update_sums(self):

        size = int(self.sizeBox.currentText())

        self.sumBox.clear()

        for total in legal_sums(size):
            self.sumBox.addItem(str(total))