from datetime import date, datetime
from .storage import load_expenses, save_expenses, load_budgets, save_budgets

CATEGORIES = [
    "Food", "Transport", "Shopping", "Bills", "Education",
    "Health", "Entertainment", "Other"
]


def validate_amount(value):
    try:
        amount = float(value)
    except (TypeError, ValueError):
        raise ValueError("Amount must be a number.")
    if amount <= 0:
        raise ValueError("Amount must be greater than zero.")
    return round(amount, 2)


def validate_date(value):
    try:
        return datetime.strptime(value, "%Y-%m-%d").date().isoformat()
    except (TypeError, ValueError):
        raise ValueError("Date must use YYYY-MM-DD format (example: 2026-12-11).")


def add_expense(amount, category, description="", expense_date=None):
    amount = validate_amount(amount)
    category = category.strip().title()
    if category not in CATEGORIES:
        raise ValueError(f"Choose a category from: {', '.join(CATEGORIES)}")
    expense_date = validate_date(expense_date or date.today().isoformat())
    expenses = load_expenses()
    expense_id = max((item.get("id", 0) for item in expenses), default=0) + 1
    expense = {
        "id": expense_id,
        "amount": amount,
        "category": category,
        "description": description.strip(),
        "date": expense_date
    }
    expenses.append(expense)
    save_expenses(expenses)
    return expense


def get_expenses(start_date=None, end_date=None):
    expenses = load_expenses()
    if start_date:
        start_date = validate_date(start_date)
        expenses = [e for e in expenses if e["date"] >= start_date]
    if end_date:
        end_date = validate_date(end_date)
        expenses = [e for e in expenses if e["date"] <= end_date]
    if start_date and end_date and start_date > end_date:
        raise ValueError("Start date cannot be after end date.")
    return sorted(expenses, key=lambda e: (e["date"], e["id"]), reverse=True)


def category_summary(expenses):
    summary = {}
    for expense in expenses:
        category = expense["category"]
        summary[category] = summary.get(category, 0) + expense["amount"]
    return dict(sorted(summary.items()))


def set_monthly_budget(month, amount):
    try:
        datetime.strptime(month, "%Y-%m")
    except ValueError:
        raise ValueError("Month must use YYYY-MM format (example: 2026-12).")
    amount = validate_amount(amount)
    budgets = load_budgets()
    budgets[month] = amount
    save_budgets(budgets)
    return amount


def monthly_report(month):
    try:
        datetime.strptime(month, "%Y-%m")
    except ValueError:
        raise ValueError("Month must use YYYY-MM format (example: 2026-12).")
    expenses = [e for e in load_expenses() if e["date"].startswith(month)]
    total = round(sum(e["amount"] for e in expenses), 2)
    budget = load_budgets().get(month)
    return {
        "month": month,
        "expenses": expenses,
        "total": total,
        "budget": budget,
        "remaining": round(budget - total, 2) if budget is not None else None,
        "summary": category_summary(expenses)
    }
