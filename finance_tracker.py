import csv
from datetime import datetime
from colorama import Fore, Style, init
init(autoreset=True, convert=True)  # Convert=True enables ANSI support on Windows



CSV_FILE = "data/transactions.csv"

def validate_category(category):
    valid_categories = ["Food", "Rent", "Travel", "Shopping", "Income", "Other"]
    return category in valid_categories


def add_transaction():
    date = input("Enter date (YYYY-MM-DD) or leave empty for today: ").strip()
    if date == "":
        date = datetime.today().strftime("%Y-%m-%d")

    while True:
        category = input("Category (Food, Rent, Travel, Shopping, Income, Other): ").strip().capitalize()
        if validate_category(category):
            break
        print(Fore.RED + "❌ Invalid category. Please choose from the list.", flush=True)

    while True:
        amount_str = input("Amount (use negative for expenses, positive for income): ").strip()
        try:
            amount = float(amount_str)
            break
        except ValueError:
            print(Fore.RED + "Invalid amount. Please enter a number.", flush=True)

    notes = input("Notes (optional): ").strip()

    with open(CSV_FILE, mode="a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, category, amount, notes])

    print(Fore.GREEN + "\nTransaction added successfully!\n", flush=True)

def menu():
    while True:
        print(Fore.CYAN + "\n==== PERSONAL FINANCE TRACKER ====", flush=True)
        print("1. Add transaction")
        print("2. View summary")
        print("3. View charts")
        print("4. Exit")
        print("5. Delete a transaction")
        print("6. Edit a transaction")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            add_transaction()
        elif choice == "2":
            from reports import generate_summary
            generate_summary()
        elif choice == "3":
            from visualize import show_charts
            show_charts()
        elif choice == "4":
            print("Goodbye!")
        elif choice == "5":
            from reports import delete_transaction
            delete_transaction()
        elif choice == "6":
            from reports import edit_transaction
            edit_transaction()
            break
        else:
            print("Invalid choice. Try again!")

...  # existing code above


if __name__ == "__main__":
    menu()
