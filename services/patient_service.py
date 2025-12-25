from database.db import get_connection


def add_patient(nom, prenom, date_naissance, telephone):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        """
        INSERT INTO patients (nom, prenom, date_naissance, telephone)
        VALUES (?, ?, ?, ?)
        """,
        (nom, prenom, date_naissance, telephone)
    )
    conn.commit()
    conn.close()


def update_patient(patient_id, nom, prenom, date_naissance, telephone):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        """
        UPDATE patients
        SET nom = ?, prenom = ?, date_naissance = ?, telephone = ?
        WHERE id = ?
        """,
        (nom, prenom, date_naissance, telephone, patient_id)
    )
    conn.commit()
    conn.close()


def delete_patient(patient_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM patients WHERE id = ?", (patient_id,))
    conn.commit()
    conn.close()


def get_all_patients():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        """
        SELECT id, nom, prenom, date_naissance, telephone
        FROM patients
        ORDER BY nom
        """
    )
    rows = cursor.fetchall()
    conn.close()
    return rows
