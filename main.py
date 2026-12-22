"""Expense summariser: reads a CSV of expenses and prints useful totals."""
import csv
from pathlib import Path

DATA_FILE = Path(__file__).parent / "data" / "expenses.csv"


def load_expenses(path):
    """Return the CSV rows as a list of dictionaries with float amounts."""
    with open(path, newline="", encoding="utf-8") as file:
        expenses = list(csv.DictReader(file))
    for row in expenses:
        row["amount"] = float(row["amount"])
    return expenses


def total_spent(expenses):
    return sum(row["amount"] for row in expenses)


def totals_by(expenses, key_of):
    """Group amounts by whatever key_of(row) returns."""
    totals = {}
    for row in expenses:
        key = key_of(row)
        totals[key] = totals.get(key, 0) + row["amount"]
    return totals


def totals_by_category(expenses):
    return totals_by(expenses, lambda row: row["category"])


def totals_by_month(expenses):
    return totals_by(expenses, lambda row: row["date"][:7])


def biggest_expense(expenses):
    return max(expenses, key=lambda row: row["amount"])


def format_row(row):
    return (f"{row['date']:<12}{row['category']:<15}"
            f"{row['description']:<24}{row['amount']:>10.2f}")


def show_all(expenses):
    print(f"\n{'Date':<12}{'Category':<15}{'Description':<24}{'Amount':>10}")
    print("-" * 61)
    for row in expenses:
        print(format_row(row))
    print("-" * 61)
    print(f"{'TOTAL':<51}{total_spent(expenses):>10.2f}")


def show_totals(title, totals, grand_total):
    print(f"\n{title:<15}{'Amount':>10}")
    print("-" * 25)
    for name, amount in sorted(totals.items()):
        print(f"{name:<15}{amount:>10.2f}")
    print("-" * 25)
    print(f"{'TOTAL':<15}{grand_total:>10.2f}")


def show_biggest(expenses):
    print("\nBiggest expense:")
    print(format_row(biggest_expense(expenses)))


def main():
    try:
        expenses = load_expenses(DATA_FILE)
    except FileNotFoundError:
        print(f"File not found: {DATA_FILE}")
        return
    if not expenses:
        print("No expenses found.")
        return

    while True:
        print("\n=== Expense Summariser ===")
        print("1) Show all\n2) Totals by category\n3) Biggest expense")
        print("4) Quit\n5) Totals by month")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            show_all(expenses)
        elif choice == "2":
            show_totals("Category", totals_by_category(expenses), total_spent(expenses))
        elif choice == "3":
            show_biggest(expenses)
        elif choice == "4":
            print("Goodbye!")
            break
        elif choice == "5":
            show_totals("Month", totals_by_month(expenses), total_spent(expenses))
        else:
            print("Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()