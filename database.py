import sqlite3

DB_NAME = "ecotogether.db"

def get_connection():
    return sqlite3.connect(DB_NAME, check_same_thread=False)

def create_table():
    conn = get_connection()
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS users (
            username TEXT PRIMARY KEY,
            points REAL
        )
    """)
    conn.commit()
    conn.close()

def get_user(username):
    conn = get_connection()
    c = conn.cursor()
    c.execute("SELECT points FROM users WHERE username=?", (username,))
    row = c.fetchone()
    conn.close()
    return row[0] if row else 0

def update_user(username, points):
    conn = get_connection()
    c = conn.cursor()
    c.execute("""
        INSERT INTO users (username, points)
        VALUES (?, ?)
        ON CONFLICT(username)
        DO UPDATE SET points=?
    """, (username, points, points))
    conn.commit()
    conn.close()

