from services.auth_service import create_user

if __name__ == "__main__":
    create_user("admin", "admin123", "medecin")
    create_user("secretaire", "secret123", "secretaire")

    print("Utilisateurs recréés avec succès")
