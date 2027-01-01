import csv
from pathlib import Path


def load_expenses(path):
    """Read expenses from a CSV file and convert amounts to floats."""
    expenses = []
    with open(path, mode="r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            row["amount"] = float(row["amount"])
            expenses.append(row)
    return expenses


def total_spent(expenses):
    """Return the sum of all expense amounts."""
    return sum(item["amount"] for item in expenses)


def totals_by_category(expenses):
    """Return a dictionary mapping each category to its total spend."""
    totals = {}
    for item in expenses:
        cat = item["category"]
        totals[cat] = totals.get(cat, 0.0) + item["amount"]
    return totals


def biggest_expense(expenses):
    """Return the single expense row with the highest amount."""
    if not expenses:
        return None
    return max(expenses, key=lambda item: item["amount"])


def print_all(expenses):
    """Print every expense row in aligned columns."""
    print(f"\n{'Date':<12} {'Category':<15} {'Description':<24} {'Amount':>8}")
    print("-" * 62)
    for item in expenses:
        print(
            f"{item['date']:<12} "
            f"{item['category']:<15} "
            f"{item['description']:<24} "
            f"{item['amount']:>8.2f}"
        )
    print("-" * 62)
    print(f"{'Total':<53} {total_spent(expenses):>8.2f}\n")


def print_category_totals(expenses):
    """Print grouped category totals and verify against the grand total."""
    totals = totals_by_category(expenses)
    print(f"\n{'Category':<15} {'Total':>10}")
    print("-" * 26)
    for category, amount in sorted(totals.items()):
        print(f"{category:<15} {amount:>10.2f}")
    print("-" * 26)
    print(f"{'Grand Total':<15} {total_spent(expenses):>10.2f}\n")


def main():
    csv_path = Path("data") / "expenses.csv"
    expenses = load_expenses(csv_path)

    while True:
        print("=== Expense Tracker ===")
        print("1) Show all")
        print("2) Totals by category")
        print("3) Biggest expense")
        print("4) Quit")

        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            print_all(expenses)
        elif choice == "2":
            print_category_totals(expenses)
        elif choice == "3":
            top = biggest_expense(expenses)
            if top:
                print(
                    f"\nBiggest Expense: {top['description']} "
                    f"({top['category']}) on {top['date']} — {top['amount']:.2f}\n"
                )
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("\nInvalid choice. Please enter 1, 2, 3, or 4.\n")


if __name__ == "__main__":
    main()
