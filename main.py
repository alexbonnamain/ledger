"""
LEDGER desktop application entry point.

"""

import sys
from pathlib import Path

from PySide6.QtWidgets import QApplication

# Make the src directory importable when running main.py directly.
PROJECT_ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from ledger.presentation.desktop.main_window import MainWindow


def main() -> int:
    """Initialize and run the LEDGER desktop application."""
    app = QApplication(sys.argv)

    window = MainWindow()
    window.show()

    return app.exec()


if __name__ == "__main__":
    sys.exit(main())