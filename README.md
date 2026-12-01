# GoIT Data Science — Homework 2

## Task Management Database (SQLite)

This project implements a task management database using SQLite and Python. It includes database schema creation, data seeding with Faker, and 14 SQL queries for working with users, tasks, and task statuses.

## Technologies

- Python
- SQLite
- Faker

## Database Structure

The database consists of three tables:

- **users** — stores user names and email addresses.
- **status** — stores task statuses (`new`, `in progress`, `completed`).
- **tasks** — stores task titles, descriptions, statuses, and assigned users.

## Project Structure

- `create_tables.sql` — SQL script for creating database tables.
- `create_db.py` — creates the database and tables.
- `seed.py` — fills the database with test data using Faker.
- `queries.sql` — contains 14 SQL queries.
- `run_queries.py` — executes SQL queries from the file.
- `database.db` — SQLite database.
- `requirements.txt` — project dependencies.

## Installation and Usage

1. Clone the repository:

   ```bash
   git clone https://github.com/kalyniuk-an/goit-ds-hw-02.git
   cd goit-ds-hw-02
   ```

2. Create a virtual environment:

   ```bash
   python -m venv venv
   ```

3. Activate the virtual environment:

   ```bash
   source venv/Scripts/activate
   ```

4. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

5. Create the database and tables:

   ```bash
   python create_db.py
   ```

6. Seed the database with test data:

   ```bash
   python seed.py
   ```

7. Execute SQL queries:

   ```bash
   python run_queries.py
   ```

## SQL Queries

The project includes 14 SQL queries covering:

- Selecting tasks by user.
- Selecting tasks by status.
- Updating task status.
- Finding users without tasks.
- Adding new tasks.
- Selecting unfinished tasks.
- Deleting tasks.
- Filtering users by email.
- Updating user information.
- Counting tasks by status.
- Joining tasks with users.
- Finding tasks with missing descriptions.
- Selecting tasks with a specific status.
- Counting tasks for every user, including users without tasks.

## Author

GoIT Data Science course homework.
