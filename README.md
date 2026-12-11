# Personal Expense Tracker CLI

A beginner-friendly Python command-line application that stores expenses and monthly budgets in JSON files.

## Features
- Add daily expenses with amount, category, description and date.
- View all expenses or filter them by a date range.
- View category-wise spending totals.
- Set a monthly budget and see whether spending is within the limit.
- Validate amounts, dates, categories and month formats.
- Modular code: CLI, business logic and JSON storage are separated.

## Requirements
- Python 3.8 or newer
- No third-party packages required

## Run the project
1. Extract the ZIP file.
2. Open a terminal in the project folder.
3. Run:

   ```bash
   python main.py
   ```

   On some systems, use `python3 main.py`.

The `data` folder and JSON files are created automatically the first time you save an expense or budget.

## Example
- Choose `1` to add an expense.
- Enter amount `150`, category `Food`, description `Lunch`.
- Choose `5` to set a budget for a month such as `2026-12`.
- Choose `6` to view the monthly report.

## Project structure

```text
personal_expense_tracker/
├── main.py
├── README.md
├── expense_tracker/
│   ├── __init__.py
│   ├── cli.py
│   ├── storage.py
│   └── tracker.py
└── data/                 # created automatically
    ├── expenses.json
    └── budgets.json
```

## JSON data format

An expense is stored like this:

```json
{
    "id": 1,
    "amount": 150.0,
    "category": "Food",
    "description": "Lunch",
    "date": "2026-12-11"
}
```

## Concepts demonstrated
Functions, modules, lists, dictionaries, loops, exception handling, date handling, JSON serialization and file handling.
