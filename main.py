from pathlib import Path
from storage import StorageError, load_expenses, save_expenses
from tracker import ExpenseTracker
from validators import (
    ValidationError,
    validate_amount,
    validate_date,
    validate_non_empty,
)
DATA_FILE = Path(__file__).parent / "expenses.json"
def print_menu() -> None:
    print("\n=== Expense Tracker CLI ===")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. Filter by Category")
    print("4. Category Summary & Total")
    print("5. Exit")
def handle_add(tracker: ExpenseTracker) -> None:
    amount = validate_amount(input("Amount: "))
    category = validate_non_empty(input("Category (e.g., Food, Travel, Bills): "), "Category")
    date = validate_date(input("Date [YYYY-MM-DD, blank for today]: "))
    note = input("Note (optional): ").strip()
    record = tracker.add_expense(amount=amount, category=category, date=date, note=note)
    save_expenses(DATA_FILE, tracker.expenses)
    print(f"Added #{record['id']}: {record['category']} - ${record['amount']:.2f} on {record['date']}")
def handle_view(tracker: ExpenseTracker, category: str | None = None) -> None:
    items = tracker.list_expenses(category=category)
    if not items:
        print("No matching expenses found.")
        return
    print("\nID  | Date       | Category   | Amount   | Note")
    print("-" * 55)
    for item in items:
        print(
            f"{item['id']:<3} | {item['date']:<10} | {item['category']:<10} | "
            f"${item['amount']:<7.2f} | {item['note']}"
        )
def handle_summary(tracker: ExpenseTracker) -> None:
    by_cat = tracker.summary_by_category()
    if not by_cat:
        print("No expenses recorded yet.")
        return
    print("\n--- Summary by Category ---")
    for cat, total in sorted(by_cat.items()):
        print(f"{cat:<15}: ${total:.2f}")
    print("-" * 28)
    print(f"{'Total Spent':<15}: ${tracker.total_spent():.2f}")
def run() -> None:
    try:
        tracker = ExpenseTracker(load_expenses(DATA_FILE))
    except StorageError as exc:
        print(f"Startup Error: {exc}")
        return
    while True:
        print_menu()
        choice = input("Select an option (1-5): ").strip()
        try:
            if choice == "1":
                handle_add(tracker)
            elif choice == "2":
                handle_view(tracker)
            elif choice == "3":
                cat = validate_non_empty(input("Enter category to filter: "), "Category")
                handle_view(tracker, category=cat)
            elif choice == "4":
                handle_summary(tracker)
            elif choice == "5":
                print("Goodbye!")
                break
            else:
                print("Invalid choice. Please enter a number from 1 to 5.")
        except (ValidationError, StorageError) as exc:
            print(f"Error: {exc}")
        except (KeyboardInterrupt, EOFError):
            print("\nExiting cleanly. Goodbye!")
            break
if __name__ == "__main__":
    run()