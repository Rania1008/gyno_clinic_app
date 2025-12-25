from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QLineEdit, QPushButton, QLabel, QMessageBox
)
from services.auth_service import authenticate
from ui.main_window import MainWindow


class LoginWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Connexion")

        layout = QVBoxLayout()

        self.username = QLineEdit()
        self.username.setPlaceholderText("Nom d'utilisateur")

        self.password = QLineEdit()
        self.password.setPlaceholderText("Mot de passe")
        self.password.setEchoMode(QLineEdit.EchoMode.Password)

        btn = QPushButton("Se connecter")
        btn.clicked.connect(self.login)

        layout.addWidget(QLabel("Connexion au cabinet"))
        layout.addWidget(self.username)
        layout.addWidget(self.password)
        layout.addWidget(btn)

        self.setLayout(layout)

    # ⚠️ CETTE MÉTHODE DOIT ÊTRE À CE NIVEAU D’INDENTATION
    def login(self):
        if authenticate(self.username.text(), self.password.text()):
            self.main_window = MainWindow()
            self.main_window.show()
            self.close()
        else:
            QMessageBox.warning(self, "Erreur", "Identifiants incorrects")
