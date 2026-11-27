
import sqlite3
from pathlib import Path

DB_NAME = Path(__file__).parent / "esimur.db"


def init_db():
    conn = sqlite3.connect(DB_NAME)

    try:
        conn.execute("PRAGMA foreign_keys = ON")
        cursor = conn.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                telegram_id INTEGER UNIQUE NOT NULL,
                first_name TEXT,
                username TEXT,
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS orders (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                telegram_id INTEGER NOT NULL,
                country TEXT NOT NULL,
                tariff TEXT NOT NULL,
                price INTEGER NOT NULL CHECK(price >= 0),
                status TEXT DEFAULT 'pending',
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (telegram_id)
                    REFERENCES users(telegram_id)
            )
        """)

        conn.commit()
        print("eSIMur: база данных успешно создана!")

    finally:
        conn.close()


if __name__ == "__main__":
    init_db()
