from database.db import get_connection


def add_consultation(patient_id, date, motif, notes):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        """
        INSERT INTO consultations (patient_id, date, motif, notes)
        VALUES (?, ?, ?, ?)
        """,
        (patient_id, date, motif, notes)
    )
    conn.commit()
    conn.close()


def get_consultations_by_patient(patient_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        """
        SELECT date, motif, notes
        FROM consultations
        WHERE patient_id = ?
        ORDER BY id DESC
        """,
        (patient_id,)
    )
    rows = cursor.fetchall()
    conn.close()
    return rows
