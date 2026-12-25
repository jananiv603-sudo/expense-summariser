
import csv
import json
from pathlib import Path

from expense import Expense


class ExpenseTracker:

    def __init__(self, csv_path):
        self.csv_path = Path(csv_path)
        self.expenses = []
        self.skipped = []

        self.load()

    # Load expenses from CSV
    def load(self):
        self.expenses.clear()
        self.skipped.clear()

        if not self.csv_path.exists():
            return

        with open(
            self.csv_path,
            "r",
            newline="",
            encoding="utf-8-sig"
        ) as file:

            reader = csv.DictReader(file, skipinitialspace=True)

            if not reader.fieldnames:
                return

            # Clean column names
            reader.fieldnames = [
                name.strip().lower() for name in reader.fieldnames
            ]

            for row in reader:
                # Ignore completely blank rows
                if not row or not any(
                    str(value or "").strip()
                    for value in row.values()
                    if value is not None
                ):
                    continue

                try:
                    expense = Expense.from_row(row)
                    self.expenses.append(expense)

                except (ValueError, TypeError) as error:
                    self.skipped.append(
                        (reader.line_num, str(error))
                    )

    # Add a new expense
    def add(self, date, category, description, amount):

        expense = Expense.from_row({
            "date": str(date or ""),
            "category": str(category or ""),
            "description": str(description or ""),
            "amount": str(amount) if amount is not None else ""
        })

        self.csv_path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        content = (
            self.csv_path.read_text(encoding="utf-8-sig")
            if self.csv_path.exists()
            else ""
        )

        with open(
            self.csv_path,
            "a",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.DictWriter(
                file,
                fieldnames=Expense.FIELDS
            )

            if not content:
                writer.writeheader()

            elif not content.endswith(("\n", "\r")):
                file.write("\n")

            writer.writerow(expense.to_dict())

        self.expenses.append(expense)

        return expense

    # Search expenses without case sensitivity
    def search(self, word):

        word = word.strip().casefold()

        return [
            expense for expense in self.expenses
            if word in (
                f"{expense.date} "
                f"{expense.category} "
                f"{expense.description} "
                f"{expense.amount}"
            ).casefold()
        ]

    # Calculate category-wise totals
    def category_totals(self):

        totals = {}

        for expense in self.expenses:

            category = expense.category

            totals[category] = round(
                totals.get(category, 0) + expense.amount,
                2
            )

        return totals

    # Calculate total expenses
    def total(self):

        return round(
            sum(expense.amount for expense in self.expenses),
            2
        )

    # Export expense report into JSON
    def export_json(self, path="report.json"):

        report = {
            "total_expenses": len(self.expenses),
            "total_amount": self.total(),
            "category_totals": self.category_totals(),
            "skipped_rows": len(self.skipped)
        }

        path = Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)

        with open(
            path,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(report, file, indent=4)

        return path
