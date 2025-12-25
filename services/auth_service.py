from database.db import get_connection
from utils.security import hash_password, check_password


def create_user(username, password, role):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        """
        INSERT INTO users (username, password, role)
        VALUES (?, ?, ?)
        """,
        (username, hash_password(password), role)
    )
    conn.commit()
    conn.close()


def authenticate(username, password):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        """
        SELECT password, role
        FROM users
        WHERE username = ?
        """,
        (username,)
    )
    row = cursor.fetchone()
    conn.close()

    if row and check_password(password, row[0]):
        return row[1]  # role
    return None
