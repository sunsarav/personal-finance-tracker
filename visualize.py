import os
import pandas as pd
import matplotlib.pyplot as plt

CSV_FILE = "data/transactions.csv"

def show_charts(output_path: str | None = None):
    try:
        df = pd.read_csv(CSV_FILE)
    except FileNotFoundError:
        print("No transactions file found; cannot generate charts.")
        return

    if df.empty:
        print("No data to chart.")
        return

    # Spending by category
    expense_df = df[df["amount"] < 0]
    category_totals = expense_df.groupby("category")["amount"].sum().abs()

    fig, ax = plt.subplots(figsize=(8,5))
    category_totals.plot(kind="bar", ax=ax)
    ax.set_title("Spending by Category")
    ax.set_xlabel("Category")
    ax.set_ylabel("Amount")
    fig.tight_layout()

    if output_path:
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        fig.savefig(output_path)
        print(f"Chart saved to {output_path}")
        plt.close(fig)
    else:
        plt.show()
