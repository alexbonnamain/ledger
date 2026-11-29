"""
LEDGER desktop application entry point.

"""

import sys

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QApplication,
    QLabel,
    QMainWindow,
    QVBoxLayout,
    QWidget,
)


def main() -> int:
    """Initialize and run the LEDGER desktop application."""
    app = QApplication(sys.argv)

    window = QMainWindow()
    window.setWindowTitle("LEDGER — Transaction Integrity Engine")
    window.resize(900, 600)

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

    window.setCentralWidget(central_widget)
    window.show()

    return app.exec()


if __name__ == "__main__":
    sys.exit(main())