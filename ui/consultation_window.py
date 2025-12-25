from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QLabel,
    QPushButton, QTextEdit
)
from datetime import datetime
from services.consultation_service import add_consultation
from services.audit_service import log_action
from services.pdf_service import export_consultation_pdf


class ConsultationWindow(QWidget):
    def __init__(self, patient_id, patient_name, role):
        super().__init__()
        self.patient_id = patient_id
        self.patient_name = patient_name
        self.role = role

        self.setWindowTitle("Consultation")
        self.resize(600, 400)

        layout = QVBoxLayout()

        self.motif = QTextEdit()
        self.notes = QTextEdit()

        btn_add = QPushButton("Ajouter consultation")
        btn_pdf = QPushButton("Exporter PDF")

        btn_add.clicked.connect(self.save)
        btn_pdf.clicked.connect(self.export)

        layout.addWidget(QLabel(patient_name))
        layout.addWidget(self.motif)
        layout.addWidget(self.notes)
        layout.addWidget(btn_add)
        layout.addWidget(btn_pdf)

        self.setLayout(layout)

    def save(self):
        add_consultation(
            self.patient_id,
            datetime.now().strftime("%Y-%m-%d"),
            self.motif.toPlainText(),
            self.notes.toPlainText()
        )
        log_action(self.role, f"Ajout consultation {self.patient_name}")

    def export(self):
        export_consultation_pdf(
            self.patient_name,
            {
                "date": datetime.now().strftime("%Y-%m-%d"),
                "motif": self.motif.toPlainText(),
                "notes": self.notes.toPlainText()
            }
        )
        log_action(self.role, f"Export PDF {self.patient_name}")
