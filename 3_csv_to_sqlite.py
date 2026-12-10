import csv
import sqlite3

CSV_PATH = "users.csv"
DB_PATH = "users.db"


def init_db(conn: sqlite3.Connection) -> None:
    """Create the users table if it does not exist."""
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE
        )
        """
    )
    conn.commit()


def import_csv_to_db(csv_path: str, conn: sqlite3.Connection) -> int:
    """Read user records from a CSV file and insert them into SQLite."""
    inserted = 0
    with open(csv_path, mode="r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = [(row["name"].strip(), row["email"].strip()) for row in reader]

    cursor = conn.executemany(
        "INSERT OR IGNORE INTO users (name, email) VALUES (?, ?)",
        rows,
    )
    inserted = cursor.rowcount
    conn.commit()
    return inserted


def display_users(conn: sqlite3.Connection) -> None:
    """Print all users stored in the SQLite database."""
    rows = conn.execute("SELECT id, name, email FROM users ORDER BY id").fetchall()
    print(f"{'ID':<4} {'Name':<20} {'Email'}")
    print("-" * 55)
    for user_id, name, email in rows:
        print(f"{user_id:<4} {name:<20} {email}")


def main() -> None:
    with sqlite3.connect(DB_PATH) as conn:
        init_db(conn)
        count = import_csv_to_db(CSV_PATH, conn)
        print(f"Inserted {count} new user(s) from {CSV_PATH}.")
        display_users(conn)


if __name__ == "__main__":
    main()
