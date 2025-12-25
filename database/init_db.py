import sqlite3

conn = sqlite3.connect("gyno.db")
cursor = conn.cursor()

# ======================
# PATIENTS
# ======================
cursor.execute("""
CREATE TABLE IF NOT EXISTS patients (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nom TEXT NOT NULL,
    prenom TEXT NOT NULL,
    date_naissance TEXT,
    telephone TEXT
)
""")

# ======================
# CONSULTATIONS
# ======================
cursor.execute("""
CREATE TABLE IF NOT EXISTS consultations (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    patient_id INTEGER,
    date TEXT,
    motif TEXT,
    notes TEXT,
    FOREIGN KEY(patient_id) REFERENCES patients(id)
)
""")

# ======================
# RENDEZ-VOUS
# ======================
cursor.execute("""
CREATE TABLE IF NOT EXISTS rendez_vous (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    patient_id INTEGER,
    date TEXT,
    heure TEXT,
    motif TEXT,
    statut TEXT,
    FOREIGN KEY(patient_id) REFERENCES patients(id)
)
""")

# ======================
# AUDIT LOG (SÉCURITÉ)
# ======================
cursor.execute("""
CREATE TABLE IF NOT EXISTS audit_log (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user TEXT,
    action TEXT,
    date TEXT
)
""")

conn.commit()
conn.close()

print("Base de données initialisée correctement")
