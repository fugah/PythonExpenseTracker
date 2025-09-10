from datetime import datetime
import re

def validate_date(date_str):
    """
    Validates if a string represents a valid date in YYYY-MM-DD format.
    
    Args:
        date_str (str): The date string to validate
        
    Returns:
        bool: True if date is valid and matches format, False otherwise
    
    Example:
        >>> validate_date("2023-12-25")
        True
        >>> validate_date("2023/12/25")
        False
    """
    try:
        datetime.strptime(date_str, '%Y-%m-%d')
        return True
    except ValueError:
        return False

def validate_amount(amount_str):
    """
    Validates if a string represents a valid positive monetary amount.
    Allows up to 2 decimal places rather than strictly 2 to be more user friendly.
    
    Args:
        amount_str (str): The amount string to validate
        
    Returns:
        bool: True if amount is valid positive number with up to 2 decimal places,
              False otherwise
    
    Example:
        >>> validate_amount("123.45")
        True
        >>> validate_amount("-50.00")
        False
    """
    pattern = r'^\d+(\.\d{0,2})?$'
    if not re.match(pattern, amount_str):
        return False
    return float(amount_str) > 0
