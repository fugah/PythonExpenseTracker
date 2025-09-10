def setMonthlyBudget():
    """
    Prompts user for monthly budget amount and validates input.
    Recursively asks for input until valid amount is provided.
    
    Returns:
        float: The user's monthly budget amount
    """
    print("\nTrack Budget")
    try:
        return float(input("Please enter a new monthly budget: $"))
    except ValueError:
        print("Please enter a valid monthly budget, rounded to the nearest cent. Do not enter the dollar sign")
        setMonthlyBudget()

def calculateBudgetExpenseTotalComp(expenses, monthlyBudget):
    """
    Calculates total expenses and compares against monthly budget.
    Prints message indicating whether budget is exceeded or remaining amount.
    
    Args:
        expenses (list): List of expense dictionaries to total
        monthlyBudget (float): Monthly budget amount to compare against
    """
    total = 0.0
    for expense in expenses:
        try:
            total += float(expense["amount"])
        except KeyError:
            print("Expense missing amount. Skipping.")
        except ValueError:
            print("Expense amount invalid. Skipping.")
    if total > monthlyBudget:
        print("You have exceeded your budget!")
    else:
        print("You have ${:.2f} left for the month".format(monthlyBudget - total))