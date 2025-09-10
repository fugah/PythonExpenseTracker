import unittest
from unittest.mock import patch
from io import StringIO
import os
from expenses_utils.expenses_file_handler import saveExpensesToFile, loadExpensesFromFile

class TestExpensesFileHandler(unittest.TestCase):
    def setUp(self):
        self.test_expenses = [
            {
                "date": "2023-12-25",
                "category": "Food",
                "amount": "50.00",
                "description": "Groceries"
            }
        ]
        self.test_file = "test_expenses.csv"

    def tearDown(self):
        if os.path.exists(self.test_file):
            os.remove(self.test_file)

    def test_save_and_load_expenses(self):
        # Test saving
        with patch('builtins.open', create=True) as mock_open:
            saveExpensesToFile(self.test_expenses)
            mock_open.assert_called_with("savedExpenses.csv", "w", newline='')

        # Test loading
        with patch('builtins.open', create=True) as mock_open:
            mock_open.side_effect = FileNotFoundError
            expenses = loadExpensesFromFile()
            self.assertEqual(expenses, [])

    def test_file_not_found(self):
        with patch('sys.stdout', new_callable=StringIO) as mock_stdout:
            expenses = loadExpensesFromFile()
            self.assertIn("File not found", mock_stdout.getvalue())
            self.assertEqual(expenses, [])
