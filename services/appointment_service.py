from database.db import get_connection
from datetime import datetime


def calculate_status(date_str, time_str):
    rdv_datetime = datetime.strptime(
        f"{date_str} {time_str}", "%Y-%m-%d %H:%M"
    )
    return "Effectué" if rdv_datetime < datetime.now() else "Prévu"


def add_appointment(patient_id, date, heure, motif):
    statut = calculate_status(date, heure)

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        """
        INSERT INTO rendez_vous (patient_id, date, heure, motif, statut)
        VALUES (?, ?, ?, ?, ?)
        """,
        (patient_id, date, heure, motif, statut)
    )
    conn.commit()
    conn.close()


def get_all_appointments():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        """
        SELECT p.nom, p.prenom, r.date, r.heure, r.motif, r.statut
        FROM rendez_vous r
        JOIN patients p ON r.patient_id = p.id
        """
    )
    rows = cursor.fetchall()
    conn.close()
    return rows
def get_appointments_by_date(date):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        """
        SELECT p.nom, p.prenom, r.heure, r.motif, r.statut
        FROM rendez_vous r
        JOIN patients p ON r.patient_id = p.id
        WHERE r.date = ?
        ORDER BY r.heure
        """,
        (date,)
    )
    rows = cursor.fetchall()
    conn.close()
    return rows
