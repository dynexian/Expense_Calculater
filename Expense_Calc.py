import json
import os
from datetime import datetime

# File to store expenses
FILE_NAME = 'expenses.json'

# Load expenses from file (if it exists)
def load_expenses():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, 'r') as f:
            return json.load(f)
    return []

# Save expenses to file
def save_expenses(expenses):
    with open(FILE_NAME, 'w') as f:
        json.dump(expenses, f, indent=4)

# Add a new expense
def add_expense():
    amount = float(input("Enter amount: ₹"))
    category = input("Enter category (e.g., food, travel, bills): ")
    note = input("Optional note: ")
    date = datetime.now().strftime('%Y-%m-%d %H:%M')
    
    expense = {
        'amount': amount,
        'category': category,
        'note': note,
        'date': date
    }
    
    expenses.append(expense)
    save_expenses(expenses)
    print("✅ Expense added.\n")

# View all expenses
def view_expenses():
    if not expenses:
        print("No expenses found.\n")
        return

    print("\n--- All Expenses ---")
    for i, ex in enumerate(expenses, 1):
        print(f"{i}. ₹{ex['amount']} | {ex['category']} | {ex['note']} | {ex['date']}")
    print()

# Main menu
def main():
    while True:
        print("=== Expense Tracker ===")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Exit")
        choice = input("Choose an option: ")

        if choice == '1':
            add_expense()
        elif choice == '2':
            view_expenses()
        elif choice == '3':
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.\n")

# Load data and run
expenses = load_expenses()
main()
