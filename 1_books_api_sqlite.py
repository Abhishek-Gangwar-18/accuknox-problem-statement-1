import sqlite3
import requests

API_URL = "https://openlibrary.org/subjects/python.json?limit=10"
DB_PATH = "books.db"


def fetch_books(api_url: str) -> list[dict]:
    """Fetch book records from the Open Library REST API."""
    response = requests.get(api_url, timeout=15)
    response.raise_for_status()
    data = response.json()

    books = []
    for work in data.get("works", []):
        title = work.get("title", "Unknown Title")
        authors = work.get("authors", [])
        author = authors[0].get("name", "Unknown Author") if authors else "Unknown Author"
        publication_year = work.get("first_publish_year")
        books.append(
            {
                "title": title,
                "author": author,
                "publication_year": publication_year,
            }
        )
    return books


def init_db(conn: sqlite3.Connection) -> None:
    """Create the books table if it does not exist."""
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            author TEXT NOT NULL,
            publication_year INTEGER,
            UNIQUE(title, author)
        )
        """
    )
    conn.commit()


def store_books(conn: sqlite3.Connection, books: list[dict]) -> None:
    """Insert fetched books into SQLite, ignoring duplicates."""
    conn.executemany(
        """
        INSERT OR IGNORE INTO books (title, author, publication_year)
        VALUES (:title, :author, :publication_year)
        """,
        books,
    )
    conn.commit()


def display_books(conn: sqlite3.Connection) -> None:
    """Query and print all books stored in the SQLite database."""
    cursor = conn.execute(
        "SELECT id, title, author, publication_year FROM books ORDER BY id"
    )
    rows = cursor.fetchall()
    print(f"{'ID':<4} {'Title':<45} {'Author':<25} {'Year'}")
    print("-" * 85)
    for book_id, title, author, year in rows:
        year_str = str(year) if year is not None else "N/A"
        print(f"{book_id:<4} {title[:43]:<45} {author[:23]:<25} {year_str}")


def main() -> None:
    books = fetch_books(API_URL)
    with sqlite3.connect(DB_PATH) as conn:
        init_db(conn)
        store_books(conn, books)
        display_books(conn)


if __name__ == "__main__":
    main()
