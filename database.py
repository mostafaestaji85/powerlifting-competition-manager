"""SQLite storage for categories and athletes."""
import os
import sqlite3

from paths import DATA_DIR

DB_PATH = os.path.join(DATA_DIR, "data.db")
ATHLETE_FIELDS = (
    "lottery", "fullname", "club", "city", "weight",
    "lift1", "lift2", "lift3", "result",
)


def connect():
    return sqlite3.connect(DB_PATH)


def create_tables():
    conn = connect()
    cur = conn.cursor()

    # رده‌های سنی
    cur.execute("""
    CREATE TABLE IF NOT EXISTS age_categories (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        weight TEXT
    )
    """)

    # شرکت‌کنندگان
    cur.execute("""
    CREATE TABLE IF NOT EXISTS athletes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        category_id INTEGER,
        lottery TEXT,
        fullname TEXT,
        club TEXT,
        city TEXT,
        weight TEXT,
        lift1 TEXT,
        lift2 TEXT,
        lift3 TEXT,
        result TEXT,
        FOREIGN KEY(category_id) REFERENCES age_categories(id)
    )
    """)

    _repair_categories(cur)

    conn.commit()
    conn.close()


def _repair_categories(cur):
    """Older versions' restore dropped the primary key; rebuild the table."""
    cur.execute("PRAGMA table_info(age_categories)")
    if any(col[1] == "id" and col[5] for col in cur.fetchall()):
        return
    cur.execute("ALTER TABLE age_categories RENAME TO age_categories_old")
    cur.execute("""
    CREATE TABLE age_categories (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        weight TEXT
    )
    """)
    cur.execute("""
    INSERT INTO age_categories (id, name, weight)
    SELECT id, name, weight FROM age_categories_old
    """)
    cur.execute("DROP TABLE age_categories_old")


def add_category(name, weight):
    conn = connect()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO age_categories (name, weight) VALUES (?, ?)",
        (name, weight)
    )
    conn.commit()
    conn.close()


def get_categories():
    conn = connect()
    cur = conn.cursor()
    cur.execute("SELECT id, name, weight FROM age_categories")
    rows = cur.fetchall()
    conn.close()
    return rows


def add_athlete(category_id, data):
    conn = connect()
    cur = conn.cursor()
    cur.execute("""
    INSERT INTO athletes (
        category_id, lottery, fullname, club, city,
        weight, lift1, lift2, lift3, result
    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (category_id, *data))
    conn.commit()
    conn.close()


def get_athletes(category_id):
    conn = connect()
    cur = conn.cursor()
    cur.execute("""
    SELECT id,
           lottery, fullname, club, city, weight,
           lift1, lift2, lift3, result
    FROM athletes WHERE category_id = ?
    """, (category_id,))
    rows = cur.fetchall()
    conn.close()
    return rows


def update_athlete_field(athlete_id, field, value):
    if field not in ATHLETE_FIELDS:
        raise ValueError(f"Unknown field: {field}")
    conn = connect()
    cur = conn.cursor()
    cur.execute(
        f"UPDATE athletes SET {field} = ? WHERE id = ?",
        (value, athlete_id)
    )
    conn.commit()
    conn.close()
