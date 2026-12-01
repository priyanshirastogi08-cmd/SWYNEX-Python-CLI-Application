# Expense Tracker CLI (`SWYNEX-Python-CLI-Application`)

A modular command-line expense tracker built in Python using functions, separate modules, input validation, custom exception handling, and persistent JSON storage.

## Features

- **Add Expenses:** Record expenses with amount, category, date (`YYYY-MM-DD` or defaults to today), and an optional note.
- **View & Filter:** Display all recorded expenses in a formatted table or filter entries by category.
- **Category Summary:** Calculate category-wise totals and overall spending.
- **Input Validation & Error Handling:** Custom `ValidationError` and `StorageError` exceptions handle invalid amounts, bad date formats, empty fields, and missing/empty JSON files gracefully.
- **Zero External Dependencies:** Built entirely with Python's standard library (`json`, `pathlib`, `datetime`, `collections`, `typing`).

## Project Structure

```text
SWYNEX-Python-CLI-Application/
├── main.py          # CLI entry point and interactive menu loop
├── tracker.py       # ExpenseTracker logic (add, list, filter, summary)
├── storage.py       # JSON persistence (load/save) with StorageError handling
├── validators.py    # Input validation functions and ValidationError
├── expenses.json    # Local JSON data store
└── README.md        # Project documentation
```
---

## Author

**Priyanshi Rastogi**  
B.Tech in Computer Science and Engineering, IIIT Pune  
- GitHub: [@priyanshirastogi08-cmd](https://github.com/priyanshirastogi08-cmd)
