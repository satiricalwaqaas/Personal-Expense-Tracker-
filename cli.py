from datetime import date
from .tracker import (
    CATEGORIES, add_expense, get_expenses, category_summary,
    set_monthly_budget, monthly_report
)


def money(value):
    return f"₹{value:,.2f}"


def show_expenses(expenses):
    if not expenses:
        print("\nNo expenses found.")
        return
    print("\n{:<5} {:<12} {:<16} {:>12}  {}".format(
        "ID", "Date", "Category", "Amount", "Description"))
    print("-" * 75)
    for e in expenses:
        print("{:<5} {:<12} {:<16} {:>12}  {}".format(
            e["id"], e["date"], e["category"], money(e["amount"]),
            e["description"] or "-"))


def ask(prompt):
    return input(prompt).strip()


def run():
    print("\n=== PERSONAL EXPENSE TRACKER ===")
    while True:
        print("""
1. Add an expense
2. View all expenses
3. Filter expenses by date range
4. Category-wise summary
5. Set monthly budget
6. Monthly report
0. Exit
""")
        choice = ask("Choose an option: ")
        try:
            if choice == "1":
                amount = ask("Amount (₹): ")
                print("Categories:", ", ".join(CATEGORIES))
                category = ask("Category: ")
                description = ask("Description (optional): ")
                expense_date = ask("Date YYYY-MM-DD (blank = today): ") or date.today().isoformat()
                expense = add_expense(amount, category, description, expense_date)
                print(f"Saved expense #{expense['id']} for {money(expense['amount'])}.")
            elif choice == "2":
                show_expenses(get_expenses())
            elif choice == "3":
                start = ask("Start date YYYY-MM-DD (blank = no start): ") or None
                end = ask("End date YYYY-MM-DD (blank = no end): ") or None
                show_expenses(get_expenses(start, end))
            elif choice == "4":
                summary = category_summary(get_expenses())
                if not summary:
                    print("\nNo expenses recorded yet.")
                else:
                    print("\nCATEGORY-WISE TOTAL")
                    for category, total in summary.items():
                        print(f"{category:<18} {money(total)}")
                    print("-" * 30)
                    print(f"{'Total':<18} {money(sum(summary.values()))}")
            elif choice == "5":
                month = ask("Month YYYY-MM: ")
                amount = ask("Monthly budget (₹): ")
                set_monthly_budget(month, amount)
                print(f"Budget saved for {month}.")
            elif choice == "6":
                month = ask("Month YYYY-MM: ")
                report = monthly_report(month)
                print(f"\nREPORT FOR {month}")
                print(f"Total spent: {money(report['total'])}")
                if report["budget"] is None:
                    print("Budget: Not set")
                else:
                    print(f"Budget: {money(report['budget'])}")
                    print(f"Remaining: {money(report['remaining'])}")
                    if report["remaining"] < 0:
                        print("WARNING: You have exceeded your monthly budget.")
                print("\nCategory breakdown:")
                if report["summary"]:
                    for category, total in report["summary"].items():
                        print(f"  {category:<16} {money(total)}")
                else:
                    print("  No expenses for this month.")
            elif choice == "0":
                print("Goodbye!")
                break
            else:
                print("Invalid option. Choose a number from 0 to 6.")
        except (ValueError, RuntimeError) as error:
            print(f"Error: {error}")
