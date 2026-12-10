# AccuKnox - Problem Statement 1

Solutions for the three Python & SQLite tasks:

1. **API Data Retrieval and Storage** (`1_books_api_sqlite.py`): Fetches book data (title, author, publication year) from the Open Library REST API, stores it in `books.db` (SQLite), and prints the stored records.
2. **Data Processing and Visualization** (`2_student_scores_chart.py`): Fetches student test scores from an API endpoint, calculates the average score, and generates a bar chart (`student_scores_chart.png`) with an average reference line.
3. **CSV Data Import to a Database** (`3_csv_to_sqlite.py` + `users.csv`): Reads user records (`name`, `email`) from `users.csv` and inserts them into `users.db` (SQLite).

## Setup & Run

```bash
pip install -r requirements.txt
python 1_books_api_sqlite.py
python 2_student_scores_chart.py
python 3_csv_to_sqlite.py
```
