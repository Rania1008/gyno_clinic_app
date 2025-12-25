from PyQt6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
    QLineEdit,
    QTableWidget,
    QTableWidgetItem
)

from services.consultation_service import get_all_consultations


class ConsultationsAllWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Toutes les consultations")
        self.resize(900, 500)

        layout = QVBoxLayout()

        title = QLabel("Historique des consultations")
        title.setStyleSheet("font-size:18px; font-weight:bold;")

        self.search = QLineEdit()
        self.search.setPlaceholderText("Rechercher par nom, prénom ou motif...")
        self.search.textChanged.connect(self.filter_consultations)

        self.table = QTableWidget()
        self.table.setColumnCount(5)
        self.table.setHorizontalHeaderLabels(
            ["Nom", "Prénom", "Date", "Motif", "Notes"]
        )
        self.table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)

        layout.addWidget(title)
        layout.addWidget(self.search)
        layout.addWidget(self.table)

        self.setLayout(layout)

        self.load_consultations()

    def load_consultations(self):
        self.all_consultations = get_all_consultations()
        self.display_consultations(self.all_consultations)

    def display_consultations(self, consultations):
        self.table.setRowCount(len(consultations))

        for row, c in enumerate(consultations):
            self.table.setItem(row, 0, QTableWidgetItem(c[0]))
            self.table.setItem(row, 1, QTableWidgetItem(c[1]))
            self.table.setItem(row, 2, QTableWidgetItem(c[2]))
            self.table.setItem(row, 3, QTableWidgetItem(c[3]))
            self.table.setItem(row, 4, QTableWidgetItem(c[4]))

    def filter_consultations(self):
        text = self.search.text().lower()

        filtered = [
            c for c in self.all_consultations
            if text in c[0].lower()
            or text in c[1].lower()
            or text in c[3].lower()
        ]

        self.display_consultations(filtered)
