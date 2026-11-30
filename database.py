import sqlite3
from pathlib import Path

# Database file location
BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "jobshield.db"


# Connect to database
def get_connection():
    conn = sqlite3.connect(DB_PATH)
    return conn


# Create database and table
def create_database():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS job_checks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            job_description TEXT NOT NULL,
            status TEXT NOT NULL,
            risk_score REAL,
            reasons TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()


# Save job checking details
def save_job_check(description, status, score, reasons):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO job_checks
        (job_description, status, risk_score, reasons)
        VALUES (?, ?, ?, ?)
    """, (description, status, score, reasons))

    conn.commit()

    job_id = cursor.lastrowid
    conn.close()

    return job_id


# Display saved job details
def get_all_job_checks():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM job_checks ORDER BY id DESC")
    records = cursor.fetchall()

    conn.close()
    return records


# Run database
if __name__ == "__main__":
    create_database()
    print("JobShield database created successfully!")

    print("Database location:", DB_PATH)