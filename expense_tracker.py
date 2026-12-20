
import json
import os

expenses = []

# File name
FILE_NAME = "expenses.json"


# Load saved expenses
def load_expenses():
    global expenses

    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            expenses = json.load(file)


# Save expenses to file
def save_expenses():
    with open(FILE_NAME, "w") as file:
        json.dump(expenses, file, indent=4)


# 1. Add expense
def add_expense():
    amount = float(input("Enter amount: "))
    item = input("What did you spend on? ")

    spent = {
        "amount": amount,
        "item": item
    }

    expenses.append(spent)
    save_expenses()

    print("Expense added successfully!")


# 2. Show all expenses
def show_expenses():

    if len(expenses) == 0:
        print("No expenses found!")
        return

    for expense in expenses:
        print(f"Amount: {expense['amount']} | Item: {expense['item']}")


# 3. Calculate total expenses
def total_expenses():

    amounts = []

    for expense in expenses:
        amounts.append(expense["amount"])

    total = sum(amounts)

    print("Total expenses:", total)


# 4. Menu system
def menu():

    while True:

        print("\n===== EXPENSE TRACKER =====")
        print("1. Add an expense")
        print("2. See all expenses")
        print("3. See total expenses")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_expense()

        elif choice == "2":
            show_expenses()

        elif choice == "3":
            total_expenses()

        elif choice == "4":
            print("Thank you for using Expense Tracker!")
            break

        else:
            print("Invalid choice! Try again.")


# Start program
load_expenses()
menu()
