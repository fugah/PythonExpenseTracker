import csv

def saveExpensesToFile(expenses):
    """
    Saves expenses to a CSV file named 'savedExpenses.csv'.
    Creates or overwrites file with current expenses list.
    
    Args:
        expenses (list): List of expense dictionaries to save
    """
    print("\nSaving Expenses")
    fieldnames = ["date", "category", "amount", "description"]
    with open("savedExpenses.csv", "w", newline='') as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(expenses)
    print("Expenses saved.")

#Note: the csv library's DictReader is used, which loads all values as strings, i.e.
#the amount will be a string rather than a float in the dictionary
def loadExpensesFromFile():
    """
    Attempts to load expenses from 'savedExpenses.csv'.
    Creates empty list and displays warning if file not found.
    
    Returns:
        list: List of expense dictionaries loaded from file,
              or empty list if file not found
    """
    expenses = []
    try:
        with open("savedExpenses.csv", "r") as file:
            reader = csv.DictReader(file)
            for row in reader:
                expenses.append(row)
    except FileNotFoundError:
        print("Could not load expenses. File not found.")
    return expenses