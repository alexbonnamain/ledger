"""Main window for the LEDGER desktop application."""

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QFrame,
    QHBoxLayout,
    QLabel,
    QMainWindow,
    QPushButton,
    QTableWidget,
    QVBoxLayout,
    QWidget,
)


class MainWindow(QMainWindow):
    """Represent the main window of the LEDGER application."""

    def __init__(self) -> None:
        super().__init__()

        self.setWindowTitle("LEDGER — Transaction Integrity Engine")
        self.resize(1100, 720)
        self.setMinimumSize(900, 600)

        self.setStyleSheet("""
    QMainWindow, QWidget {
        background-color: #10151e;
        color: #e5eaf2;
        font-family: 'Segoe UI';
        font-size: 13px;
    }

    QLabel {
        background-color: transparent;
    }

    QFrame#sidebar {
        background-color: #171f2c;
        border-right: 1px solid #293445;
    }
    
            QLabel#brand {
                font-size: 25px;
                font-weight: bold;
                color: #60a5fa;
            }

            QLabel#heading {
                font-size: 26px;
                font-weight: bold;
            }

            QLabel#muted {
                color: #94a3b8;
            }

            QPushButton {
                background-color: transparent;
                border: none;
                border-radius: 8px;
                padding: 12px;
                text-align: left;
                color: #cbd5e1;
            }

            QPushButton:hover {
                background-color: #253247;
            }

            QPushButton:checked {
                background-color: #1d3a5c;
                color: #93c5fd;
                font-weight: bold;
            }

            QPushButton:disabled {
                color: #64748b;
            }

            QFrame#card {
                background-color: #1b2533;
                border: 1px solid #2b394b;
                border-radius: 12px;
            }

            QLabel#cardValue {
                font-size: 23px;
                font-weight: bold;
                color: #f8fafc;
            }

            QTableWidget {
                background-color: #1b2533;
                alternate-background-color: #202d3e;
                border: 1px solid #2b394b;
                border-radius: 8px;
                gridline-color: #2b394b;
            }

            QHeaderView::section {
                background-color: #253247;
                color: #e5eaf2;
                border: none;
                padding: 10px;
            }
        """)

        central_widget = QWidget()
        root_layout = QHBoxLayout(central_widget)
        root_layout.setContentsMargins(0, 0, 0, 0)
        root_layout.setSpacing(0)

        sidebar = QFrame()
        sidebar.setObjectName("sidebar")
        sidebar.setFixedWidth(230)

        sidebar_layout = QVBoxLayout(sidebar)
        sidebar_layout.setContentsMargins(20, 30, 20, 20)
        sidebar_layout.setSpacing(10)

        brand = QLabel("LEDGER")
        brand.setObjectName("brand")

        tagline = QLabel("Transaction Integrity Engine")
        tagline.setObjectName("muted")
        tagline.setWordWrap(True)

        sidebar_layout.addWidget(brand)
        sidebar_layout.addWidget(tagline)
        sidebar_layout.addSpacing(35)

        self.navigation_buttons = {}

        for name in ("Dashboard", "Accounts", "Transactions"):
            button = QPushButton(name)
            button.setCheckable(True)
            button.setEnabled(name == "Dashboard")
            button.setChecked(name == "Dashboard")

            sidebar_layout.addWidget(button)
            self.navigation_buttons[name] = button

        sidebar_layout.addStretch()

        version = QLabel("LEDGER • Development Preview")
        version.setObjectName("muted")
        version.setWordWrap(True)
        sidebar_layout.addWidget(version)

        content = QWidget()
        content_layout = QVBoxLayout(content)
        content_layout.setContentsMargins(35, 35, 35, 35)
        content_layout.setSpacing(22)

        heading = QLabel("Dashboard")
        heading.setObjectName("heading")
        content_layout.addWidget(heading)

        description = QLabel(
            "Accounting overview — interface preview"
        )
        description.setObjectName("muted")
        content_layout.addWidget(description)

        cards_layout = QHBoxLayout()
        cards_layout.setSpacing(15)

        cards = (
            ("Accounts", "—"),
            ("Transactions", "—"),
            ("Integrity", "Not checked"),
        )

        for label_text, value_text in cards:
            card = QFrame()
            card.setObjectName("card")

            card_layout = QVBoxLayout(card)
            card_layout.setContentsMargins(20, 20, 20, 20)

            card_label = QLabel(label_text)
            card_label.setObjectName("muted")

            card_value = QLabel(value_text)
            card_value.setObjectName("cardValue")

            card_layout.addWidget(card_label)
            card_layout.addWidget(card_value)

            cards_layout.addWidget(card)

        content_layout.addLayout(cards_layout)

        section_title = QLabel("Recent Transactions")
        section_title.setObjectName("heading")
        content_layout.addWidget(section_title)

        table = QTableWidget(0, 4)
        table.setHorizontalHeaderLabels(
            ["Transaction ID", "Account", "Amount", "Type"]
        )

        table.setEditTriggers(
            QTableWidget.EditTrigger.NoEditTriggers
        )
        table.setAlternatingRowColors(True)
        table.setSelectionBehavior(
            QTableWidget.SelectionBehavior.SelectRows
        )

        table.horizontalHeader().setStretchLastSection(True)
        table.verticalHeader().setVisible(False)

        content_layout.addWidget(table)

        empty_state = QLabel(
            "Preview only — no financial data has been loaded."
        )
        empty_state.setObjectName("muted")
        empty_state.setAlignment(Qt.AlignmentFlag.AlignCenter)
        content_layout.addWidget(empty_state)

        root_layout.addWidget(sidebar)
        root_layout.addWidget(content, 1)

        self.setCentralWidget(central_widget)
