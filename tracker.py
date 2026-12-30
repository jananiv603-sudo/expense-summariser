
import csv
from collections import Counter

import db
from expense import Expense


class ExpenseTracker:
    """Expense tracker using SQLite database."""

    def __init__(self, conn):
        self.conn = conn

    def add(self, date, category, description, amount):
        """Validate and add a new expense."""

        expense = Expense.from_row({
            "date": date,
            "category": category,
            "description": description,
            "amount": amount
        })

        expense_id = db.add_expense(self.conn, expense)

        return expense_id, expense

    def import_csv(self, path):
        """Import CSV data and skip duplicate records."""

        valid = []
        skipped = []

        with open(path, newline="", encoding="utf-8-sig") as file:

            reader = csv.DictReader(
                file,
                skipinitialspace=True
            )

            names = [
                name.strip().lower()
                for name in (reader.fieldnames or [])
            ]

            missing = [
                field for field in Expense.FIELDS
                if field not in names
            ]

            if missing:
                raise ValueError(
                    f"Wrong columns, missing: {', '.join(missing)}"
                )

            reader.fieldnames = names

            for row in reader:

                if not any(
                    str(value or "").strip()
                    for value in row.values()
                ):
                    continue

                try:
                    expense = Expense.from_row(row)
                    valid.append(expense)

                except (ValueError, TypeError) as error:
                    skipped.append(
                        (reader.line_num, str(error))
                    )

        # Check duplicates before inserting.
        seen = Counter()
        added = 0
        duplicates = 0

        for expense in valid:

            key = tuple(expense.to_dict().values())
            seen[key] += 1

            existing = db.count_matching(
                self.conn,
                expense
            )

            if existing >= seen[key]:
                duplicates += 1

            else:
                db.add_expense(self.conn, expense)
                added += 1

        return added, duplicates, skipped

    def all(self):
        """Get all expenses from SQLite."""
        return db.get_all(self.conn)

    def search(self, word):
        """Search expenses by keyword."""

        word = word.strip().casefold()

        return [
            row for row in self.all()
            if word in " ".join(
                map(str, row[1:])
            ).casefold()
        ]

    def totals(self, month=None):
        """Get category-wise totals."""
        return db.totals_by_category(
            self.conn,
            month
        )

    def delete(self, expense_id):
        """Delete an expense by ID."""
        return db.delete_expense(
            self.conn,
            expense_id
        )

    def export_csv(self, path):
        """Export database records into a CSV file."""

        with open(
            path,
            "x",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.writer(file)

            writer.writerow(Expense.FIELDS)

            writer.writerows(
                row[1:] for row in self.all()
            )
