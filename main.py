
import argparse
import csv
import sqlite3
import sys
from datetime import datetime

import db
from tracker import ExpenseTracker


def month_type(text):
    """Validate month format YYYY-MM."""

    try:
        return datetime.strptime(
            text, "%Y-%m"
        ).strftime("%Y-%m")

    except ValueError:
        raise argparse.ArgumentTypeError(
            f"'{text}' is not a month. Use YYYY-MM"
        )


def build_parser():
    """Create command-line arguments."""

    parser = argparse.ArgumentParser(
        prog="main.py",
        description="SQLite Expense Tracker"
    )

    sub = parser.add_subparsers(
        dest="command",
        required=True
    )

    # Import command
    import_parser = sub.add_parser(
        "import",
        help="Import expenses from CSV"
    )

    import_parser.add_argument("path")

    # Add command
    add_parser = sub.add_parser(
        "add",
        help="Add a new expense"
    )

    for name in (
        "date",
        "category",
        "description",
        "amount"
    ):
        add_parser.add_argument(f"--{name}")

    # Summary command
    summary_parser = sub.add_parser(
        "summary",
        help="Show expense totals"
    )

    summary_parser.add_argument(
        "--month",
        type=month_type,
        help="Filter by month, example: 2025-03"
    )

    # List command
    sub.add_parser(
        "list",
        help="Display all expenses"
    )

    # Search command
    search_parser = sub.add_parser(
        "search",
        help="Search expenses"
    )

    search_parser.add_argument("word")

    # Delete command
    delete_parser = sub.add_parser(
        "delete",
        help="Delete expense using ID"
    )

    delete_parser.add_argument(
        "id",
        type=int
    )

    # Export command
    export_parser = sub.add_parser(
        "export",
        help="Export expenses to CSV"
    )

    export_parser.add_argument(
        "--format",
        choices=["csv"],
        default="csv"
    )

    export_parser.add_argument(
        "--output",
        default="export.csv"
    )

    return parser


def show_rows(rows):
    """Display expenses in table format."""

    if not rows:
        print("No expenses found.")
        return

    print(
        f"{'ID':<4}{'DATE':<12}"
        f"{'CATEGORY':<15}{'DESCRIPTION':<24}"
        f"{'AMOUNT':>10}"
    )

    print("-" * 65)

    for expense_id, date, category, description, amount in rows:

        print(
            f"{expense_id:<4}{date:<12}"
            f"{category:<15}{description:<24}"
            f"{amount:>10.2f}"
        )


def run(args, tracker):
    """Execute the selected command."""

    if args.command == "import":

        added, duplicates, skipped = tracker.import_csv(
            args.path
        )

        print(
            f"Imported: {added} | "
            f"Duplicates skipped: {duplicates} | "
            f"Invalid rows: {len(skipped)}"
        )

        for line, reason in skipped:
            print(f"Line {line}: {reason}")

    elif args.command == "add":

        values = []

        for name in (
            "date",
            "category",
            "description",
            "amount"
        ):

            value = getattr(args, name)

            if value is None:
                value = input(f"Enter {name}: ")

            values.append(value)

        expense_id, expense = tracker.add(*values)

        print(
            f"Added expense #{expense_id}: "
            f"{expense.category}, "
            f"{expense.description}, "
            f"{expense.amount:.2f}"
        )

    elif args.command == "summary":

        totals = tracker.totals(args.month)

        if not totals:
            print("No expenses found.")
            return

        print(
            f"===== EXPENSE SUMMARY "
            f"({args.month or 'all time'}) ====="
        )

        for category, amount in totals:

            print(
                f"{category:<15} : {amount:>10.2f}"
            )

        print("-" * 30)

        print(
            f"{'TOTAL':<15} : "
            f"{sum(amount for _, amount in totals):>10.2f}"
        )

    elif args.command == "list":

        show_rows(tracker.all())

    elif args.command == "search":

        show_rows(tracker.search(args.word))

    elif args.command == "delete":

        if not tracker.delete(args.id):
            raise ValueError(
                f"No expense with ID {args.id}"
            )

        print(f"Deleted expense #{args.id}")

    elif args.command == "export":

        tracker.export_csv(args.output)

        print(f"Exported to {args.output}")


def main():

    args = build_parser().parse_args()

    conn = None

    try:

        conn = db.connect()

        tracker = ExpenseTracker(conn)

        run(args, tracker)

    except FileNotFoundError as error:

        sys.exit(
            f"Error: File not found: {error.filename}"
        )

    except FileExistsError as error:

        sys.exit(
            f"Error: {error.filename} already exists. "
            "Choose another --output."
        )

    except (
        ValueError,
        OSError,
        csv.Error,
        sqlite3.Error
    ) as error:

        sys.exit(f"Error: {error}")

    except (KeyboardInterrupt, EOFError):

        sys.exit("\nCancelled.")

    finally:

        if conn is not None:
            conn.close()


if __name__ == "__main__":
    main()
