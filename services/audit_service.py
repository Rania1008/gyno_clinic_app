from database.db import get_connection
from datetime import datetime


def log_action(user, action):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO audit_log (user, action, date) VALUES (?, ?, ?)",
        (user, action, datetime.now().isoformat())
    )
    conn.commit()
    conn.close()
