# Python Expense Tracker

A simple command-line expense tracking application that allows users to manage their expenses, set budgets, and track spending.

## Features

- Add expenses with date, category, amount, and description
- View all recorded expenses
- Set and track monthly budgets
- Automatically save expenses to a CSV file
- Load previous expenses on startup

## Prerequisites

- Python 3.6 or higher
- The program uses only Python standard libraries, so no additional packages are required

## Usage

Run the program using Python:

```bash
python expense_tracker.py
```

The program will present you with the following options:
1. Add Expense
2. View Expenses
3. Track Budget
4. Save Expenses
5. Exit

## File Structure

- `expense_tracker.py` - Main program file
- `expenses_utils/` - Directory containing utility modules
  - `expenses_validation.py` - Input validation functions
  - `expenses_file_handler.py` - File I/O operations
  - `expenses_budget_tracker.py` - Budget tracking functionality

## Testing

Run the tests using Python's unittest framework:

```bash
python -m unittest discover tests
```

The tests are located in the `tests` directory and follow the naming convention `test_*.py`.

## Data Storage

Expenses are stored in a CSV file that is automatically loaded when the program starts and saved when the program exits or when the user selects the save option.
