#!/usr/bin/env python3

import csv
from datetime import datetime
from logging import root
import os

TRANSACTION_FILE = "transactions.csv"
BUDGET_FILE = "budgets.csv"
REPORTS_DIR = "reports"


# ---------- SETUP ----------
def setup_files():
    if not os.path.exists(TRANSACTION_FILE):
        open(TRANSACTION_FILE, "w").close()

    if not os.path.exists(BUDGET_FILE):
        open(BUDGET_FILE, "w").close()

    if not os.path.exists(REPORTS_DIR):
        os.makedirs(REPORTS_DIR)


# ---------- FEATURES ----------
def add_income():
    try:
        amount = float(input("Enter income amount: "))
        source = input("Enter income source: ")
        date = datetime.now().strftime("%Y-%m-%d")

        with open(TRANSACTION_FILE, "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["INCOME", amount, source, date])

        print("✔ Income added\n")
    except:
        print("❌ Invalid input\n")


def add_expense():
    try:
        amount = float(input("Enter expense amount: "))
        category = input("Enter category (Food/Travel/Bills/Shopping): ")
        date = datetime.now().strftime("%Y-%m-%d")

        with open(TRANSACTION_FILE, "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["EXPENSE", amount, category, date])

        print("✔ Expense added\n")
    except:
        print("❌ Invalid input\n")


def set_budget():
    try:
        category = input("Enter category: ")
        amount = float(input("Enter budget amount: "))

        with open(BUDGET_FILE, "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([category, amount])

        print("✔ Budget saved\n")
    except:
        print("❌ Invalid input\n")


def view_summary():
    income = 0
    expenses = {}

    try:
        with open(TRANSACTION_FILE, "r") as file:
            reader = csv.reader(file)
            for row in reader:
                if not row:
                    continue

                t_type, amount, category, _ = row
                amount = float(amount)

                if t_type == "INCOME":
                    income += amount
                else:
                    expenses[category] = expenses.get(category, 0) + amount

        total_expense = sum(expenses.values())
        savings = income - total_expense

        print("\n===== SUMMARY =====")
        print(f"Income: {income}")
        print(f"Expense: {total_expense}")
        print(f"Savings: {savings}")

        print("\nCategory-wise:")
        for cat, amt in expenses.items():
            print(f"{cat}: {amt}")

        print()
    except:
        print("❌ Error reading data\n")


def export_report():
    month = datetime.now().strftime("%B_%Y")
    file_name = f"{REPORTS_DIR}/{month}_Report.csv"

    income = 0
    expenses = {}

    with open(TRANSACTION_FILE, "r") as file:
        reader = csv.reader(file)
        for row in reader:
            if not row:
                continue

            t_type, amount, category, _ = row
            amount = float(amount)

            if t_type == "INCOME":
                income += amount
            else:
                expenses[category] = expenses.get(category, 0) + amount

    total_expense = sum(expenses.values())
    savings = income - total_expense

    with open(file_name, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Category", "Amount"])
        writer.writerow(["Total Income", income])
        writer.writerow(["Total Expense", total_expense])
        writer.writerow(["Savings", savings])
        writer.writerow([])

        for cat, amt in expenses.items():
            writer.writerow([cat, amt])

    print(f"✔ Report saved: {file_name}\n")


# ---------- CLI MENU ----------
def main():
    setup_files()

    while True:
        print("==== PERSONAL BUDGET TRACKER ====")
        print("1. Add Income")
        print("2. Add Expense")
        print("3. Set Budget")
        print("4. View Summary")
        print("5. Export Report")
        print("6. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_income()
        elif choice == "2":
            add_expense()
        elif choice == "3":
            set_budget()
        elif choice == "4":
            view_summary()
        elif choice == "5":
            export_report()
        elif choice == "6":
            print("Goodbye 👋")
            break
        else:
            print("Invalid choice\n")


# ---------- ENTRY POINT ----------
if __name__ == "__main__":
    main()
