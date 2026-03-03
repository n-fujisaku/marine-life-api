import sqlite3

DB_NAME = "ocean.db"


def get_connection():
    return sqlite3.connect(DB_NAME)


def create_table():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS marine_life(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        count INTEGER NOT NULL
    )
    """)

    conn.commit()
    conn.close()


def get_all_marine_life():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM marine_life")
    rows = cursor.fetchall()

    conn.close()
    return rows


def get_marine_life_by_id(marine_id: int):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM marine_life WHERE id = ?",
        (marine_id,)
    )

    row = cursor.fetchone()
    conn.close()
    return row


def create_marine_life(name: str, count: int):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO marine_life (name, count) VALUES (?, ?)",
        (name, count)
    )

    conn.commit()
    conn.close()


def update_marine_life(marine_id: int, name: str, count: int):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE marine_life SET name = ?, count = ? WHERE id = ?",
        (name, count, marine_id)
    )

    conn.commit()
    conn.close()


def delete_marine_life(marine_id: int):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM marine_life WHERE id = ?",
        (marine_id,)
    )

    conn.commit()
    conn.close()


# 🔥 追加部分：Simpson多様度指数計算

def calculate_simpson_index():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT count FROM marine_life")
    counts = cursor.fetchall()

    conn.close()

    if not counts:
        return 0

    total = sum(c[0] for c in counts)

    if total == 0:
        return 0

    pi_squared_sum = sum((c[0] / total) ** 2 for c in counts)

    simpson_index = 1 - pi_squared_sum

    return simpson_index