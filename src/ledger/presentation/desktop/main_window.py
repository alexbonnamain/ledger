"""

Main window for the LEDGER desktop application.

"""

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QLabel,
    QMainWindow,
    QVBoxLayout,
    QWidget,
)


class MainWindow(QMainWindow):
    """Represent the main window of the LEDGER application."""

    def __init__(self) -> None:
        super().__init__()

        self.setWindowTitle("LEDGER — Transaction Integrity Engine")
        self.resize(900, 600)

        central_widget = QWidget()
        layout = QVBoxLayout(central_widget)

        title = QLabel("LEDGER")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)

        subtitle = QLabel("Transaction Integrity Engine")
        subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)

        status = QLabel("Desktop environment successfully initialized.")
        status.setAlignment(Qt.AlignmentFlag.AlignCenter)

        layout.addStretch()
        layout.addWidget(title)
        layout.addWidget(subtitle)
        layout.addWidget(status)
        layout.addStretch()

        self.setCentralWidget(central_widget)
