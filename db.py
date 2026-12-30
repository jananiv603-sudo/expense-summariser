
"""SQLite database operations for the Expense Tracker."""

import sqlite3
from pathlib import Path

# Database file will be created in the project folder.
DB_FILE = Path(__file__).with_name("expenses.db")


def connect(path=DB_FILE):
    """Connect to SQLite and create the expenses table."""

    conn = sqlite3.connect(path)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT NOT NULL,
            category TEXT NOT NULL,
            description TEXT NOT NULL,
            amount REAL NOT NULL CHECK (amount > 0)
        )
    """)

    return conn


def add_expense(conn, expense):
    """Insert a new expense into the database."""

    cursor = conn.execute(
        """
        INSERT INTO expenses (date, category, description, amount)
        VALUES (?, ?, ?, ?)
        """,
        (
            expense.date,
            expense.category,
            expense.description,
            expense.amount
        )
    )

    conn.commit()
    return cursor.lastrowid


def get_all(conn):
    """Retrieve all expenses."""

    return conn.execute(
        """
        SELECT id, date, category, description, amount
        FROM expenses
        ORDER BY date, id
        """
    ).fetchall()


def totals_by_category(conn, month=None):
    """Calculate category-wise expense totals."""

    pattern = f"{month}-%" if month else "%"

    return conn.execute(
        """
        SELECT category, ROUND(SUM(amount), 2)
        FROM expenses
        WHERE date LIKE ?
        GROUP BY category
        ORDER BY MIN(id)
        """,
        (pattern,)
    ).fetchall()


def count_matching(conn, expense):
    """Check whether an identical expense already exists."""

    return conn.execute(
        """
        SELECT COUNT(*)
        FROM expenses
        WHERE date = ?
        AND category = ?
        AND description = ?
        AND amount = ?
        """,
        (
            expense.date,
            expense.category,
            expense.description,
            expense.amount
        )
    ).fetchone()[0]


def delete_expense(conn, expense_id):
    """Delete an expense using its ID."""

    cursor = conn.execute(
        "DELETE FROM expenses WHERE id = ?",
        (expense_id,)
    )

    conn.commit()
    return cursor.rowcount == 1
