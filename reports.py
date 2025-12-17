import pandas as pd
from colorama import Fore, init
init(autoreset=True, convert=True)

CSV_FILE = "data/transactions.csv"

def generate_summary():
    try:
        df = pd.read_csv(CSV_FILE)
    except FileNotFoundError:
        print("No transactions file found.")
        return

    if df.empty:
        print("No transactions to report.")
        return

    print(Fore.CYAN + "\n==== SUMMARY REPORT ====", flush=True)

    total_expense = df[df["amount"] < 0]["amount"].sum()
    total_income  = df[df["amount"] > 0]["amount"].sum()
    balance = total_income + total_expense

    print(f"Total Income:  {total_income:.2f}")
    print(f"Total Expense: {abs(total_expense):.2f}")
    print(f"Balance:       {balance:.2f}")

    print("\nSpending by Category:")
    category_summary = df[df["amount"] < 0].groupby("category")["amount"].sum()
    print(category_summary.abs())

    highest_expense = df[df["amount"] < 0].nsmallest(1, "amount")

    print("\nHighest Expense:")
    print(highest_expense[["date", "category", "amount", "notes"]])

def delete_transaction():
    df = pd.read_csv(CSV_FILE)
    print("\nCurrent Transactions:\n")
    print(df.reset_index().to_string())

    index = int(input("\nEnter the index number of the transaction to delete: "))

    df = df.drop(index)
    df.to_csv(CSV_FILE, index=False)

    print("\nTransaction deleted successfully!\n")

def edit_transaction():
    df = pd.read_csv(CSV_FILE)
    print("\nCurrent Transactions:\n")
    print(df.reset_index().to_string())

    index = int(input("\nEnter the index number of the transaction to edit: "))

    print("\nLeave input blank to keep current value.\n")

    new_date = input(f"New date ({df.loc[index, 'date']}): ") or df.loc[index, 'date']
    new_category = input(f"New category ({df.loc[index, 'category']}): ") or df.loc[index, 'category']
    new_amount = input(f"New amount ({df.loc[index, 'amount']}): ")
    new_amount = float(new_amount) if new_amount else df.loc[index, 'amount']
    new_notes = input(f"New notes ({df.loc[index, 'notes']}): ") or df.loc[index, 'notes']

    df.loc[index] = [new_date, new_category, new_amount, new_notes]
    df.to_csv(CSV_FILE, index=False)

    print("\nTransaction updated successfully!\n")
