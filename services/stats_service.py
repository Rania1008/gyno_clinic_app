from database.db import get_connection
from datetime import datetime


def get_dashboard_stats():
    today = datetime.now().strftime("%Y-%m-%d")

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM rendez_vous WHERE date = ?", (today,))
    today_count = cursor.fetchone()[0]

    cursor.execute(
        "SELECT COUNT(*) FROM rendez_vous WHERE date < ? AND statut = 'Prévu'",
        (today,)
    )
    late_count = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM rendez_vous WHERE date > ?", (today,))
    upcoming_count = cursor.fetchone()[0]

    conn.close()
    return today_count, late_count, upcoming_count
