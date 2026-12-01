import sqlite3
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent

SQL_FILE = BASE_DIR/"create_tables.sql"

DB_FILE = BASE_DIR/"database.db"


def create_db():
    with sqlite3.connect(DB_FILE) as conn:
        conn.execute("PRAGMA foreign_keys = ON")

        with open(SQL_FILE, "r", encoding="utf-8") as file:
            sql_script = file.read()

        conn.executescript(sql_script)

    print("Базу даних та таблиці успішно створено!")


if __name__ == "__main__":
    create_db()
