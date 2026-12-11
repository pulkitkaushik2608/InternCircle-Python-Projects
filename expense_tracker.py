import csv
from pathlib import Path
from datetime import date

DATA = Path(__file__).with_name("expenses.csv")
FIELDS = ["date", "amount", "category", "description"]

def load():
    if not DATA.exists():
        with DATA.open("w", newline="", encoding="utf-8") as f:
            csv.DictWriter(f, fieldnames=FIELDS).writeheader()
    with DATA.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def add():
    try: amount = float(input("Amount: "))
    except ValueError:
        print("Enter a valid amount."); return
    if amount <= 0:
        print("Amount must be positive."); return
    category = input("Category: ").strip()
    description = input("Description: ").strip()
    if not category:
        print("Category is required."); return
    with DATA.open("a", newline="", encoding="utf-8") as f:
        csv.DictWriter(f, fieldnames=FIELDS).writerow({
            "date": date.today().isoformat(), "amount": f"{amount:.2f}",
            "category": category, "description": description})
    print("Expense saved.")

def show():
    rows = load()
    if not rows: print("No expenses yet."); return
    for row in rows:
        print(row["date"], row["amount"], row["category"], row["description"])

def summary():
    rows = load()
    total = sum(float(r["amount"]) for r in rows)
    print(f"Total expenses: {total:.2f}")
    totals = {}
    for r in rows: totals[r["category"]] = totals.get(r["category"], 0) + float(r["amount"])
    for category, amount in sorted(totals.items()): print(category, f"{amount:.2f}")

load()
while True:
    print("\n1 Add  2 View  3 Summary  4 Exit")
    choice = input("Choose: ").strip()
    if choice == "1": add()
    elif choice == "2": show()
    elif choice == "3": summary()
    elif choice == "4": break
    else: print("Invalid choice.")
