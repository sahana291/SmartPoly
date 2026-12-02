import sqlite3
from pathlib import Path
from datetime import datetime

BASE_DIR = Path(__file__).resolve().parent.parent
DB_NAME = BASE_DIR / "smartpoly.db"


def create_table():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS sensor_readings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            node_id TEXT,
            temperature REAL,
            humidity REAL,
            light INTEGER,
            timestamp TEXT
        )
    """)

    conn.commit()
    conn.close()


def insert_reading(data):
    create_table()

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO sensor_readings
        (node_id, temperature, humidity, light, timestamp)
        VALUES (?, ?, ?, ?, ?)
    """, (
        data["node_id"],
        data["temperature"],
        data["humidity"],
        data["light"],
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ))

    conn.commit()
    conn.close()


if __name__ == "__main__":
    create_table()
    print("SmartPoly database created successfully!")
    print("Database location:", DB_NAME)
