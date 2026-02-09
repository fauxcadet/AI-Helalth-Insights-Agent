import sqlite3
import pandas as pd

DB_PATH = "health_history.db"


def get_conn():
    return sqlite3.connect(DB_PATH, check_same_thread=False)


def init_db():
    conn = get_conn()
    with open("src/db/schema.sql") as f:
        conn.executescript(f.read())
    conn.commit()
    conn.close()


# -------------------------
# PATIENTS
# -------------------------

def add_patient(name, age, gender):
    conn = get_conn()
    cur = conn.cursor()

    cur.execute(
        "INSERT INTO patients (name, age, gender) VALUES (?, ?, ?)",
        (name, age, gender),
    )

    conn.commit()
    conn.close()


def get_patients():
    conn = get_conn()
    df = pd.read_sql("SELECT * FROM patients", conn)
    conn.close()
    return df


# -------------------------
# REPORTS
# -------------------------

def save_report(patient_id, lab_values, raw_text, date):
    conn = get_conn()
    cur = conn.cursor()

    cur.execute(
        "INSERT INTO reports (patient_id, report_date, raw_text) VALUES (?, ?, ?)",
        (patient_id, date, raw_text),
    )

    report_id = cur.lastrowid

    for test, value in lab_values.items():
        cur.execute(
            "INSERT INTO lab_values VALUES (?, ?, ?)",
            (report_id, test, value),
        )

    conn.commit()
    conn.close()


def get_history(patient_id):
    conn = get_conn()

    query = """
SELECT r.report_date, l.test_name, l.value
FROM reports r
JOIN lab_values l ON r.id = l.report_id
WHERE r.patient_id = ?
ORDER BY r.report_date
"""

    df = pd.read_sql(query, conn, params=(patient_id,))
    conn.close()

    return df
