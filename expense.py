
import math
from datetime import datetime


class Expense:

    FIELDS = ["date", "category", "description", "amount"]

    def __init__(self, date, category, description, amount):
        self.date = date
        self.category = category
        self.description = description
        self.amount = amount

    @classmethod
    def from_row(cls, row):
        """Clean and validate expense data."""

        clean = {
            key: (row.get(key) or "").strip()
            for key in cls.FIELDS
        }

        # Check missing values
        if not all(clean.values()):
            raise ValueError("Missing value")

        # Validate date
        try:
            datetime.strptime(clean["date"], "%Y-%m-%d")
        except ValueError:
            raise ValueError("Invalid date. Use YYYY-MM-DD")

        # Validate amount
        try:
            amount = float(clean["amount"])
        except ValueError:
            raise ValueError("Invalid amount")

        if not math.isfinite(amount) or amount <= 0:
            raise ValueError("Amount must be a positive number")

        return cls(
            clean["date"],
            clean["category"].title(),
            clean["description"],
            round(amount, 2)
        )

    def to_dict(self):
        """Convert expense into dictionary."""

        return {
            key: getattr(self, key)
            for key in self.FIELDS
        }

    def __str__(self):
        """Display expense in readable format."""

        return (
            f"{self.date}  "
            f"{self.category:<10} "
            f"{self.description:<20} "
            f"{self.amount:>9.2f}"
        )
