from PyQt6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QPushButton,
    QLabel
)

from ui.patient_window import PatientWindow


class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Cabinet de Gynécologie - Accueil")
        self.resize(400, 300)

        layout = QVBoxLayout()

        title = QLabel("Tableau de bord")
        title.setStyleSheet("font-size:18px; font-weight:bold;")

        btn_patients = QPushButton("Gestion des patientes")
        btn_patients.clicked.connect(self.open_patients)

        btn_quit = QPushButton("Quitter")
        btn_quit.clicked.connect(self.close)

        layout.addWidget(title)
        layout.addWidget(btn_patients)
        layout.addStretch()
        layout.addWidget(btn_quit)

        self.setLayout(layout)

    def open_patients(self):
        self.patient_window = PatientWindow()
        self.patient_window.show()
