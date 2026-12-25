import csv
from datetime import date
from decimal import Decimal, InvalidOperation
from pathlib import Path


DATA_FILE = Path(__file__).with_name("expenses.csv")
FIELDNAMES = ("date", "category", "amount", "description")


def load_expenses():
    if not DATA_FILE.exists():
        return []

    with DATA_FILE.open("r", newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def add_expense():
    while True:
        amount_text = input("Amount: ").strip()
        try:
            amount = Decimal(amount_text)
            if not amount.is_finite() or amount <= 0:
                raise InvalidOperation
            if amount != amount.quantize(Decimal("0.01")):
                print("Enter an amount with no more than two decimal places.")
                continue
            break
        except InvalidOperation:
            print("Please enter a valid positive amount, such as 12.50.")

    category = input("Category: ").strip()
    while not category:
        print("Category cannot be empty.")
        category = input("Category: ").strip()

    expense_date = input(f"Date (YYYY-MM-DD, default {date.today()}): ").strip()
    if not expense_date:
        expense_date = date.today().isoformat()
    else:
        try:
            expense_date = date.fromisoformat(expense_date).isoformat()
        except ValueError:
            print("Invalid date. Using today's date.")
            expense_date = date.today().isoformat()

    description = input("Description (optional): ").strip()
    file_exists = DATA_FILE.exists() and DATA_FILE.stat().st_size > 0
    with DATA_FILE.open("a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
        if not file_exists:
            writer.writeheader()
        writer.writerow({
            "date": expense_date,
            "category": category,
            "amount": f"{amount:.2f}",
            "description": description,
        })

    print("Expense saved.")


def show_expenses(expenses):
    if not expenses:
        print("No expenses recorded yet.")
        return

    print(f"\n{'Date':<12} {'Category':<18} {'Amount':>10}  Description")
    print("-" * 65)
    for expense in expenses:
        print(
            f"{expense['date']:<12} {expense['category']:<18} "
            f"{Decimal(expense['amount']):>10.2f}  {expense['description']}"
        )


def show_summary(expenses):
    if not expenses:
        print("No expenses recorded yet.")
        return

    totals = {}
    for expense in expenses:
        category = expense["category"]
        totals[category] = totals.get(category, Decimal("0.00")) + Decimal(expense["amount"])

    print("\nExpense totals by category:")
    for category, total in sorted(totals.items()):
        print(f"  {category}: {total:.2f}")
    print(f"  {'Total':<18} {sum(totals.values(), Decimal('0.00')):.2f}")


def main():
    while True:
        print("\nExpense Tracker")
        print("1. Add an expense")
        print("2. View expenses")
        print("3. View summary")
        print("4. Exit")

        choice = input("Choose an option: ").strip()
        if choice == "1":
            add_expense()
        elif choice == "2":
            show_expenses(load_expenses())
        elif choice == "3":
            show_summary(load_expenses())
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Please choose 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
