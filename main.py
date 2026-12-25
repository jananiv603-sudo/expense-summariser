
from tracker import ExpenseTracker


DATA_FILE = "data/expenses.csv"


def display_expenses(expenses):

    if not expenses:
        print("\nNo expenses found.")
        return

    print("\n" + "-" * 65)
    print(f"{'DATE':<12} {'CATEGORY':<12} {'DESCRIPTION':<22} {'AMOUNT':>10}")
    print("-" * 65)

    for expense in expenses:
        print(
            f"{expense.date:<12} "
            f"{expense.category:<12} "
            f"{expense.description:<22} "
            f"{expense.amount:>10.2f}"
        )

    print("-" * 65)


def show_summary(tracker):

    print("\n========== EXPENSE SUMMARY ==========")

    totals = tracker.category_totals()

    if not totals:
        print("No expenses available.")
    else:
        for category, amount in totals.items():
            print(f"{category:<15} : {amount:.2f}")

        print("-" * 35)
        print(f"TOTAL EXPENSES  : {tracker.total():.2f}")

    print("=====================================")


def main():

    tracker = ExpenseTracker(DATA_FILE)

    print("\n=====================================")
    print("       PYTHON EXPENSE TRACKER")
    print("=====================================")

    if tracker.skipped:
        print(f"\nWarning: {len(tracker.skipped)} invalid CSV row(s) skipped.")

    while True:

        print("\n------------ MAIN MENU -------------")
        print("1. View All Expenses")
        print("2. Add New Expense")
        print("3. Search Expenses")
        print("4. View Expense Summary")
        print("5. Export JSON Report")
        print("6. Exit")
        print("------------------------------------")

        choice = input("Enter your choice (1-6): ").strip()

        # View expenses
        if choice == "1":
            display_expenses(tracker.expenses)

        # Add new expense
        elif choice == "2":

            print("\n========== ADD NEW EXPENSE ==========")

            date = input("Enter date (YYYY-MM-DD): ")
            category = input("Enter category: ")
            description = input("Enter description: ")
            amount = input("Enter amount: ")

            try:
                expense = tracker.add(
                    date,
                    category,
                    description,
                    amount
                )

                print("\nExpense added successfully!")
                print(expense)

            except ValueError as error:
                print(f"\nInvalid expense: {error}")

        # Search expenses
        elif choice == "3":

            word = input("\nEnter keyword to search: ")

            results = tracker.search(word)

            print(f"\nFound {len(results)} matching expense(s).")

            display_expenses(results)

        # Show summary
        elif choice == "4":
            show_summary(tracker)

        # Export JSON
        elif choice == "5":

            path = tracker.export_json()

            print(f"\nReport exported successfully!")
            print(f"File location: {path}")

        # Exit
        elif choice == "6":

            print("\nThank you for using Python Expense Tracker!")
            print("Your expenses are safely stored in the CSV file.")
            break

        else:
            print("\nInvalid choice! Please enter a number between 1 and 6.")


if __name__ == "__main__":
    main()
