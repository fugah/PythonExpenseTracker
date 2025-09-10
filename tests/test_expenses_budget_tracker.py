import unittest
from unittest.mock import patch
from io import StringIO
from expenses_utils.expenses_budget_tracker import calculateBudgetExpenseTotalComp

class TestExpensesBudgetTracker(unittest.TestCase):
    def setUp(self):
        self.test_expenses = [
            {"amount": "50.00"},
            {"amount": "25.50"},
            {"amount": "10.25"}
        ]

    @patch('sys.stdout', new_callable=StringIO)
    def test_under_budget(self, mock_stdout):
        calculateBudgetExpenseTotalComp(self.test_expenses, 100.00)
        self.assertIn("$14.25 left", mock_stdout.getvalue())

    @patch('sys.stdout', new_callable=StringIO)
    def test_over_budget(self, mock_stdout):
        calculateBudgetExpenseTotalComp(self.test_expenses, 50.00)
        self.assertIn("exceeded your budget", mock_stdout.getvalue())

    def test_invalid_expense_amount(self):
        expenses = [{"amount": "garbage"}]
        with patch('sys.stdout', new_callable=StringIO) as mock_stdout:
            calculateBudgetExpenseTotalComp(expenses, 100.00)
            self.assertIn("Expense amount invalid", mock_stdout.getvalue())
