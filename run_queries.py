
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DB_FILE = BASE_DIR / "database.db"
SQL_FILE = BASE_DIR / "queries.sql"


def run_queries():
    with sqlite3.connect(DB_FILE) as conn:
        conn.execute("PRAGMA foreign_keys = ON")

        with open(SQL_FILE, "r", encoding="utf-8") as file:
            sql_script = file.read()

        cursor = conn.cursor()

        queries = sql_script.split(";")

        for query in queries:
            query = query.strip()

            if query:
                cursor.execute(query)

                if cursor.description:
                    rows = cursor.fetchall()

                    for row in rows:
                        print(row)


if __name__ == "__main__":
    run_queries()
