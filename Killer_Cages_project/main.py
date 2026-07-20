import sys

from PySide6.QtWidgets import QApplication, QMainWindow, QWidget, QHBoxLayout

from control_panel import ControlPanel
from workspace import Workspace


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Killer Sudoku Cage Helper")
        self.resize(1400, 900)

        central = QWidget()
        self.setCentralWidget(central)

        layout = QHBoxLayout(central)

        self.controls = ControlPanel()
        self.workspace = Workspace()

        layout.addWidget(self.controls)
        layout.addWidget(self.workspace, 1)

        self.controls.addButton.clicked.connect(self.add_cage)
    
    def add_cage(self):

        size = int(self.controls.sizeBox.currentText())
        total = int(self.controls.sumBox.currentText())

        self.workspace.add_cage(size, total)


app = QApplication(sys.argv)

window = MainWindow()
window.show()

sys.exit(app.exec())