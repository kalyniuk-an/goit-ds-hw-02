
import sqlite3
from pathlib import Path
from faker import Faker
from random import randint, choice

BASE_DIR = Path(__file__).resolve().parent
DB_FILE = BASE_DIR / "database.db"

fake = Faker("uk_UA")


def seed():
    with sqlite3.connect(DB_FILE) as conn:
        conn.execute("PRAGMA foreign_keys = ON")

        cursor = conn.cursor()

        # Очищуємо таблиці перед повторним заповненням
        cursor.execute("DELETE FROM tasks")
        cursor.execute("DELETE FROM users")
        cursor.execute("DELETE FROM status")

        # Скидаємо лічильники автоінкременту
        cursor.execute(
            "DELETE FROM sqlite_sequence WHERE name IN ('users', 'status', 'tasks')")

        # Створюємо статуси
        statuses = ["new", "in progress", "completed"]

        cursor.executemany(
            "INSERT INTO status (name) VALUES (?)",
            [(status,) for status in statuses]
        )

        # Отримуємо ID статусів
        status_ids = [
            row[0] for row in cursor.execute("SELECT id FROM status")
        ]

        # Створюємо користувачів
        users = [
            (fake.full_name(), fake.unique.email())
            for _ in range(20)
        ]

        cursor.executemany(
            "INSERT INTO users (fullname, email) VALUES (?, ?)",
            users
        )

        # Отримуємо ID користувачів
        user_ids = [
            row[0] for row in cursor.execute("SELECT id FROM users")
        ]

        # Створюємо завдання
        tasks = []

        for _ in range(50):
            title = fake.sentence(nb_words=5)
            description = fake.text(max_nb_chars=200)
            status_id = choice(status_ids)
            user_id = choice(user_ids)

            tasks.append((title, description, status_id, user_id))

        for _ in range(3):
            title = fake.sentence(nb_words=5)
            status_id = choice(status_ids)
            user_id = choice(user_ids)

            tasks.append((title, None, status_id, user_id))

        cursor.executemany(
            """
                INSERT INTO tasks (title, description, status_id, user_id)
                VALUES (?, ?, ?, ?)
                """,
            tasks
        )

    print("Базу даних успішно заповнено тестовими даними!")


if __name__ == "__main__":
    seed()
