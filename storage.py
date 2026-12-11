import json
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
EXPENSES_FILE = DATA_DIR / "expenses.json"
BUDGETS_FILE = DATA_DIR / "budgets.json"


def _load_json(path, default):
    DATA_DIR.mkdir(exist_ok=True)
    if not path.exists():
        return default
    try:
        with path.open("r", encoding="utf-8") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        raise RuntimeError(f"Could not read {path}. Check that it contains valid JSON.")


def _save_json(path, data):
    DATA_DIR.mkdir(exist_ok=True)
    with path.open("w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)


def load_expenses():
    return _load_json(EXPENSES_FILE, [])


def save_expenses(expenses):
    _save_json(EXPENSES_FILE, expenses)


def load_budgets():
    return _load_json(BUDGETS_FILE, {})


def save_budgets(budgets):
    _save_json(BUDGETS_FILE, budgets)
