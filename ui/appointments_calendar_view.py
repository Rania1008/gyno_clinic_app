from PyQt6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
    QListWidget,
    QCalendarWidget
)
from services.appointment_service import get_appointments_by_date


class AppointmentsCalendarView(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Planning - Vue calendrier")
        self.resize(900, 600)

        layout = QVBoxLayout()

        self.calendar = QCalendarWidget()
        self.calendar.selectionChanged.connect(self.load_day)

        self.list = QListWidget()

        layout.addWidget(self.calendar)
        layout.addWidget(QLabel("Rendez-vous du jour"))
        layout.addWidget(self.list)

        self.setLayout(layout)

        self.load_day()

    def load_day(self):
        date = self.calendar.selectedDate().toString("yyyy-MM-dd")
        self.list.clear()

        for rdv in get_appointments_by_date(date):
            self.list.addItem(
                f"{rdv[2]} - {rdv[0]} {rdv[1]} | {rdv[3]} ({rdv[4]})"
            )
