from typing import List, Dict

from expenses_utils.expenses_validation import validate_date, validate_amount
from expenses_utils.expenses_file_handler import saveExpensesToFile, loadExpensesFromFile
from expenses_utils.expenses_budget_tracker import setMonthlyBudget, calculateBudgetExpenseTotalComp

#This program allows a user to manage expenses. They can add and view expenses, set and track a monthly budget, and
#save their expenses to a csv file, which is loaded on program start.
#
#
#TODO: add more fleshed out monthly budget tracking, remove magic numbers in menus, add ability to edit/delete expenses,
#      sort/filter expenses, add categories, further implement type hints
def main():
    """
    Main program loop that handles user interaction with the expense tracker.
    Loads expenses from file, displays menu options, and processes user choices.
    Currently saves expenses to file on exit or when user chooses to save.
    """
    print("Welcome to the Expense Tracker!\n")
    expenses = loadExpensesFromFile()
    while True:
        userChoice = displayMenu()
        if userChoice == 1:
            askUserExpenseDetails(expenses)
        elif userChoice == 2:
            displayExpenses(expenses)
        elif userChoice == 3:
            monthlyBudget = setMonthlyBudget()
            calculateBudgetExpenseTotalComp(expenses, monthlyBudget)
        elif userChoice == 4:
            saveExpensesToFile(expenses)
        else:
            saveExpensesToFile(expenses)
            break

def displayMenu() :
    """
    Displays the main menu options and validates user input.
    Returns:
        int: The user's validated menu choice (1-5)
    """
    userChoice = 0
    invalidChoice = True
    while invalidChoice :
        print("\nPlease choose from one of the following options")
        print("1) Add Expense")
        print("2) View Expenses")
        print("3) Track Budget")
        print("4) Save Expenses")
        print("5) Exit")
        try:
            userChoice = int(input("Enter the number of the option you'd like: "))
            if userChoice > 0 and userChoice < 6 :
                invalidChoice = False
            else:
                print("Please choose a valid option: 1-5\n")
        except ValueError:
            print("Please choose a valid option: 1-5\n")
    return userChoice

def askUserExpenseDetails(expenses):
    """
    Prompts user for expense details and adds them to the expenses list.
    Validates date and amount inputs.
    
    Args:
        expenses (list): List of expense dictionaries to append to
    """
    addAnother = True
    print("\nAdd Expenses")
    print("Let's enter your expenses.")
    while addAnother:
        print("For one expense:")
        expenseDict = {}
        
        # Get and validate date
        while True:
            date = input("What is the date of the expense? (YYYY-MM-DD) ")
            if validate_date(date):
                expenseDict["date"] = date
                break
            print("Invalid date format. Please use YYYY-MM-DD format.")
        
        expenseDict["category"] = input("What is the category of the expense? ")
        
        # Get and validate amount
        while True:
            amount = input("How much money was spent on the expense? $")
            if validate_amount(amount):
                expenseDict["amount"] = amount
                break
            print("Invalid amount. Please enter a positive number with up to 2 decimal places.")
        
        expenseDict["description"] = input("Please give a description of the expense. ")
        expenses.append(expenseDict)
        print("Your expense has been added: ", expenseDict)
        userContinueResponse = input("Would you like to add another? Y for yes, N for no ")
        addAnother = userContinueResponse.lower() == "y"

def displayExpenses(expenses: List[Dict[str, str]]) -> None:
    """
    Displays all expenses in a formatted manner.
    Shows date, category, amount, and description for each expense.
    
    Args:
        expenses (list): List of expense dictionaries to display
    """
    print("\nView Expenses")
    for index, expense in enumerate(expenses):
        print("Expense ", index+1)
        try:
            if expense["date"] and expense["category"] and expense["amount"] and expense["description"]:
                print("\tDate: ", expense["date"])
                print("\tCategory: ", expense["category"])
                print("\tAmount: ${:.2f}".format(float(expense["amount"])))
                print("\tDescription: ", expense["description"])
            else:
                print("Incomplete expense")
        except KeyError:
            print("Incomplete expense")

main()