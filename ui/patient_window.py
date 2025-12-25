from PyQt6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLineEdit,
    QPushButton,
    QLabel,
    QTableWidget,
    QTableWidgetItem,
    QMessageBox
)

from services.patient_service import (
    add_patient,
    get_all_patients,
    delete_patient,
    update_patient
)

from ui.consultation_window import ConsultationWindow


class PatientWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Gestion des patientes")
        self.resize(800, 600)

        self.selected_patient_id = None
        self.selected_patient_name = ""

        layout = QVBoxLayout()

        # =========================
        # TITRE
        # =========================
        title = QLabel("Gestion des patientes")
        title.setStyleSheet("font-size:18px; font-weight:bold;")

        # =========================
        # BARRE DE RECHERCHE
        # =========================
        self.search = QLineEdit()
        self.search.setPlaceholderText("Rechercher par nom, prénom ou téléphone...")
        self.search.textChanged.connect(self.filter_patients)

        # =========================
        # FORMULAIRE
        # =========================
        self.nom = QLineEdit()
        self.nom.setPlaceholderText("Nom")

        self.prenom = QLineEdit()
        self.prenom.setPlaceholderText("Prénom")

        self.age = QLineEdit()
        self.age.setPlaceholderText("Âge")

        self.tel = QLineEdit()
        self.tel.setPlaceholderText("Téléphone")

        btn_add = QPushButton("Ajouter")
        btn_add.clicked.connect(self.save_patient)

        btn_update = QPushButton("Modifier")
        btn_update.clicked.connect(self.update_selected_patient)

        btn_delete = QPushButton("Supprimer")
        btn_delete.clicked.connect(self.delete_selected_patient)

        btn_consult = QPushButton("Voir consultations")
        btn_consult.clicked.connect(self.open_consultations)

        # =========================
        # TABLE
        # =========================
        self.table = QTableWidget()
        self.table.setColumnCount(4)
        self.table.setHorizontalHeaderLabels(
            ["Nom", "Prénom", "Âge", "Téléphone"]
        )
        self.table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.table.cellClicked.connect(self.on_table_click)

        # =========================
        # LAYOUT
        # =========================
        layout.addWidget(title)
        layout.addWidget(self.search)
        layout.addWidget(self.nom)
        layout.addWidget(self.prenom)
        layout.addWidget(self.age)
        layout.addWidget(self.tel)
        layout.addWidget(btn_add)
        layout.addWidget(btn_update)
        layout.addWidget(btn_delete)
        layout.addWidget(btn_consult)
        layout.addWidget(QLabel("Liste des patientes"))
        layout.addWidget(self.table)

        self.setLayout(layout)

        self.load_patients()

    # =============================
    # LOGIQUE
    # =============================

    def load_patients(self):
        self.all_patients = get_all_patients()
        self.display_patients(self.all_patients)

    def display_patients(self, patients):
        self.table.setRowCount(len(patients))
        self.patient_ids = []

        for row, p in enumerate(patients):
            self.patient_ids.append(p[0])
            self.table.setItem(row, 0, QTableWidgetItem(p[1]))
            self.table.setItem(row, 1, QTableWidgetItem(p[2]))
            self.table.setItem(row, 2, QTableWidgetItem(str(p[3])))
            self.table.setItem(row, 3, QTableWidgetItem(p[4]))

    def filter_patients(self):
        text = self.search.text().lower()

        filtered = [
            p for p in self.all_patients
            if text in p[1].lower()
            or text in p[2].lower()
            or text in p[4].lower()
        ]

        self.display_patients(filtered)

    def save_patient(self):
        if not self.age.text().isdigit():
            QMessageBox.warning(self, "Erreur", "Âge invalide")
            return

        add_patient(
            self.nom.text().strip(),
            self.prenom.text().strip(),
            int(self.age.text()),
            self.tel.text().strip()
        )
        self.clear_form()
        self.load_patients()

    def on_table_click(self, row, col):
        self.selected_patient_id = self.patient_ids[row]
        self.selected_patient_name = (
            self.table.item(row, 0).text()
            + " "
            + self.table.item(row, 1).text()
        )

        self.nom.setText(self.table.item(row, 0).text())
        self.prenom.setText(self.table.item(row, 1).text())
        self.age.setText(self.table.item(row, 2).text())
        self.tel.setText(self.table.item(row, 3).text())

    def update_selected_patient(self):
        if self.selected_patient_id is None:
            return

        update_patient(
            self.selected_patient_id,
            self.nom.text(),
            self.prenom.text(),
            int(self.age.text()),
            self.tel.text()
        )
        self.clear_form()
        self.load_patients()

    def delete_selected_patient(self):
        if self.selected_patient_id is None:
            return

        delete_patient(self.selected_patient_id)
        self.clear_form()
        self.load_patients()

    def open_consultations(self):
        if self.selected_patient_id is None:
            QMessageBox.warning(
                self,
                "Aucune sélection",
                "Veuillez sélectionner une patiente."
            )
            return

        self.consult_window = ConsultationWindow(
            self.selected_patient_id,
            self.selected_patient_name
        )
        self.consult_window.show()

    def clear_form(self):
        self.nom.clear()
        self.prenom.clear()
        self.age.clear()
        self.tel.clear()
        self.selected_patient_id = None
