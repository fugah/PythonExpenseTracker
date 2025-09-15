import unittest
from expenses_utils.expenses_validation import validate_date, validate_amount

class TestExpensesValidation(unittest.TestCase):
    def test_valid_dates(self):
        valid_dates = ["2023-12-25", "2024-02-29", "2023-01-01", "2023-1-1"]
        for date in valid_dates:
            self.assertTrue(validate_date(date))

    def test_invalid_dates(self):
        invalid_dates = ["2023/12/25", "2023-13-01", "2023-04-31", 
                        "abcd-12-25", ""]
        for date in invalid_dates:
            with self.subTest(date=date):
                self.assertFalse(
                    validate_date(date), 
                    f"Date '{date}' should be invalid but was accepted"
                )

    def test_valid_amounts(self):
        valid_amounts = ["100", "99.99", "0.01", "1000.00", "5.5"]
        for amount in valid_amounts:
            self.assertTrue(validate_amount(amount))

    def test_invalid_amounts(self):
        invalid_amounts = ["-100", "abc", "100.999", "0", "0.0", "", ".99"]
        for amount in invalid_amounts:
            with self.subTest(amount=amount):
                self.assertFalse(
                    validate_amount(amount), 
                    f"Amount '{amount}' should be invalid but was accepted"
                )
    
    #should be forgiving with some simple user input mistakes that don't affect validity 
    def test_forgiving_amounts(self):
        valid_amounts = ["8.5","10."]
        for amount in valid_amounts:
            self.assertTrue(validate_amount(amount))
