from PyQt6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
    QPushButton,
    QMessageBox,
    QComboBox,
    QTextEdit,
    QCalendarWidget,
    QTimeEdit
)
from PyQt6.QtCore import QTime
from services.patient_service import get_all_patients
from services.appointment_service import add_appointment


class AppointmentsWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Planning des rendez-vous")
        self.resize(900, 600)

        layout = QVBoxLayout()

        title = QLabel("Planning des rendez-vous")
        title.setStyleSheet("font-size:18px; font-weight:bold;")

        # =========================
        # PATIENT (LISTE)
        # =========================
        self.patient_combo = QComboBox()
        self.patients = get_all_patients()
        for p in self.patients:
            self.patient_combo.addItem(f"{p[1]} {p[2]}", p[0])

        # =========================
        # CALENDRIER
        # =========================
        self.calendar = QCalendarWidget()
        self.calendar.setGridVisible(True)

        # =========================
        # HEURE
        # =========================
        self.time_edit = QTimeEdit()
        self.time_edit.setTime(QTime.currentTime())
        self.time_edit.setDisplayFormat("HH:mm")

        # =========================
        # MOTIF
        # =========================
        self.motif = QTextEdit()
        self.motif.setPlaceholderText("Motif du rendez-vous")

        btn_add = QPushButton("Ajouter rendez-vous")
        btn_add.clicked.connect(self.save_appointment)

        btn_back = QPushButton("⬅️ Retour")
        btn_back.clicked.connect(self.close)


        layout.addWidget(title)
        layout.addWidget(QLabel("Patiente"))
        layout.addWidget(self.patient_combo)
        layout.addWidget(QLabel("Date"))
        layout.addWidget(self.calendar)
        layout.addWidget(QLabel("Heure"))
        layout.addWidget(self.time_edit)
        layout.addWidget(QLabel("Motif"))
        layout.addWidget(self.motif)
        layout.addWidget(btn_add)

        self.setLayout(layout)

    # =============================
    # LOGIQUE
    # =============================

    def save_appointment(self):
        patient_id = self.patient_combo.currentData()
        date = self.calendar.selectedDate().toString("yyyy-MM-dd")
        heure = self.time_edit.time().toString("HH:mm")
        motif = self.motif.toPlainText().strip()

        if not motif:
            QMessageBox.warning(self, "Erreur", "Motif obligatoire.")
            return

        add_appointment(patient_id, date, heure, motif)

        QMessageBox.information(self, "Succès", "Rendez-vous ajouté.")
        self.motif.clear()
